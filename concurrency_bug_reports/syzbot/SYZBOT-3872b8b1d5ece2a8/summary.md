# SYZBOT-3872b8b1d5ece2a8 - Syzbot Bug Report

## Title
KCSAN: data-race in __rcu_read_unlock / sync_rcu_exp_select_node_cpus (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=3872b8b1d5ece2a81864f8e4b673c30e1682c026
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=314eeb43e5f22856b281c91c966e51e5782a3498 (rcu: Add *_ONCE() and data_race() to rcu_node ->exp_tasks plus locking)