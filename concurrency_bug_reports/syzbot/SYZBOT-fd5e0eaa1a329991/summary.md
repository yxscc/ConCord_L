# SYZBOT-fd5e0eaa1a329991 - Syzbot Bug Report

## Title
KCSAN: data-race in snd_seq_prioq_cell_out / snd_seq_timer_interrupt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=fd5e0eaa1a32999173b2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dc7497795e014d84699c3b8809ed6df35352dd74 (ALSA: seq: Fix concurrent access to queue current tick/time)