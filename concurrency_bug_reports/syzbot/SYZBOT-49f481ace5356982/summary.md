# SYZBOT-49f481ace5356982 - Syzbot Bug Report

## Title
WARNING: possible circular locking dependency detected (5)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=49f481ace5356982f6084b7bdac96e16d216760a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9f7c02e031570e8291a63162c6c046dc15ff85b0 (nbd: restrict sockets to TCP and UDP)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=8736259279a3a17739dfedc89801eda88332c1ee (8736259279a3)