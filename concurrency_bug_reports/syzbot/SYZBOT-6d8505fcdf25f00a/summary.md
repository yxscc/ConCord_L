# SYZBOT-6d8505fcdf25f00a - Syzbot Bug Report

## Title
KASAN: use-after-free Read in chaoskey_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6d8505fcdf25f00ac276
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=93ddb1f56ae102f14f9e46a9a9c8017faa970003 (USB: chaoskey: fix use-after-free on release)
- Fix: https://github.com/google/kasan/commit/ff6409a6ec3581d8431f4c592570cdd5e95f921f (https://github.com/google/kasan.git ff6409a6)
- Fix: https://github.com/google/kasan/commit/ff6409a6ec3581d8431f4c592570cdd5e95f921f (https://github.com/google/kasan.git ff6409a6)
- Fix: https://github.com/google/kasan/commit/ff6409a6ec3581d8431f4c592570cdd5e95f921f (https://github.com/google/kasan.git ff6409a6)