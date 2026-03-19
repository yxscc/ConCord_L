# SYZBOT-2e4de7fe846aba66 - Syzbot Bug Report

## Title
KCSAN: data-race in gro_normal_list.part.0 / napi_busy_loop

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=2e4de7fe846aba6696770788e1c19316200199cc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c39e342a050a4425348e6fe7f75827c0a1a7ebc5 (net-backports: tun: fix data-race in gro_normal_list())