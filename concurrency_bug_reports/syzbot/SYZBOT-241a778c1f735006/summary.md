# SYZBOT-241a778c1f735006 - Syzbot Bug Report

## Title
KCSAN: data-race in udpv6_queue_rcv_one_skb / udpv6_queue_rcv_one_skb

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=241a778c1f7350062056ca29cc70034ed12c4d93
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ee8d153d46a3b98c064ee15c0c0a3bbf1450e5a1 (net-backports: net: annotate lockless accesses to sk->sk_napi_id)