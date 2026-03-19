# SYZBOT-4f866e8996945198 - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_recv_udp / __udp_enqueue_schedule_skb

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=4f866e89969451980ded62c9325eaf35c57861f4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=137a0dbe3426fd7bcfe3f8117b36a87b3590e4eb (net-backports: udp: use skb_queue_empty_lockless())