# SYZBOT-99f4ddade3c22ab0 - Syzbot Bug Report

## Title
KCSAN: data-race in __rcu_read_unlock / sync_rcu_exp_select_cpus

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=99f4ddade3c22ab0cf23
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c51f83c315c392d9776c33eb16a2fe1349d65c7f (rcu: Use READ_ONCE() for ->expmask in rcu_read_unlock_special())