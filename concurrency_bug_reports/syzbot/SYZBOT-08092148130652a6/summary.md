# SYZBOT-08092148130652a6 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in addr_resolve

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=08092148130652a6faae
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f6a9d47ae6854980fc4b1676f1fe9f9fa45ea4e2 (RDMA/cma: Execute rdma_cm destruction from a handler properly)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/addr.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n437 (drivers/infiniband/core/addr.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/addr.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n588 (drivers/infiniband/core/addr.c:588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/addr.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n437 (drivers/infiniband/core/addr.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/addr.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n588 (drivers/infiniband/core/addr.c:588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/addr.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n628 (drivers/infiniband/core/addr.c:628)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2268 (kernel/workqueue.c:2268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2414 (kernel/workqueue.c:2414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n268 (kernel/kthread.c:268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n351 (arch/x86/entry/entry_64.S:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n494 (mm/kasan/common.c:494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n3551 (mm/slab.c:3551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n555 (include/linux/slab.h:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n669 (include/linux/slab.h:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n861 (drivers/infiniband/core/cma.c:861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n503 (drivers/infiniband/core/ucma.c:503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n1729 (drivers/infiniband/core/ucma.c:1729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n495 (fs/read_write.c:495)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n559 (fs/read_write.c:559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n612 (fs/read_write.c:612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n316 (mm/kasan/common.c:316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n455 (mm/kasan/common.c:455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n3426 (mm/slab.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n3757 (mm/slab.c:3757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n1807 (drivers/infiniband/core/ucma.c:1807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n123 (kernel/task_work.c:123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n165 (arch/x86/entry/common.c:165)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n196 (arch/x86/entry/common.c:196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)