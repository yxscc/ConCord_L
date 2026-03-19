# SYZBOT-b29250c3325abff0 - Syzbot Bug Report

## Title
KMSAN: use-after-free in mutex_spin_on_owner

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b29250c3325abff000a9bd13492e480ee09156ca
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=edc4746f253d907d048de680a621e121517f484b (USB: iowarrior: fix use-after-free on disconnect)