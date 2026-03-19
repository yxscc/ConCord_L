# SYZBOT-7bf5a7b0f0a1f944 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in usbhid_close (3)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7bf5a7b0f0a1f9446f4c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0ed08faded1da03eb3def61502b27f81aef2e615 (HID: usbhid: Fix race between usbhid_close() and usbhid_stop())
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git 0fa84af8)
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git 0fa84af8)
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git 0fa84af8)
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git 0fa84af8)
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git 0fa84af8)
- Fix: https://github.com/google/kasan/commit/0fa84af850a4f89f5d8d589d2efea69acbd771fd (https://github.com/google/kasan.git 0fa84af8)