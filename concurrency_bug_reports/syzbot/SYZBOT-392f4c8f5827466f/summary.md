# SYZBOT-392f4c8f5827466f - Syzbot Bug Report

## Title
KCSAN: data-race in icmp_global_allow / icmp_global_allow

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=392f4c8f5827466f42a9a096239d6ade9b9d1814
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bbab7ef235031f6733b5429ae7877bfa22339712 (net-backports: net: icmp: fix data-race in cmp_global_allow())