# SYZBOT-134336b86f728d6e - Syzbot Bug Report

## Title
KCSAN: data-race in find_next_bit / rcu_report_exp_cpu_mult

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=134336b86f728d6e55a0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=15c7c972cd26d89a26788e609c53b5a465324a6c (rcu: Use *_ONCE() to protect lockless ->expmask accesses)