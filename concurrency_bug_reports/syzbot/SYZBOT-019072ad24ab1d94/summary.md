# SYZBOT-019072ad24ab1d94 - Syzbot Bug Report

## Title
possible deadlock in efivarfs_actor

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=019072ad24ab1d948228
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dec1277875a5974413068bfb67df7e87e51a189b (efivarfs: use I_MUTEX_CHILD nested lock to traverse variables on resume)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1110ce6a1e34fe1fdc1bfe4ad52405f327d5083b (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/linux/fs.h?id=a2392f333575f1a52171b690c65611dc073d8aee#n877 (include/linux/fs.h:877)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/efivarfs/super.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n424 (fs/efivarfs/super.c:424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/readdir.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n101 (fs/readdir.c:101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/power/main.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n56 (kernel/power/main.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/notifier.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n379 (kernel/notifier.c:379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/readdir.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n101 (fs/readdir.c:101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/stacktrace.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n466 (arch/arm64/kernel/stacktrace.c:466)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n129 (lib/dump_stack.c:129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/locking/lockdep.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n3039 (kernel/locking/lockdep.c:3039)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/locking/lockdep.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n3091 (kernel/locking/lockdep.c:3091)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/locking/lockdep.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n3893 (kernel/locking/lockdep.c:3893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/locking/lockdep.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n5228 (kernel/locking/lockdep.c:5228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/locking/lockdep.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n5851 (kernel/locking/lockdep.c:5851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/locking/rwsem.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n1577 (kernel/locking/rwsem.c:1577)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/linux/fs.h?id=a2392f333575f1a52171b690c65611dc073d8aee#n877 (include/linux/fs.h:877)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/efivarfs/super.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n424 (fs/efivarfs/super.c:424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/linux/fs.h?id=a2392f333575f1a52171b690c65611dc073d8aee#n3851 (include/linux/fs.h:3851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/libfs.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n209 (fs/libfs.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/readdir.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n108 (fs/readdir.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/efivarfs/super.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n519 (fs/efivarfs/super.c:519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/notifier.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n85 (kernel/notifier.c:85)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/notifier.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n380 (kernel/notifier.c:380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/power/main.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n109 (kernel/power/main.c:109)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/power/user.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n125 (kernel/power/user.c:125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/file_table.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n464 (fs/file_table.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/file_table.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n492 (fs/file_table.c:492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/task_work.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n227 (kernel/task_work.c:227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/linux/resume_user_mode.h?id=a2392f333575f1a52171b690c65611dc073d8aee#n50 (include/linux/resume_user_mode.h:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n151 (arch/arm64/kernel/entry-common.c:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n169 (arch/arm64/kernel/entry-common.c:169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n178 (arch/arm64/kernel/entry-common.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n745 (arch/arm64/kernel/entry-common.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=a2392f333575f1a52171b690c65611dc073d8aee#n762 (arch/arm64/kernel/entry-common.c:762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry.S?id=a2392f333575f1a52171b690c65611dc073d8aee#n600 (arch/arm64/kernel/entry.S:600)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=a2392f333575f1a52171b690c65611dc073d8aee (a2392f333575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=a2392f333575f1a52171b690c65611dc073d8aee (a2392f333575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=a2392f333575f1a52171b690c65611dc073d8aee (a2392f333575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=a2392f333575f1a52171b690c65611dc073d8aee (a2392f333575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e056da87c7802e077086bf74ac8957c68cdab23b (e056da87c780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=78e3fd2b7e4bc9995701f2f6042bbbd8c2090aaa (78e3fd2b7e4b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e056da87c7802e077086bf74ac8957c68cdab23b (e056da87c780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e056da87c7802e077086bf74ac8957c68cdab23b (e056da87c780)