# SYZBOT-7ae8569cfbb6f994 - Syzbot Bug Report

## Title
KCSAN: data-race in __remove_hrtimer / tcp_pacing_check

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7ae8569cfbb6f9945c079c6f6ee956c6cf8ad2d5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=56144737e67329c9aaed15f942d46a6302e2e3d8 (hrtimer: Annotate lockless access to timer->state)