# SYZBOT-0243cb250a51eeef - Syzbot Bug Report

## Title
KASAN: use-after-free Read in adu_disconnect

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0243cb250a51eeefb8cc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=44efc269db7929f6275a1fa927ef082e533ecde0 (USB: adutux: fix use-after-free on disconnect)
- Fix: https://github.com/google/kasan/commit/e0bd8d794fc987442b933755c96d386d7e8e81d0 (https://github.com/google/kasan.git e0bd8d79)
- Fix: https://github.com/google/kasan/commit/e96407b497622d03f088bcf17d2c8c5a1ab066c8 (https://github.com/google/kasan.git e96407b4)
- Fix: https://github.com/google/kasan/commit/e96407b497622d03f088bcf17d2c8c5a1ab066c8 (https://github.com/google/kasan.git e96407b4)
- Fix: https://github.com/google/kasan/commit/e96407b497622d03f088bcf17d2c8c5a1ab066c8 (https://github.com/google/kasan.git e96407b4)
- Fix: https://github.com/google/kasan/commit/f0df5c1be1e9a7b799306416dbee5a9401e8cb9c (https://github.com/google/kasan.git f0df5c1b)
- Fix: https://github.com/google/kasan/commit/e96407b497622d03f088bcf17d2c8c5a1ab066c8 (https://github.com/google/kasan.git e96407b4)