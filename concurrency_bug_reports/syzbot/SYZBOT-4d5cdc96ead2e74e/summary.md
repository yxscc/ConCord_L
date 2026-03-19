# SYZBOT-4d5cdc96ead2e74e - Syzbot Bug Report

## Title
KASAN: use-after-free Read in bpf_get_prog_name

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=4d5cdc96ead2e74e7f90
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c751798aa224fadc5124b49eeb38fb468c0fa039 (bpf: fix use after free in prog symbol exposure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/vsprintf.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n605 (lib/vsprintf.c:605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n482 (mm/kasan/report.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n612 (mm/kasan/common.c:612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/generic_report.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n129 (mm/kasan/generic_report.c:129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/vsprintf.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n605 (lib/vsprintf.c:605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/vsprintf.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n668 (lib/vsprintf.c:668)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/vsprintf.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2503 (lib/vsprintf.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/vsprintf.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2636 (lib/vsprintf.c:2636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n570 (kernel/bpf/core.c:570)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/events/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n7883 (kernel/events/core.c:7883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/events/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n7914 (kernel/events/core.c:7914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n1723 (kernel/bpf/syscall.c:1723)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2849 (kernel/bpf/syscall.c:2849)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2808 (kernel/bpf/syscall.c:2808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2808 (kernel/bpf/syscall.c:2808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n296 (arch/x86/entry/common.c:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n69 (mm/kasan/common.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n77 (mm/kasan/common.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n487 (mm/kasan/common.c:487)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n460 (mm/kasan/common.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n501 (mm/kasan/common.c:501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n3550 (mm/slab.c:3550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n552 (include/linux/slab.h:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n748 (include/linux/slab.h:748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n88 (kernel/bpf/core.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n110 (kernel/bpf/core.c:110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n1652 (kernel/bpf/syscall.c:1652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2849 (kernel/bpf/syscall.c:2849)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2808 (kernel/bpf/syscall.c:2808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2808 (kernel/bpf/syscall.c:2808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n296 (arch/x86/entry/common.c:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n69 (mm/kasan/common.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n77 (mm/kasan/common.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n449 (mm/kasan/common.c:449)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n457 (mm/kasan/common.c:457)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n3425 (mm/slab.c:3425)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n258 (kernel/bpf/core.c:258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/core.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n1982 (kernel/bpf/core.c:1982)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/workqueue.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/workqueue.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/kthread.c?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n255 (kernel/kthread.c:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/entry_64.S?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d#n352 (arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=192f0f8e9db7efe4ac98d47f5fa4334e43c1204d (192f0f8e9db7)