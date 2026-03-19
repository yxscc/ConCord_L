# SYZBOT-92f220fdbf0eba87 - Syzbot Bug Report

## Title
KMSAN: use-after-free in build_audio_procunit

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=92f220fdbf0eba8781c46e65879a6e0dccb98517
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=976a68f06b2ea49e2ab67a5f84919a8b105db8be (ALSA: usb-audio: Fix incorrect size check for processing/extension units)