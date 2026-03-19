# SYZBOT-74e4e16683a9e1dd - Syzbot Bug Report

## Title
KCSAN: data-race in tick_do_update_jiffies64 / tick_do_update_jiffies64 (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=74e4e16683a9e1dd2fece4a54132f3bae698d7c7
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de95a991bb72e009f47e0c4bbc90fc5f594588d5 (net-backports: tick/sched: Annotate lockless access to last_jiffies_update)