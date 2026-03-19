# SYZBOT-943336b8fb1a7c0a - Syzbot Bug Report

## Title
KMSAN: use-after-free in sk_forced_mem_schedule

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=943336b8fb1a7c0a6a6688973acb88b47a12d3ed
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf94da6f502d8caecabd56b194541c873c8a7a3c (Bluetooth: Fix invalid-free in bcsp_close())