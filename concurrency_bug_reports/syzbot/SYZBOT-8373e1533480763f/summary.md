# SYZBOT-8373e1533480763f - Syzbot Bug Report

## Title
KMSAN: use-after-free in __pm_runtime_resume

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=8373e1533480763fedb7b94aafaea0b1d4a60026
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5f9242775bb61f390f0885f23fc16397262c7538 (HID: logitech: Fix general protection fault caused by Logitech driver)