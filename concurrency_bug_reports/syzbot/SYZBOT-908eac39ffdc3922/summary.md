# SYZBOT-908eac39ffdc3922 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in cma_acquire_dev

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=908eac39ffdc39221032
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5fe23f262e0548ca7f19fb79f89059a60d087d22 (ucma: fix a use-after-free in ucma_resolve_ip())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/rdma/ib_addr.h?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n143 (include/rdma/ib_addr.h:143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n654 (drivers/infiniband/core/cma.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n431 (mm/kasan/report.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/rdma/ib_addr.h?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n143 (include/rdma/ib_addr.h:143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n654 (drivers/infiniband/core/cma.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n3388 (drivers/infiniband/core/cma.c:3388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n2930 (drivers/infiniband/core/cma.c:2930)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n2942 (drivers/infiniband/core/cma.c:2942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n711 (drivers/infiniband/core/ucma.c:711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n1680 (drivers/infiniband/core/ucma.c:1680)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n485 (fs/read_write.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n549 (fs/read_write.c:549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n598 (fs/read_write.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n610 (fs/read_write.c:610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n513 (include/linux/slab.h:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n707 (include/linux/slab.h:707)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n780 (drivers/infiniband/core/cma.c:780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n502 (drivers/infiniband/core/ucma.c:502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n1680 (drivers/infiniband/core/ucma.c:1680)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n485 (fs/read_write.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n549 (fs/read_write.c:549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n598 (fs/read_write.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n610 (fs/read_write.c:610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/cma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n1703 (drivers/infiniband/core/cma.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/infiniband/core/ucma.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n1759 (drivers/infiniband/core/ucma.c:1759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n209 (fs/file_table.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n243 (fs/file_table.c:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n192 (include/linux/tracehook.h:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n166 (arch/x86/entry/common.c:166)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n197 (arch/x86/entry/common.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n268 (arch/x86/entry/common.c:268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc36def997cfd6cbff3eda4f82853a5c311c5466#n293 (arch/x86/entry/common.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fc36def997cfd6cbff3eda4f82853a5c311c5466 (fc36def997cf)