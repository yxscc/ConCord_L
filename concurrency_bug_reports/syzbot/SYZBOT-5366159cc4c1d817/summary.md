# SYZBOT-5366159cc4c1d817 - Syzbot Bug Report

## Title
KCSAN: data-race in mod_timer / run_timer_softirq

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=5366159cc4c1d8172cbb934b95807fb5bb63d087
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=56144737e67329c9aaed15f942d46a6302e2e3d8 (net-backports: hrtimer: Annotate lockless access to timer->state)