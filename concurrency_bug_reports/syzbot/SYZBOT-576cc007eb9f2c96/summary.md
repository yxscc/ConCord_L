# SYZBOT-576cc007eb9f2c96 - Syzbot Bug Report

## Title
KCSAN: data-race in __snd_rawmidi_transmit_ack / snd_rawmidi_write

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=576cc007eb9f2c968200
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dfa9a5efe8b932a84b3b319250aa3ac60c20f876 (ALSA: rawmidi: Avoid bit fields for state flags)