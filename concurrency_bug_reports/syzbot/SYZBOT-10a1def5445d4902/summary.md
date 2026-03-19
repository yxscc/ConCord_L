# SYZBOT-10a1def5445d4902 - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_wait_for_more_packets / __udp_enqueue_schedule_skb

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=10a1def5445d49022f4d88ec722a58244011cb29
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c422d0ce97552dde4a97e6290de70ec6efb0fc6 (net-backports: net: add READ_ONCE() annotation in __skb_wait_for_more_packets())