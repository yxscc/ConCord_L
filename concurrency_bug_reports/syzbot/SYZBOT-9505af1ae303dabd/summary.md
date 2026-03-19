# SYZBOT-9505af1ae303dabd - Syzbot Bug Report

## Title
KASAN: use-after-free Read in htc_connect_service

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9505af1ae303dabdc646
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ced21a4c726bdc60b1680c050a284b08803bc64c (ath9k: Fix use-after-free Read in htc_connect_service)
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git usb-fuzzer)