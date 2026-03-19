# SYZBOT-7d6d31d3bc702f56 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in build_segment_manager

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7d6d31d3bc702f566ce3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8a29c1260e24e7c9c6ab138aa0017558d8b28208 (f2fs: sanity check for total valid node blocks)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/f2fs/segment.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3653 (fs/f2fs/segment.c:3653)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/f2fs/segment.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3852 (fs/f2fs/segment.c:3852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/f2fs/segment.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3653 (fs/f2fs/segment.c:3653)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/f2fs/segment.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3852 (fs/f2fs/segment.c:3852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/f2fs/super.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n2803 (fs/f2fs/super.c:2803)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1164 (fs/super.c:1164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/f2fs/super.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3020 (fs/f2fs/super.c:3020)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1267 (fs/super.c:1267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1037 (fs/namespace.c:1037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1027 (fs/namespace.c:1027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n2518 (fs/namespace.c:2518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n2848 (fs/namespace.c:2848)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3064 (fs/namespace.c:3064)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3078 (fs/namespace.c:3078)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3075 (fs/namespace.c:3075)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3075 (fs/namespace.c:3075)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n490 (mm/kasan/kasan.c:490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3554 (mm/slab.c:3554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n140 (fs/namei.c:140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n211 (fs/namei.c:211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1087 (fs/open.c:1087)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1111 (fs/open.c:1111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1106 (fs/open.c:1106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1106 (fs/open.c:1106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n261 (fs/namei.c:261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1102 (fs/open.c:1102)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1111 (fs/open.c:1111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1106 (fs/open.c:1106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n1106 (fs/open.c:1106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=83beed7b2b26f232d782127792dd0cd4362fdc41#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=83beed7b2b26f232d782127792dd0cd4362fdc41 (83beed7b2b26)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=83beed7b2b26f232d782127792dd0cd4362fdc41 (83beed7b2b26)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=43f70c960180c11d64ee3e9e53075fe1acd43ff1 (43f70c960180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=43f70c960180c11d64ee3e9e53075fe1acd43ff1 (43f70c960180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=87ef12027b9b1dd0e0b12cf311fbcb19f9d92539 (87ef12027b9b)