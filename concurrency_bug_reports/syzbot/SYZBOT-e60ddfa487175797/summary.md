# SYZBOT-e60ddfa487175797 - Syzbot Bug Report

## Title
KCSAN: data-race in snd_seq_check_queue / snd_seq_control_queue

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e60ddfa48717579799dd
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bb51e669fa49feb5904f452b2991b240ef31bc97 (ALSA: seq: Avoid concurrent access to queue flags)