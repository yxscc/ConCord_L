# SYZBOT-e1ef0e5fa7ac4b50 - Syzbot Bug Report

## Title
KCSAN: data-race in __ip4_datagram_connect / raw_bind

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e1ef0e5fa7ac4b5028e6c6e7f35829a63fbb3af6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=25c7a6d1f90e208ec27ca854b1381ed39842ec57 (net: avoid potential false sharing in neighbor related code)