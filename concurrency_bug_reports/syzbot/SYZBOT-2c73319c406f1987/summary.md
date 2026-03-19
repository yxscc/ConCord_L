# SYZBOT-2c73319c406f1987 - Syzbot Bug Report

## Title
bpf-next boot error: KASAN: use-after-free Write in call_usermodehelper_exec_work

- **Crash Type**: bpf-next boot error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2c73319c406f1987d156
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bf956be520fb534510e31564231163aa05f7f091 (umh: fix race condition)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/umh.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n195 (kernel/umh.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n437 (mm/kasan/report.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/umh.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n195 (kernel/umh.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/workqueue.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n2145 (kernel/workqueue.c:2145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/workqueue.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n2279 (kernel/workqueue.c:2279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/kthread.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n240 (kernel/kthread.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/entry_64.S?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n512 (include/linux/slab.h:512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n701 (include/linux/slab.h:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/umh.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n382 (kernel/umh.c:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/kobject_uevent.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n608 (lib/kobject_uevent.c:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/kobject_uevent.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n636 (lib/kobject_uevent.c:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/params.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n798 (kernel/params.c:798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/params.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n833 (kernel/params.c:833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/params.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n954 (kernel/params.c:954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/init/main.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n884 (init/main.c:884)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/init/main.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n952 (init/main.c:952)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/init/main.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n960 (init/main.c:960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/init/main.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n978 (init/main.c:978)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/init/main.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n1135 (init/main.c:1135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/init/main.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n1061 (init/main.c:1061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/entry_64.S?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/umh.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n45 (kernel/umh.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/umh.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n59 (kernel/umh.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/umh.c?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n116 (kernel/umh.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/entry_64.S?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd (75d4e704fa8d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=9fa06104a235f64d6a2bf3012cc9966e8e4be5eb (9fa06104a235)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=69b450789136f70005f8d36315d875158ea430cf (69b450789136)