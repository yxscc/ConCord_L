# SYZBOT-8a03434002d9f715 - Syzbot Bug Report

## Title
KCSAN: data-race in rcu_gp_fqs_check_wake / rcu_note_context_switch

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=8a03434002d9f7152499335ee2ffded056226701
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6935c3983b246d5fbfebd3b891c825e65c118f2d (rcu: Avoid data-race in rcu_gp_fqs_check_wake())