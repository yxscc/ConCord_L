# SYZBOT-5013f86be1187ccf - Syzbot Bug Report

## Title
KASAN: use-after-free Read in rdma_resolve_addr

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=5013f86be1187ccf3800
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5fe23f262e0548ca7f19fb79f89059a60d087d22 (ucma: fix a use-after-free in ucma_resolve_ip())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n2981 (drivers/infiniband/core/cma.c:2981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n431 (mm/kasan/report.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n2981 (drivers/infiniband/core/cma.c:2981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n713 (drivers/infiniband/core/ucma.c:713)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n1686 (drivers/infiniband/core/ucma.c:1686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n485 (fs/read_write.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n549 (fs/read_write.c:549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n598 (fs/read_write.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n610 (fs/read_write.c:610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n513 (include/linux/slab.h:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n707 (include/linux/slab.h:707)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n784 (drivers/infiniband/core/cma.c:784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n504 (drivers/infiniband/core/ucma.c:504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n1686 (drivers/infiniband/core/ucma.c:1686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n485 (fs/read_write.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n549 (fs/read_write.c:549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n598 (fs/read_write.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n610 (fs/read_write.c:610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n1739 (drivers/infiniband/core/cma.c:1739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n1765 (drivers/infiniband/core/ucma.c:1765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n278 (fs/file_table.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n309 (fs/file_table.c:309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n193 (include/linux/tracehook.h:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n166 (arch/x86/entry/common.c:166)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n197 (arch/x86/entry/common.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n268 (arch/x86/entry/common.c:268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=846e8dd47c264e0b359afed28ea88e0acdee6818#n293 (arch/x86/entry/common.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=846e8dd47c264e0b359afed28ea88e0acdee6818 (846e8dd47c26)