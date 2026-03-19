# SYZBOT-6f1624f937d9d691 - Syzbot Bug Report

## Title
KCSAN: data-race in __fat_write_inode / fat12_ent_get

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6f1624f937d9d6911e2d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b1b65750b8db67834482f758fc385bfa7560d228 (fat: don't allow to mount if the FAT length == 0)