# SYZBOT-efea72d4a0a1d035 - Syzbot Bug Report

## Title
KCSAN: data-race in tomoyo_supervisor / tomoyo_supervisor (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=efea72d4a0a1d03596cd
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a8772fad0172aeae339144598b809fd8d4823331 (tomoyo: Use atomic_t for statistics counter)