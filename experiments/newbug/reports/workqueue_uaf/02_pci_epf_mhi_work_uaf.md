# [Static Analysis] Missing Work Synchronization in pci-epf-mhi Driver Leads to Resource Leak

## Summary

A synchronization bug was detected by static analysis in the Linux kernel's PCI Endpoint Function MHI driver. The `pci_epf_mhi_dma_deinit()` function destroys the workqueue without first canceling pending work, which can lead to memory leaks and kernel warnings if DMA callbacks occur during teardown.

**Detection Method**: Static analysis tool (ConCord concurrency bug detector)

## Affected Component

- **File**: `drivers/pci/endpoint/functions/pci-epf-mhi.c`
- **Function**: `pci_epf_mhi_dma_deinit()`
- **Lines**: 711-717
- **Kernel Version**: v7.0-rc2 (commit 0031c06807cf)

## Bug Description

### Vulnerable Code

```c
static void pci_epf_mhi_dma_deinit(struct pci_epf_mhi *epf_mhi)
{
    destroy_workqueue(epf_mhi->dma_wq);  // [BUG] No sync before destroy
    dma_release_channel(epf_mhi->dma_chan_tx);
    dma_release_channel(epf_mhi->dma_chan_rx);
    epf_mhi->dma_chan_tx = NULL;
    epf_mhi->dma_chan_rx = NULL;
}
```

### Root Cause

The function directly calls `destroy_workqueue()` without first calling `cancel_work_sync(&epf_mhi->dma_work)` to ensure the work function has completed.

The work function `pci_epf_mhi_dma_worker()` (lines 451-469) processes DMA transfers:

```c
static void pci_epf_mhi_dma_worker(struct work_struct *work)
{
    struct pci_epf_mhi *epf_mhi = container_of(work, struct pci_epf_mhi, dma_work);
    struct device *dma_dev = epf_mhi->epf->epc->dev.parent;
    struct pci_epf_mhi_dma_transfer *itr, *tmp;
    struct mhi_ep_buf_info *buf_info;
    unsigned long flags;
    LIST_HEAD(head);

    spin_lock_irqsave(&epf_mhi->list_lock, flags);
    list_splice_tail_init(&epf_mhi->dma_list, &head);
    spin_unlock_irqrestore(&epf_mhi->list_lock, flags);

    list_for_each_entry_safe(itr, tmp, &head, node) {
        list_del(&itr->node);
        dma_unmap_single(dma_dev, itr->paddr, itr->size, itr->dir);
        buf_info = &itr->buf_info;
        buf_info->cb(buf_info);  // Callback may access epf_mhi
        kfree(itr);
    }
}
```

The work is queued by `pci_epf_mhi_dma_async_callback()` (line 482) when DMA transfers complete asynchronously.

### Race Condition Timeline

```
CPU 0 (Unbind/Deinit)                   | CPU 1 (Async DMA Callback)
========================================|========================================
pci_epf_mhi_unbind():                   |
  pci_epf_mhi_dma_deinit():             |
    destroy_workqueue(dma_wq)           |
      -> sets __WQ_DESTROYING flag      |
      -> drain_workqueue() completes    |
      -> workqueue destroyed            |
    dma_release_channel(dma_chan_tx)    | DMA transfer completes asynchronously
    dma_release_channel(dma_chan_rx)    | pci_epf_mhi_dma_async_callback():
                                        |   spin_lock(&epf_mhi->list_lock)
                                        |   list_add_tail(&transfer->node, ...)
                                        |   spin_unlock(...)
                                        |   queue_work(dma_wq, &dma_work)
                                        |     -> WARN_ONCE triggered!
                                        |     -> work silently dropped
                                        |     -> transfer struct leaked!
```

**Note**: The kernel's workqueue subsystem has protection against queueing work to a destroying workqueue. When `queue_work()` is called on a workqueue with `__WQ_DESTROYING` flag set, it triggers a `WARN_ONCE` and returns without queueing the work. This prevents UAF but causes the `pci_epf_mhi_dma_transfer` structure to leak.

## Trigger Scenario

1. PCI endpoint function is actively performing DMA transfers
2. The endpoint is unbound (e.g., device removal, driver unload)
3. `pci_epf_mhi_unbind()` -> `pci_epf_mhi_dma_deinit()` is called
4. `destroy_workqueue()` completes and workqueue is destroyed
5. A pending DMA transfer completes asynchronously
6. `pci_epf_mhi_dma_async_callback()` tries to queue work to destroyed workqueue
7. Work is silently dropped, transfer structure is leaked

## Impact

- **Severity**: Medium
- **Type**: Missing Synchronization / Resource Leak (CWE-404, CWE-362)
- **Impact**: 
  - Kernel `WARN_ONCE` triggered (indicates programming error)
  - Memory leak of `pci_epf_mhi_dma_transfer` structures
  - DMA completion callbacks silently dropped
  - Potential MHI protocol state inconsistency
  - **Note**: UAF is prevented by kernel workqueue protection, but the bug still represents incorrect driver behavior

## Suggested Fix

Add `cancel_work_sync()` before destroying the workqueue:

```diff
 static void pci_epf_mhi_dma_deinit(struct pci_epf_mhi *epf_mhi)
 {
+    cancel_work_sync(&epf_mhi->dma_work);
     destroy_workqueue(epf_mhi->dma_wq);
     dma_release_channel(epf_mhi->dma_chan_tx);
     dma_release_channel(epf_mhi->dma_chan_rx);
     epf_mhi->dma_chan_tx = NULL;
     epf_mhi->dma_chan_rx = NULL;
 }
```

## Additional Notes

1. The `destroy_workqueue()` function does call `drain_workqueue()` internally, but this only waits for work items that are **already queued** on the workqueue. If the work is currently executing on another CPU, `drain_workqueue()` will wait for it. However, there's still a race window where:
   - Work completes
   - New DMA callback queues work again
   - `destroy_workqueue()` proceeds
   
   Using `cancel_work_sync()` explicitly ensures no new work can be queued and any running work completes.

2. The DMA channels should also be properly terminated before releasing. Consider adding `dmaengine_terminate_sync()` calls.

3. Similar pattern exists in other PCI endpoint function drivers that should be audited.

## References

- Linux kernel workqueue documentation: `Documentation/core-api/workqueue.rst`
- Similar bug pattern: shpchp driver delayed work UAF (same scan session)

## Detection Information

- **Tool**: ConCord Static Analysis Framework
- **Pattern**: TimerCallbackVsFree (workqueue variant)
- **Detection Date**: 2026-03-07
- **Confidence**: High (confirmed through manual code review)

---

*This bug was detected by ConCord, a static analysis tool for detecting concurrency vulnerabilities in C code. The finding has been manually verified through code review.*
