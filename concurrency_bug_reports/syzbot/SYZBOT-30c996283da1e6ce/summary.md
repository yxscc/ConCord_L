# SYZBOT-30c996283da1e6ce - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_chrono_stop / tcp_recvmsg

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=30c996283da1e6cea5e9106d2f522b12831cf64c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a5a7daa52edb5197a3b696afee13ef174dc2e993 (net-backports: tcp: fix data-race in tcp_recvmsg())