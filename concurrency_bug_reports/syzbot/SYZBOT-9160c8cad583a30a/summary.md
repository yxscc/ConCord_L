# SYZBOT-9160c8cad583a30a - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_try_recv_from_queue / unix_dgram_sendmsg

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=9160c8cad583a30a8306efaf24872bc2a4447b04
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=86b18aaa2b5b5bb48e609cd591b3d2d0fdbe0442 (skbuff: fix a data race in skb_queue_len())