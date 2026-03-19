# SYZBOT-2be2f8da254ea650 - Syzbot Bug Report

## Title
KCSAN: data-race in fanout_demux_rollover / fanout_demux_rollover

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=2be2f8da254ea6503982590d5b56c22bd09dce90
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b756ad928d98e5ef0b74af7546a6a31a8dadde00 (net-backports: packet: fix data-race in fanout_flow_is_huge())