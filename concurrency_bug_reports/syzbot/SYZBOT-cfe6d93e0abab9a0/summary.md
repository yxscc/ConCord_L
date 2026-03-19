# SYZBOT-cfe6d93e0abab9a0 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in iowarrior_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=cfe6d93e0abab9a0de05
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=edc4746f253d907d048de680a621e121517f484b (USB: iowarrior: fix use-after-free on disconnect)
- Fix: https://github.com/google/kasan/commit/d0847550e22d1edb42968581dfc2633edbeeb054 (https://github.com/google/kasan.git d0847550)