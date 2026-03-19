# SYZBOT-e29b17e5042bbc56 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in mcba_usb_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e29b17e5042bbc56fae9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4d6636498c41891d0482a914dd570343a838ad79 (can: mcba_usb: fix use-after-free on disconnect)