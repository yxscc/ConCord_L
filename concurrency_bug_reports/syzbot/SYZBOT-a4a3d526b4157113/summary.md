# SYZBOT-a4a3d526b4157113 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in locks_delete_block

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a4a3d526b4157113ec6a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=16306a61d3b7c433c7a127ec6224867b88ece687 (fs/locks: always delete_block after waiting.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/list_debug.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n51 (lib/list_debug.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n433 (mm/kasan/report.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/list_debug.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n51 (lib/list_debug.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/list.h?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n117 (include/linux/list.h:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/list.h?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n159 (include/linux/list.h:159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/locks.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n683 (fs/locks.c:683)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/locks.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n716 (fs/locks.c:716)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/locks.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n1398 (fs/locks.c:1398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/fs.h?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2361 (include/linux/fs.h:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n190 (fs/open.c:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n204 (fs/open.c:204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n202 (fs/open.c:202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n202 (fs/open.c:202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=442b8cea2477fa95c22f28ca982addb5bc6b0845 (442b8cea2477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=442b8cea2477fa95c22f28ca982addb5bc6b0845 (442b8cea2477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=442b8cea2477fa95c22f28ca982addb5bc6b0845 (442b8cea2477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=442b8cea2477fa95c22f28ca982addb5bc6b0845 (442b8cea2477)