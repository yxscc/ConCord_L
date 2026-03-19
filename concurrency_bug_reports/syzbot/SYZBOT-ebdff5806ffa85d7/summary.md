# SYZBOT-ebdff5806ffa85d7 - Syzbot Bug Report

## Title
KMSAN: use-after-free in netdev_state_change

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=ebdff5806ffa85d72b4de2c63478fc4557302450
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=44bfa9c5e5f06c72540273813e4c66beb5a8c213 (net: rtnetlink: fix bugs in rtnl_alt_ifname())