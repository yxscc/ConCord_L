# SYZBOT-a64a382964bf6c71 - Syzbot Bug Report

## Title
possible deadlock in usb_deregister_dev

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a64a382964bf6c71a9c0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c468a8aa790e0dfe0a7f8a39db282d39c2c00b46 (usb: iowarrior: fix deadlock on disconnect)
- Fix: https://github.com/google/kasan/commit/e96407b497622d03f088bcf17d2c8c5a1ab066c8 (https://github.com/google/kasan.git e96407b4)