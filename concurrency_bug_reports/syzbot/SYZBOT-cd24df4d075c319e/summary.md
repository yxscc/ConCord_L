# SYZBOT-cd24df4d075c319e - Syzbot Bug Report

## Title
KASAN: use-after-free Read in usb_autopm_put_interface

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=cd24df4d075c319ebfc5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7a759197974894213621aa65f0571b51904733d6 (USB: usblp: fix use-after-free on disconnect)