# SYZBOT-26ec41e9f788b3eb - Syzbot Bug Report

## Title
KASAN: use-after-free Read in dvb_usb_device_exit

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=26ec41e9f788b3eba396
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6cf97230cd5f36b7665099083272595c55d72be7 (media: dvb: usb: fix use after free in dvb_usb_device_exit)