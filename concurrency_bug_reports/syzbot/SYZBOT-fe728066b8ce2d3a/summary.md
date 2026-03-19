# SYZBOT-fe728066b8ce2d3a - Syzbot Bug Report

## Title
KCSAN: data-race in udp_set_dev_scratch / udpv6_recvmsg

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=fe728066b8ce2d3a67d81e842c3c103979f0a30b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a793183caa9afae907a0d7ddd2ffd57329369bf5 (udp: fix data-race in udp_set_dev_scratch())