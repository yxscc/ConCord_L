# SYZBOT-8455e6d785a89e34 - Syzbot Bug Report

## Title
KCSAN: data-race in __rcu_read_unlock / rcu_report_exp_cpu_mult

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=8455e6d785a89e341ce1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c51f83c315c392d9776c33eb16a2fe1349d65c7f (rcu: Use READ_ONCE() for ->expmask in rcu_read_unlock_special())