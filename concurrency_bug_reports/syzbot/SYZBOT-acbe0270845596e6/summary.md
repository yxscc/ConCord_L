# SYZBOT-acbe0270845596e6 - Syzbot Bug Report

## Title
KCSAN: data-race in eth_header_cache / neigh_resolve_output

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=acbe0270845596e6b50e2a92f7240bc88ea9cdf0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c305c6ae79e2ce20c22660ceda94f0d86d639a82 (net-backports: net: add annotations on hh->hh_len lockless accesses)