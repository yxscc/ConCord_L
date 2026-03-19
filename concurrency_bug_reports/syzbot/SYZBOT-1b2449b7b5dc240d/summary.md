# SYZBOT-1b2449b7b5dc240d - Syzbot Bug Report

## Title
KASAN: use-after-free Read in device_release_driver_internal

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=1b2449b7b5dc240d107a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c52873e5a1ef72f845526d9f6a50704433f9c625 (usb: cdc-acm: make sure a refcount is taken early enough)
- Fix: https://github.com/google/kasan/commit/6a3599ceaa3950b080f1f1d4e29fbe1e8b3f88a7 (https://github.com/google/kasan.git 6a3599ce)
- Fix: https://github.com/google/kasan/commit/6a3599ceaa3950b080f1f1d4e29fbe1e8b3f88a7 (https://github.com/google/kasan.git 6a3599ce)
- Fix: https://github.com/google/kasan/commit/6a3599ceaa3950b080f1f1d4e29fbe1e8b3f88a7 (https://github.com/google/kasan.git 6a3599ce)
- Fix: https://github.com/google/kasan/commit/6a3599ceaa3950b080f1f1d4e29fbe1e8b3f88a7 (https://github.com/google/kasan.git 6a3599ce)