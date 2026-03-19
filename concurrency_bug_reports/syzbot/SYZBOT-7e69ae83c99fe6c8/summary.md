# SYZBOT-7e69ae83c99fe6c8 - Syzbot Bug Report

## Title
KCSAN: data-race in tun_get_user / tun_net_get_stats64

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7e69ae83c99fe6c81479b0ea2176187f407277f6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de7d5084d82794a8e83afb994fcb07f82da3cd7b (net-backports: net: provide dev_lstats_read() helper)