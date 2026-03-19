# SYZBOT-d8fe95298ef830cd - Syzbot Bug Report

## Title
possible deadlock in flush_work (2)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d8fe95298ef830cd7d05e33eefa4a5a6f6f334d4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=528fd3547bad0bdd31c8f987e5bd00c83df8af39 (SUNRPC: Destroy transport from the system workqueue)