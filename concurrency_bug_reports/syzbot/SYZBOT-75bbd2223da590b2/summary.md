# SYZBOT-75bbd2223da590b2 - Syzbot Bug Report

## Title
KMSAN: use-after-free in __netif_receive_skb_core

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=75bbd2223da590b26b806e1bfb9bb174db4e0cff
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf94da6f502d8caecabd56b194541c873c8a7a3c (Bluetooth: Fix invalid-free in bcsp_close())