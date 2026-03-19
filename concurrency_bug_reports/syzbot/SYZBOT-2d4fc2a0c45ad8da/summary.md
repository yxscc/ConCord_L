# SYZBOT-2d4fc2a0c45ad8da - Syzbot Bug Report

## Title
KASAN: use-after-free Read in si470x_int_in_callback

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2d4fc2a0c45ad8da7e99
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0d616f2a3fdbf1304db44d451d9f07008556923b (media: radio/si470x: kill urb on error)
- Fix: https://github.com/google/kasan/commit/d0847550e22d1edb42968581dfc2633edbeeb054 (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/6a3599ceaa3950b080f1f1d4e29fbe1e8b3f88a7 (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/7829a896a5877f791d4ad4a6a81c45f3ce797ead (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/4b972a01a7da614b4796475f933094751a295a2f (https://github.com/google/kasan.git 4b972a01a7da)