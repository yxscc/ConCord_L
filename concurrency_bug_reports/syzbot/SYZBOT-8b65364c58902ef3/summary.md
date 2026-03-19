# SYZBOT-8b65364c58902ef3 - Syzbot Bug Report

## Title
KCSAN: data-race in rcu_gp_fqs_check_wake / rcu_preempt_deferred_qs_irqrestore

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=8b65364c58902ef335f11ed14de5e2356eed609a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6935c3983b246d5fbfebd3b891c825e65c118f2d (rcu: Avoid data-race in rcu_gp_fqs_check_wake())