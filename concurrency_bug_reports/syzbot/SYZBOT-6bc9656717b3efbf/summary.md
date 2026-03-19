# SYZBOT-6bc9656717b3efbf - Syzbot Bug Report

## Title
KCSAN: data-race in neigh_resolve_output / neigh_resolve_output

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6bc9656717b3efbf3952fca2f2e81691e64bb63d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1b53d64435d56902fc234ff2507142d971a09687 (net-backports: net: fix data-race in neigh_event_send())