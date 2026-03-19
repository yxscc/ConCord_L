# SYZBOT-239d99847eb49ecb - Syzbot Bug Report

## Title
KASAN: use-after-free Read in posix_lock_inode

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=239d99847eb49ecb3899
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bf77ae4c98d721a9aae3840970d46669a78e034a (locks: fix error in locks_move_blocks())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1000 (fs/locks.c:1000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1023 (fs/locks.c:1023)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1163 (fs/locks.c:1163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n187 (mm/kasan/report.c:187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n317 (mm/kasan/report.c:317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n135 (mm/kasan/generic_report.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1000 (fs/locks.c:1000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1023 (fs/locks.c:1023)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1163 (fs/locks.c:1163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n1346 (fs/locks.c:1346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2314 (fs/locks.c:2314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2309 (fs/locks.c:2309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2328 (fs/locks.c:2328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2324 (fs/locks.c:2324)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2413 (fs/locks.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n370 (fs/fcntl.c:370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n463 (fs/fcntl.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n448 (fs/fcntl.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n448 (fs/fcntl.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n73 (mm/kasan/common.c:73)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n85 (mm/kasan/common.c:85)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n482 (mm/kasan/common.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n455 (mm/kasan/common.c:455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n397 (mm/kasan/common.c:397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n3541 (mm/slab.c:3541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n730 (include/linux/slab.h:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n344 (fs/locks.c:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2362 (fs/locks.c:2362)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n370 (fs/fcntl.c:370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n463 (fs/fcntl.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n448 (fs/fcntl.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n448 (fs/fcntl.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n73 (mm/kasan/common.c:73)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n85 (mm/kasan/common.c:85)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n444 (mm/kasan/common.c:444)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n452 (mm/kasan/common.c:452)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n3485 (mm/slab.c:3485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n3747 (mm/slab.c:3747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n381 (fs/locks.c:381)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/locks.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n2439 (fs/locks.c:2439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n370 (fs/fcntl.c:370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n463 (fs/fcntl.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n448 (fs/fcntl.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fcntl.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n448 (fs/fcntl.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=28e8c4bc8eb483c22d977e147a0b98fc63efadf7 (28e8c4bc8eb4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e1ef035d272ef4dbfdda98e58699698305138856 (e1ef035d272e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e1ef035d272ef4dbfdda98e58699698305138856 (e1ef035d272e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=4cd1b60def51ffc02554028b5423b39a933ec874 (4cd1b60def51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e1ef035d272ef4dbfdda98e58699698305138856 (e1ef035d272e)