# SYZBOT-da2d9b7773c0b619 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in do_raw_spin_unlock

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=da2d9b7773c0b619d0b1ba50b36a2d08b602ddcb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=153fbd1226fb30b8630802aa5047b8af5ef53c9f (futex: Fix more put_pi_state() vs. exit_pi_state_list() races)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=36ef71cae353f88fd6e095e2aaa3e5953af1685d (36ef71cae353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=49827b977a2e374540bc1bb1dcd9cf72952967d7 (49827b977a2e)