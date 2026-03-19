# [Static Analysis] Use-After-Free in shpchp Driver Due to Missing Synchronization

## Summary

A use-after-free vulnerability was detected by static analysis in the Linux kernel's Standard Hot Plug Controller (shpchp) driver. The `cleanup_slots()` function uses `cancel_delayed_work()` instead of `cancel_delayed_work_sync()` before destroying the workqueue, which can lead to accessing freed memory if the delayed work is currently executing.

**Detection Method**: Static analysis tool (ConCord concurrency bug detector)

## Affected Component

- **File**: `drivers/pci/hotplug/shpchp_core.c`
- **Function**: `cleanup_slots()`
- **Lines**: 132-133
- **Kernel Version**: v7.0-rc2 (commit 0031c06807cf)

## Bug Description

### Vulnerable Code

```c
void cleanup_slots(struct controller *ctrl)
{
    struct slot *slot, *next;

    list_for_each_entry_safe(slot, next, &ctrl->slot_list, slot_list) {
        list_del(&slot->slot_list);
        cancel_delayed_work(&slot->work);      // [BUG] Non-synchronous cancel
        destroy_workqueue(slot->wq);            // Destroys workqueue immediately
        pci_hp_deregister(&slot->hotplug_slot);
        kfree(slot);                            // Frees slot structure
    }
}
```

### Root Cause

`cancel_delayed_work()` is **non-synchronous** - it only cancels pending work that has not yet started execution. If the delayed work (`shpchp_queue_pushbutton_work`) is already running, `cancel_delayed_work()` returns `false` and the work continues to execute.

The work function `shpchp_queue_pushbutton_work()` (in `shpchp_ctrl.c:416-445`) performs:
1. Allocates memory for `pushbutton_work_info`
2. Accesses `p_slot->lock` (mutex operations)
3. Calls `queue_work(p_slot->wq, &info->work)` to queue another work item

If `destroy_workqueue(slot->wq)` executes while the work is still running, the subsequent `queue_work()` call will access the destroyed workqueue, causing a use-after-free.

### Race Condition Timeline

```
CPU 0 (Driver Unload)                | CPU 1 (Delayed Work Execution)
=====================================|=====================================
                                     | shpchp_queue_pushbutton_work() starts
                                     |   info = kmalloc_obj(*info);
                                     |   mutex_lock(&p_slot->lock);
cleanup_slots():                     |
  list_del(&slot->slot_list);        |
  cancel_delayed_work(&slot->work);  |   // Returns false, work is running
  destroy_workqueue(slot->wq);       |   // Workqueue destroyed!
                                     |   queue_work(p_slot->wq, ...);  // UAF!
  kfree(slot);                       |   mutex_unlock(&p_slot->lock);  // UAF!
```

## Trigger Scenario

1. User presses the PCI hotplug attention button
2. `handle_button_press_event()` queues a 5-second delayed work via `queue_delayed_work(p_slot->wq, &p_slot->work, 5*HZ)`
3. Within 5 seconds, the driver is unloaded (`modprobe -r shpchp`) or the device is removed
4. `cleanup_slots()` is called while the delayed work is executing or about to execute
5. Race condition leads to use-after-free

## Impact

- **Severity**: Medium to High
- **Type**: Use-After-Free (CWE-416)
- **Impact**: 
  - Kernel crash/panic
  - Potential privilege escalation (if memory is reallocated and controlled by attacker)
  - System instability

## Suggested Fix

Replace `cancel_delayed_work()` with `cancel_delayed_work_sync()` to ensure the work has completed before destroying the workqueue:

```diff
 void cleanup_slots(struct controller *ctrl)
 {
     struct slot *slot, *next;

     list_for_each_entry_safe(slot, next, &ctrl->slot_list, slot_list) {
         list_del(&slot->slot_list);
-        cancel_delayed_work(&slot->work);
+        cancel_delayed_work_sync(&slot->work);
         destroy_workqueue(slot->wq);
         pci_hp_deregister(&slot->hotplug_slot);
         kfree(slot);
     }
 }
```

## Additional Notes

1. Other `cancel_delayed_work()` calls exist in `shpchp_ctrl.c` at lines 490, 642, and 678. These are used during normal operation (e.g., user cancels a pending hotplug action by pressing the button again) and do **not** involve resource destruction, so they are safe to remain non-synchronous.

2. Similar drivers (e.g., `pciehp`) use `cancel_delayed_work_sync()` for proper synchronization in their cleanup paths.

3. The `destroy_workqueue()` function does call `drain_workqueue()` internally, but this only waits for work items that are **already queued** on the workqueue. It does not wait for `cancel_delayed_work()` to complete if the work is currently executing on another CPU.

## References

- Linux kernel workqueue documentation: `Documentation/core-api/workqueue.rst`
- Similar fix patterns: CVE-2025-40003 (ocelot driver delayed work UAF)

## Detection Information

- **Tool**: ConCord Static Analysis Framework
- **Pattern**: CyclicDelayedWorkTeardownUAF
- **Detection Date**: 2026-03-06
- **Confidence**: High (confirmed through manual code review)

---

*This bug was detected by ConCord, a static analysis tool for detecting concurrency vulnerabilities in C code. The finding has been manually verified through code review.*
