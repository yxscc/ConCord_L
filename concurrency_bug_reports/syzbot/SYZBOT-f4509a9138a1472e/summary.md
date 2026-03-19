# SYZBOT-f4509a9138a1472e - Syzbot Bug Report

## Title
KASAN: use-after-free Read in atusb_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=f4509a9138a1472e7e80
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7fd25e6fc035f4b04b75bca6d7e8daa069603a76 (ieee802154: atusb: fix use-after-free at disconnect)
- Fix: https://github.com/google/kasan/commit/f0df5c1be1e9a7b799306416dbee5a9401e8cb9c (https://github.com/google/kasan.git f0df5c1b)