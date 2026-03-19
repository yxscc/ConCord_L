# SYZBOT-784ccb935f9900cc - Syzbot Bug Report

## Title
KASAN: use-after-free Write in hiddev_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=784ccb935f9900cc7c9e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5c02c447eaeda29d3da121a2e17b97ccaf579b51 (HID: hiddev: Fix race in in hiddev_disconnect())