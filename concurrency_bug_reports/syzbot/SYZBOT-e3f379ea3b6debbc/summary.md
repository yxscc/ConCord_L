# SYZBOT-e3f379ea3b6debbc - Syzbot Bug Report

## Title
KCSAN: data-race in __nf_ct_refresh_acct / __nf_ct_refresh_acct

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e3f379ea3b6debbc0302104395880bce18865176
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e37542ba111f3974dc622ae0a21c1787318de500 (net-backports: netfilter: conntrack: avoid possible false sharing)