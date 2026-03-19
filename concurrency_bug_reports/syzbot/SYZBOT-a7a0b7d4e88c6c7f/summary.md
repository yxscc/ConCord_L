# SYZBOT-a7a0b7d4e88c6c7f - Syzbot Bug Report

## Title
KASAN: use-after-free Read in fsnotify

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a7a0b7d4e88c6c7f5f6d6775f1938ba944d41bd8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b3a0066005821acdc0cdb092cb72587182ab583f (dnotify: Handle errors from fsnotify_add_mark_locked() in fcntl_dirnotify())