# SYZBOT-19df89b6a1c1aa59 - Syzbot Bug Report

## Title
possible deadlock in open_rio (3)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=19df89b6a1c1aa59be2b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9472aff16ca0fd9351eea7773facef364743088f (USB: rio500: Fix lockdep violation)