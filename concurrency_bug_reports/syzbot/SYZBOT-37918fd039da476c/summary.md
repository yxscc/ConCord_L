# SYZBOT-37918fd039da476c - Syzbot Bug Report

## Title
KCSAN: data-race in update_defense_level / update_defense_level (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=37918fd039da476cb88c0fc347cd23bb446c56f1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c24b75e0f9239e78105f81c5f03a751641eb07ef (ipvs: move old_secure_tcp into struct netns_ipvs)