# SYZBOT-a929647172775e33 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in addr_handler (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a929647172775e335941
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f6a9d47ae6854980fc4b1676f1fe9f9fa45ea4e2 (RDMA/cma: Execute rdma_cm destruction from a handler properly)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n938 (kernel/locking/mutex.c:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n1103 (kernel/locking/mutex.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n938 (kernel/locking/mutex.c:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n1103 (kernel/locking/mutex.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n3140 (drivers/infiniband/core/cma.c:3140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/addr.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n645 (drivers/infiniband/core/addr.c:645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n291 (kernel/kthread.c:291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n293 (arch/x86/entry/entry_64.S:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n494 (mm/kasan/common.c:494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n3551 (mm/slab.c:3551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n555 (include/linux/slab.h:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n669 (include/linux/slab.h:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n867 (drivers/infiniband/core/cma.c:867)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n508 (drivers/infiniband/core/ucma.c:508)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n1764 (drivers/infiniband/core/ucma.c:1764)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n576 (fs/read_write.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n631 (fs/read_write.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n384 (arch/x86/entry/common.c:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n316 (mm/kasan/common.c:316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n455 (mm/kasan/common.c:455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n3426 (mm/slab.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n3757 (mm/slab.c:3757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n1842 (drivers/infiniband/core/ucma.c:1842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n135 (kernel/task_work.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n239 (arch/x86/entry/common.c:239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n269 (arch/x86/entry/common.c:269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d15be546031cf65a0fc34879beca02fd90fe7ac7#n393 (arch/x86/entry/common.c:393)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d15be546031cf65a0fc34879beca02fd90fe7ac7 (d15be546031c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)