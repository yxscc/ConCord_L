# SYZBOT-f9549f5ee8a5416f - Syzbot Bug Report

## Title
possible deadlock in usb_deregister_dev (2)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=f9549f5ee8a5416f0b95
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=33a7813219f208f4952ece60ee255fd983272dec (USB: legousbtower: fix deadlock on disconnect)
- Fix: https://github.com/google/kasan/commit/f0df5c1be1e9a7b799306416dbee5a9401e8cb9c (https://github.com/google/kasan.git f0df5c1b)