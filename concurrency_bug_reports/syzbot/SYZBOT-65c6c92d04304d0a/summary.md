# SYZBOT-65c6c92d04304d0a - Syzbot Bug Report

## Title
KCSAN: data-race in queue_access_lock / snd_seq_check_queue

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=65c6c92d04304d0a8efc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bb51e669fa49feb5904f452b2991b240ef31bc97 (ALSA: seq: Avoid concurrent access to queue flags)