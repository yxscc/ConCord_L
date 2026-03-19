# SYZBOT-f9840f7dcd20e3e7 - Syzbot Bug Report

## Title
KMSAN: use-after-free in __skb_try_recv_from_queue

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f9840f7dcd20e3e742300738a12832c193f72ec4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf94da6f502d8caecabd56b194541c873c8a7a3c (Bluetooth: Fix invalid-free in bcsp_close())