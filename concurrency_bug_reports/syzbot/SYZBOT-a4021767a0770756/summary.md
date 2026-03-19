# SYZBOT-a4021767a0770756 - Syzbot Bug Report

## Title
KMSAN: use-after-free in iowarrior_disconnect

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a4021767a07707560707b1a1bd47e35d233812c1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=edc4746f253d907d048de680a621e121517f484b (USB: iowarrior: fix use-after-free on disconnect)