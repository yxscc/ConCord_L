# SYZBOT-0c90fc937c84f97d - Syzbot Bug Report

## Title
KASAN: use-after-free Read in cpia2_usb_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0c90fc937c84f97d0aa6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=eff73de2b1600ad8230692f00bc0ab49b166512a (media: cpia2_usb: first wake up, then free in disconnect)
- Fix: https://github.com/google/kasan/commit/7829a896a5877f791d4ad4a6a81c45f3ce797ead (https://github.com/google/kasan.git usb-fuzzer)