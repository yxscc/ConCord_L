# SYZBOT-62955e4f963d38ab - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_event_new_data_sent / tcp_stream_memory_free

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=62955e4f963d38ab60e9189adabb52e52bb48e56
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e0d694d638dba768b47be31c22e1a9b4f862f561 (tcp: annotate tp->snd_nxt lockless reads)