# SYZBOT-6b7e985259254623 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_v4_rcv / tcp_v4_rcv

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6b7e9852592546239662625b92f3651b70d76b11
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7170a977743b72cf3eb46ef6ef89885dc7ad3621 (net-backports: net: annotate accesses to sk->sk_incoming_cpu)