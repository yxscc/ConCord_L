# SYZBOT-cb035c75c03dbe34 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in pn533_send_complete

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=cb035c75c03dbe34b796
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6af3aa57a0984e061f61308fe181a9a12359fecc (NFC: pn533: fix use-after-free and memleaks)