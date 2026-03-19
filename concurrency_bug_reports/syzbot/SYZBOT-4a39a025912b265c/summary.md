# SYZBOT-4a39a025912b265c - Syzbot Bug Report

## Title
KASAN: use-after-free Read in ext4_xattr_set_entry (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=4a39a025912b265cacef
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9803387c55f7d2ce69aa64340c5fdc6b3027dbc8 (ext4: validate the debug_want_extra_isize mount option at parse time)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8835cae5f2abd7f7a3143afe357f416aff5517a4 (power: supply: bq27xxx: adds specific support for bq27520-g4 revision.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git/commit/?id=dfdeeb41fb08fbe11d3cfefba9c0fcd00c95a36d (https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/xattr.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n1580 (fs/ext4/xattr.c:1580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n374 (mm/kasan/report.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n506 (mm/kasan/report.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n639 (mm/kasan/common.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n134 (mm/kasan/generic_report.c:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/xattr.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n1580 (fs/ext4/xattr.c:1580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/xattr.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n2216 (fs/ext4/xattr.c:2216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/xattr.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n2372 (fs/ext4/xattr.c:2372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/xattr_security.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n43 (fs/ext4/xattr_security.c:43)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n996 (security/security.c:996)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n969 (security/security.c:969)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/xattr_security.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n57 (fs/ext4/xattr_security.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/ialloc.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n1155 (fs/ext4/ialloc.c:1155)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/namei.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n2774 (fs/ext4/namei.c:2774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n3819 (fs/namei.c:3819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n3842 (fs/namei.c:3842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n3858 (fs/namei.c:3858)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n3856 (fs/namei.c:3856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n3856 (fs/namei.c:3856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=07c4b9e9f71aa4bc74009f710fc5a745e10981bf (07c4b9e9f71a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae4b064e2a616b545acf02b8f50cc513b32c7522 (ae4b064e2a61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=76bb8b05960c3d1668e6bee7624ed886cbd135ba (76bb8b05960c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fe30021c36fbfb71d6ff25a424342149e58bba52 (fe30021c36fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a99d8080aaf358d5d23581244e5da23b35e340b9 (a99d8080aaf3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=02dc96ef6c25f990452c114c59d75c368a1f4c8f (02dc96ef6c25)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6525771f58cbc6ab97b5cff9069865cde8283346 (6525771f58cb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b678c568c561cf7e4ed40f4bcc3e85d2b50310a2 (b678c568c561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf (6fbc7275c7a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=037904a22bf8b2c999a6e2a8ba971b549c1e9600 (037904a22bf8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=444fe991353987c1c9bc5ab1f903d01f1b4ad415 (444fe9913539)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=736706bee3298208343a76096370e4f6a5c55915 (736706bee329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3fed6ae4b027f9c93be18520f87bd06bdffd196b (3fed6ae4b027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3fed6ae4b027f9c93be18520f87bd06bdffd196b (3fed6ae4b027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=645ff1e8e704c4f33ab1fcd3c87f95cb9b6d7144 (645ff1e8e704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=da5322e65940e4e8426613a8ff3d99a08b350a52 (da5322e65940)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=59fc453b21f767f2fb0ff4dc0a947e9b9c9e6d14 (59fc453b21f7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fb1c592cf4c9eeb84ec6bce13c13c11c7d05b6c7 (fb1c592cf4c9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=3ddfa8af5dc94e9a86c539036f42ff5477419164 (3ddfa8af5dc9)