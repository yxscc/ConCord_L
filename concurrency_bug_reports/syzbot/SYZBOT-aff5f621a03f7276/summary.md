# SYZBOT-aff5f621a03f7276 - Syzbot Bug Report

## Title
KCSAN: data-race in sk_stream_wait_memory / tcp_fragment

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=aff5f621a03f7276dd19a383a0d0d443657951fe
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ab4e846a82d0ae00176de19f2db3c5c64f8eb5f2 (tcp: annotate sk->sk_wmem_queued lockless reads)