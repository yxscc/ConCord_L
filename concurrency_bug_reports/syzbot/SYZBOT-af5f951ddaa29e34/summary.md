# SYZBOT-af5f951ddaa29e34 - Syzbot Bug Report

## Title
KMSAN: use-after-free in find_match

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=af5f951ddaa29e341490de756afb056e1c52307c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e08ad80551b4b33c02f2fce1522f6c227d3976cf (net-backports: net: add strict checks in netdev_name_node_alt_destroy())