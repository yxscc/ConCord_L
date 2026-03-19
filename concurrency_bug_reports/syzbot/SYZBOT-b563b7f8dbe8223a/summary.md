# SYZBOT-b563b7f8dbe8223a - Syzbot Bug Report

## Title
KASAN: use-after-free Read in rsi_rx_done_handler

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b563b7f8dbe8223a51e8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e93cd35101b61e4c79149be2cfc927c4b28dc60c (rsi: fix use-after-free on failed probe and unbind)