# SYZBOT-ff1d447ba67b1658 - Syzbot Bug Report

## Title
KMSAN: use-after-free in netlink_recvmsg

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=ff1d447ba67b1658d840dac26f4e157357c2c7a1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf94da6f502d8caecabd56b194541c873c8a7a3c (Bluetooth: Fix invalid-free in bcsp_close())