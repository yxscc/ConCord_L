# SYZBOT-a07d0142e74fdd59 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in line6_pcm_acquire

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a07d0142e74fdd595cfb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7f84ff68be05ec7a5d2acf8fdc734fe5897af48f (ALSA: line6: toneport: Fix broken usage of timer for delayed execution)