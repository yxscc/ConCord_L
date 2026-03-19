# SYZBOT-02df934e0758de20 - Syzbot Bug Report

## Title
upstream boot error: KASAN: use-after-free Write in call_usermodehelper_exec_work

- **Crash Type**: upstream boot error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=02df934e0758de208d96f61489b97b7e6268b490
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bf956be520fb534510e31564231163aa05f7f091 (umh: fix race condition)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n195 (kernel/umh.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n437 (mm/kasan/report.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n195 (kernel/umh.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n2153 (kernel/workqueue.c:2153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n2296 (kernel/workqueue.c:2296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n240 (kernel/kthread.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n513 (include/linux/slab.h:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n706 (include/linux/slab.h:706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n382 (kernel/umh.c:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/kobject_uevent.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n608 (lib/kobject_uevent.c:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/kobject_uevent.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n636 (lib/kobject_uevent.c:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/params.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n798 (kernel/params.c:798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/params.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n833 (kernel/params.c:833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/params.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n954 (kernel/params.c:954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n884 (init/main.c:884)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n952 (init/main.c:952)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n960 (init/main.c:960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n978 (init/main.c:978)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n1135 (init/main.c:1135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n1061 (init/main.c:1061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n45 (kernel/umh.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n59 (kernel/umh.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n116 (kernel/umh.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3ca24ce9ff764bc27bceb9b2fd8ece74846c3fd3 (3ca24ce9ff76)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7d3bf613e99abbd96ac7b90ee3694a246c975021 (7d3bf613e99a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=410feb75de245664d66bc05ab2e2412751d10acf (410feb75de24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=410feb75de245664d66bc05ab2e2412751d10acf (410feb75de24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a16afaf7928b74c30a4727cdcaa67bd10675a55d (a16afaf7928b)