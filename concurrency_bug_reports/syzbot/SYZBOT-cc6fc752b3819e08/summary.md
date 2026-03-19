# SYZBOT-cc6fc752b3819e08 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in ucma_close (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=cc6fc752b3819e082d0c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f5449e74802c1112dea984aec8af7a33c4516af1 (RDMA/ucma: Rework ucma_migrate_id() to avoid races with destroy)
- Fix: https://github.com/jgunthorpe/linux/commit/7c003f9ac371ee59afadaa31d4e84817a2ee92bb (https://github.com/jgunthorpe/linux ucma_migrate_fix)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git/commit/?id=308571debccd7004acf02ea1b7163a96ad772292 (git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git 308571debccd7004acf02ea1b7163a96ad772292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=581cb3a26baf846ee9636214afaa5333919875b1 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n1839 (drivers/infiniband/core/ucma.c:1839)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n1839 (drivers/infiniband/core/ucma.c:1839)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n141 (kernel/task_work.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n163 (kernel/entry/common.c:163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n190 (kernel/entry/common.c:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n265 (kernel/entry/common.c:265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n3550 (mm/slab.c:3550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n554 (include/linux/slab.h:554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n666 (include/linux/slab.h:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n212 (drivers/infiniband/core/ucma.c:212)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n502 (drivers/infiniband/core/ucma.c:502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n1768 (drivers/infiniband/core/ucma.c:1768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n576 (fs/read_write.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n631 (fs/read_write.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n3418 (mm/slab.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n600 (drivers/infiniband/core/ucma.c:600)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n644 (drivers/infiniband/core/ucma.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n1768 (drivers/infiniband/core/ucma.c:1768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n576 (fs/read_write.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n631 (fs/read_write.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8 (34d4ddd359db)