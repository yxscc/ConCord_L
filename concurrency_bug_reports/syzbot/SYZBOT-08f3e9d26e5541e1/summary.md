# SYZBOT-08f3e9d26e5541e1 - Syzbot Bug Report

## Title
KCSAN: data-race in process_srcu / synchronize_srcu

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=08f3e9d26e5541e1ecf2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=844a378de3372c923909681706d62336d702531e (srcu: Apply *_ONCE() to ->srcu_last_gp_end)