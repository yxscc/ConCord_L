# SYZBOT-572cfde68d72a02f - Syzbot Bug Report

## Title
KMSAN: use-after-free in hidraw_ioctl

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=572cfde68d72a02f41e60c6a6c060157c6e6a750
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=416dacb819f59180e4d86a5550052033ebb6d72c (HID: hidraw: Fix invalid read in hidraw_ioctl)