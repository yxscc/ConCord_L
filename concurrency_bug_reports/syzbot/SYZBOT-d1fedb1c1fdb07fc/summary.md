# SYZBOT-d1fedb1c1fdb07fc - Syzbot Bug Report

## Title
KASAN: use-after-free Read in usb_free_coherent

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d1fedb1c1fdb07fca507
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fc05481b2fcabaaeccf63e32ac1baab54e5b6963 (usb: yurex: Fix use-after-free in yurex_delete)