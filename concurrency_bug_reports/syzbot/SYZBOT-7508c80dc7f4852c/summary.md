# SYZBOT-7508c80dc7f4852c - Syzbot Bug Report

## Title
KCSAN: data-race in udp6_lib_lookup2 / udpv6_queue_rcv_one_skb

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7508c80dc7f4852c9886ddbde86dfae430f102e6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7170a977743b72cf3eb46ef6ef89885dc7ad3621 (net: annotate accesses to sk->sk_incoming_cpu)