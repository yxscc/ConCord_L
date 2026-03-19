# SYZBOT-0b6dd59ca478c425 - Syzbot Bug Report

## Title
KMSAN: use-after-free in dev_alloc_name_ns

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0b6dd59ca478c42517171884a6aa0329337c4915
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e08ad80551b4b33c02f2fce1522f6c227d3976cf (net: add strict checks in netdev_name_node_alt_destroy())