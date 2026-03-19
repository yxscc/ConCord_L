# SYZBOT-3b6b32dc50537a49 - Syzbot Bug Report

## Title
KCSAN: data-race in __ep_remove / __fput (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3b6b32dc50537a49bb4a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6474353a5e3d0b2cf610153cea0c61f576a36d0a (epoll: annotate racy check)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n826 (fs/eventpoll.c:826)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n864 (fs/eventpoll.c:864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n900 (fs/eventpoll.c:900)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n937 (fs/eventpoll.c:937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n431 (fs/file_table.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n459 (fs/file_table.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n228 (kernel/task_work.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n2690 (kernel/signal.c:2690)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n337 (arch/x86/kernel/signal.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n111 (kernel/entry/common.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=baeb9a7d8b60b021d907127509c44507539c15e5#n328 (include/linux/entry-common.h:328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n89 (arch/x86/entry/common.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/eventpoll.h?id=baeb9a7d8b60b021d907127509c44507539c15e5#n45 (include/linux/eventpoll.h:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n422 (fs/file_table.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n459 (fs/file_table.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n228 (kernel/task_work.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n2690 (kernel/signal.c:2690)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n337 (arch/x86/kernel/signal.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n111 (kernel/entry/common.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=baeb9a7d8b60b021d907127509c44507539c15e5#n328 (include/linux/entry-common.h:328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=baeb9a7d8b60b021d907127509c44507539c15e5#n89 (arch/x86/entry/common.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=baeb9a7d8b60b021d907127509c44507539c15e5 (baeb9a7d8b60)