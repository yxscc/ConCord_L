# SYZBOT-a272e436768cb0c6 - Syzbot Bug Report

## Title
KMSAN: use-after-free in usb_autopm_put_interface

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a272e436768cb0c635e66632f64fb10acbbc2111
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7a759197974894213621aa65f0571b51904733d6 (USB: usblp: fix use-after-free on disconnect)