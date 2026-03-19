# SYZBOT-993cb4cfcbbff394 - Syzbot Bug Report

## Title
suspicious RCU usage at sound/core/pcm_lib.c:LINE

- **Crash Type**: suspicious RCU usage at sound/core/pcm_lib.c
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=993cb4cfcbbff3947c21
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=29159a4ed7044c52e3e2cf1a9fb55cec4745c60b (ALSA: pcm: Abort properly at pending signal in OSS read/write loops)