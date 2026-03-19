# SYZBOT-c5d03165a1bd1dea - Syzbot Bug Report

## Title
KCSAN: data-race in taskstats_exit / taskstats_exit

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c5d03165a1bd1dead0c1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0b8d616fb5a8ffa307b1d3af37f55c15dae14f28 (taskstats: fix data-race)