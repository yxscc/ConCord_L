# SYZBOT-95c5fc174e0c1865 - Syzbot Bug Report

## Title
KMSAN: use-after-free in ip6_dst_destroy

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=95c5fc174e0c18651c02474215faa6f955141db9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=44bfa9c5e5f06c72540273813e4c66beb5a8c213 (net: rtnetlink: fix bugs in rtnl_alt_ifname())