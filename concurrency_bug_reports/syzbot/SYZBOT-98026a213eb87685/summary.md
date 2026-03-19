# SYZBOT-98026a213eb87685 - Syzbot Bug Report

## Title
KMSAN: use-after-free in inet_gifconf

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=98026a213eb876853bdf863dd319d617b6614bc6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e08ad80551b4b33c02f2fce1522f6c227d3976cf (net-backports: net: add strict checks in netdev_name_node_alt_destroy())