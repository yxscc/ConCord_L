# SYZBOT-62a1e04fd3ec2abf - Syzbot Bug Report

## Title
KASAN: use-after-free Read in hiddev_release

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=62a1e04fd3ec2abf099e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9c09b214f30e3c11f9b0b03f89442df03643794d (HID: hiddev: avoid opening a disconnected device)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6d4472d7bec39917b54e4e80245784ea5d60ce49 (HID: hiddev: do cleanup in failure of opening a device)