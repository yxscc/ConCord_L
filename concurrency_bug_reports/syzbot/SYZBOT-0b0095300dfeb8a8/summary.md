# SYZBOT-0b0095300dfeb8a8 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in __media_entity_remove_links

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0b0095300dfeb8a83dc8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=68035c80e129c4cfec659aac4180354530b26527 (media: uvcvideo: Avoid cyclic entity chains due to malformed USB descriptors)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=81c25247a2a03a0f97e4805d7aff7541ccff6baa (https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git usb-testing)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=81c25247a2a03a0f97e4805d7aff7541ccff6baa (https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git usb-testing)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=81c25247a2a03a0f97e4805d7aff7541ccff6baa (https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git usb-testing)
- Fix: https://github.com/google/kasan/commit/[unknown] (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/[unknown] (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/[unknown] (https://github.com/google/kasan.git usb-fuzzer)