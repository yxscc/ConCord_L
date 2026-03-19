# SYZBOT-9269ae80345087b8 - Syzbot Bug Report

## Title
net-next boot error: KASAN: use-after-free Write in call_usermodehelper_exec_work

- **Crash Type**: net-next boot error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9269ae80345087b898d0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bf956be520fb534510e31564231163aa05f7f091 (umh: fix race condition)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/umh.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n195 (kernel/umh.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n437 (mm/kasan/report.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/umh.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n195 (kernel/umh.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n2153 (kernel/workqueue.c:2153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n2296 (kernel/workqueue.c:2296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n240 (kernel/kthread.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=3a979e8c07e3ee9933016368db0a55943b00a089#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=3a979e8c07e3ee9933016368db0a55943b00a089#n513 (include/linux/slab.h:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=3a979e8c07e3ee9933016368db0a55943b00a089#n706 (include/linux/slab.h:706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/umh.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n382 (kernel/umh.c:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/kobject_uevent.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n608 (lib/kobject_uevent.c:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/kobject_uevent.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n636 (lib/kobject_uevent.c:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/base/core.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n1867 (drivers/base/core.c:1867)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/base/core.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n2464 (drivers/base/core.c:2464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/base/core.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n2583 (drivers/base/core.c:2583)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/char/misc.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n206 (drivers/char/misc.c:206)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/android/binder.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n5605 (drivers/android/binder.c:5605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/android/binder.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n5676 (drivers/android/binder.c:5676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/init/main.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n884 (init/main.c:884)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/init/main.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n952 (init/main.c:952)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/init/main.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n960 (init/main.c:960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/init/main.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n978 (init/main.c:978)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/init/main.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n1135 (init/main.c:1135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/init/main.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n1061 (init/main.c:1061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=3a979e8c07e3ee9933016368db0a55943b00a089#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/umh.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n45 (kernel/umh.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/umh.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n59 (kernel/umh.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/umh.c?id=3a979e8c07e3ee9933016368db0a55943b00a089#n116 (kernel/umh.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=3a979e8c07e3ee9933016368db0a55943b00a089#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3a979e8c07e3ee9933016368db0a55943b00a089 (3a979e8c07e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7170e6045a6a8b33f4fa5753589dc77b16198e2d (7170e6045a6a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1ffdd8e1643f6ce28792edd3314be84167faabf1 (1ffdd8e1643f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=21ad1173589ef63a93f94e05c879393e2c27588c (21ad1173589e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4b8e6ac41a594ea67ded6af6af5935f03221ea4c (4b8e6ac41a59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=ae40832e53c33fab2755571dabc1378117bc50d4 (ae40832e53c3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=cb1603948a0b80f27d2525bb7ac0d4bbb3849926 (cb1603948a0b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5b79c2af667c0e2684f2a6dbf6439074b78f490c (5b79c2af667c)