# SYZBOT-495dab1f175edc9c - Syzbot Bug Report

## Title
KASAN: use-after-free Read in appledisplay_bl_get_brightness

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=495dab1f175edc9c2f13
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=91feb01596e5efc0cc922cc73f5583114dccf4d2 (appledisplay: fix error handling in the scheduled work)
- Fix: https://github.com/google/kasan/commit/e0bd8d794fc987442b933755c96d386d7e8e81d0 (https://github.com/google/kasan.git e0bd8d79)
- Fix: https://github.com/google/kasan/commit/b1aa9d834830856eb437fbe000b9e22f7701c492 (https://github.com/google/kasan.git b1aa9d834830856eb437fbe000b9e22f7701c492)