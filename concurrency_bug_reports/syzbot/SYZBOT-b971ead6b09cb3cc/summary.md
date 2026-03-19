# SYZBOT-b971ead6b09cb3cc - Syzbot Bug Report

## Title
KCSAN: data-race in __remove_hrtimer / __tcp_ack_snd_check

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b971ead6b09cb3cc7c5c617e90c66c4a38c9a4e5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=56144737e67329c9aaed15f942d46a6302e2e3d8 (hrtimer: Annotate lockless access to timer->state)