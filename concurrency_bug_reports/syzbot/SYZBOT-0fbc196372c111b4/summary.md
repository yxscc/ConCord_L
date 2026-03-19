# SYZBOT-0fbc196372c111b4 - Syzbot Bug Report

## Title
KMSAN: use-after-free in l3mdev_master_ifindex_rcu

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0fbc196372c111b424b43f4f004b4f4c2ca878de
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e08ad80551b4b33c02f2fce1522f6c227d3976cf (net: add strict checks in netdev_name_node_alt_destroy())