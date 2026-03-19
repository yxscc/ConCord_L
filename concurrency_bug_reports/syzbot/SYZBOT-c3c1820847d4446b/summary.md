# SYZBOT-c3c1820847d4446b - Syzbot Bug Report

## Title
KMSAN: use-after-free in adu_disconnect

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c3c1820847d4446bca796c13af7332da1ee757ef
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=44efc269db7929f6275a1fa927ef082e533ecde0 (USB: adutux: fix use-after-free on disconnect)