# SYZBOT-479918f96105d14c - Syzbot Bug Report

## Title
KCSAN: data-race in first_packet_length / udp_poll

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=479918f96105d14cf489f0c5f4bede2668aad6e4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=137a0dbe3426fd7bcfe3f8117b36a87b3590e4eb (net-backports: udp: use skb_queue_empty_lockless())