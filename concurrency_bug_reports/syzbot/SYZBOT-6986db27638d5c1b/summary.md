# SYZBOT-6986db27638d5c1b - Syzbot Bug Report

## Title
KMSAN: use-after-free in skb_dequeue

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6986db27638d5c1b5d0378c23a70c380e78c68e2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf94da6f502d8caecabd56b194541c873c8a7a3c (Bluetooth: Fix invalid-free in bcsp_close())