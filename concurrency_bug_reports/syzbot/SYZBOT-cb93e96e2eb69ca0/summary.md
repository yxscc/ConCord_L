# SYZBOT-cb93e96e2eb69ca0 - Syzbot Bug Report

## Title
KCSAN: data-race in inet_putpeer / inet_putpeer

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=cb93e96e2eb69ca021f2fb6769250ad8bda0d9dc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=71685eb4ce80ae9c49eff82ca4dd15acab215de9 (inetpeer: fix data-race in inet_putpeer / inet_putpeer)