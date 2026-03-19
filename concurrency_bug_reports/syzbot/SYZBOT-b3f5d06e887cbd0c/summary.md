# SYZBOT-b3f5d06e887cbd0c - Syzbot Bug Report

## Title
KCSAN: data-race in datagram_poll / skb_queue_tail

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b3f5d06e887cbd0c91c0caeeea62be6238375f92
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3ef7cf57c72f32f61e97f8fa401bc39ea1f1a5d4 (net-backports: net: use skb_queue_empty_lockless() in poll() handlers)