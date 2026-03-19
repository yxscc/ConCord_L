# SYZBOT-48df349490c36f9f - Syzbot Bug Report

## Title
KASAN: use-after-free Read in snd_info_free_entry

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=48df349490c36f9f54ab
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2a3f7221acddfe1caa9ff09b3a8158c39b2fdeac (ALSA: core: Fix card races between register and disconnect)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8c2f870890fd28e023b0fcf49dcee333f2c8bad7 (ALSA: info: Fix racy addition/deletion of nodes)