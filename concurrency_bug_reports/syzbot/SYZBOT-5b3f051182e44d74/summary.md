# SYZBOT-5b3f051182e44d74 - Syzbot Bug Report

## Title
KCSAN: data-race in ip_finish_output2 / ip_finish_output2

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=5b3f051182e44d743084d1d23300f6e6bd60bb44
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=25c7a6d1f90e208ec27ca854b1381ed39842ec57 (net: avoid potential false sharing in neighbor related code)