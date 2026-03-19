# SYZBOT-200d4bb11b23d929 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in p54u_load_firmware_cb

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=200d4bb11b23d929335f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6e41e2257f1094acc37618bf6c856115374c6922 (p54usb: Fix race between disconnect and firmware loading)
- Fix: https://github.com/google/kasan/commit/43151d6c3fce20cd862b37e3e67b6075ab8befcb (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/43151d6c3fce20cd862b37e3e67b6075ab8befcb (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/43151d6c3fce20cd862b37e3e67b6075ab8befcb (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/43151d6c3fce20cd862b37e3e67b6075ab8befcb (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/43151d6c3fce20cd862b37e3e67b6075ab8befcb (https://github.com/google/kasan.git usb-fuzzer)