# SYZBOT-52cb782c704e243e - Syzbot Bug Report

## Title
KCSAN: data-race in find_match / find_match

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=52cb782c704e243e4f464716afa8a6ebaae6d53d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1bef4c223b8588cf50433bdc2c6953d82949b3b3 (net-backports: ipv6: fixes rt6_probe() and fib6_nh->last_probe init)