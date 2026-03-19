# SYZBOT-30cf45ebfe0b0c48 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in ld_usb_release

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=30cf45ebfe0b0c4847a1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=303911cfc5b95d33687d9046133ff184cf5043ff (USB: core: Fix races in character device registration and deregistraion)
- Fix: https://github.com/google/kasan/commit/e96407b497622d03f088bcf17d2c8c5a1ab066c8 (https://github.com/google/kasan.git e96407b4)