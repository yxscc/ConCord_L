# SYZBOT-fc7503c25f77e149 - Syzbot Bug Report

## Title
KMSAN: use-after-free in kfree_skb

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=fc7503c25f77e149f4a351e493b42f6a1846a9c5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf94da6f502d8caecabd56b194541c873c8a7a3c (Bluetooth: Fix invalid-free in bcsp_close())