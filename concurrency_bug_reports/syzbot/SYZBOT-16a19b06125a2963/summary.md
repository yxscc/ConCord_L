# SYZBOT-16a19b06125a2963 - Syzbot Bug Report

## Title
KCSAN: assert: race in srcu_gp_start_if_needed

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 14
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=16a19b06125a2963eaee
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d31e31365b5b6c0cdfc74d71be87234ced564395 (srcu: Force synchronization for srcu_get_delay())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n658 (kernel/rcu/srcutree.c:658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1089 (kernel/rcu/srcutree.c:1089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1339 (kernel/rcu/srcutree.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n658 (kernel/rcu/srcutree.c:658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1089 (kernel/rcu/srcutree.c:1089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1339 (kernel/rcu/srcutree.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1384 (kernel/rcu/srcutree.c:1384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/srcutree.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1432 (kernel/rcu/srcutree.c:1432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/uprobes.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1328 (kernel/events/uprobes.c:1328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_uprobe.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1138 (kernel/trace/trace_uprobe.c:1138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_uprobe.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1222 (kernel/trace/trace_uprobe.c:1222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_uprobe.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n1512 (kernel/trace/trace_uprobe.c:1512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_event_perf.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n162 (kernel/trace/trace_event_perf.c:162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_event_perf.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n345 (kernel/trace/trace_event_perf.c:345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n5357 (kernel/events/core.c:5357)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n5454 (kernel/events/core.c:5454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n5579 (kernel/events/core.c:5579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n5589 (kernel/events/core.c:5589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n450 (fs/file_table.c:450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n478 (fs/file_table.c:478)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n239 (kernel/task_work.c:239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/resume_user_mode.h?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n50 (include/linux/resume_user_mode.h:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n114 (kernel/entry/common.c:114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n329 (include/linux/entry-common.h:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=42d9e8b7ccddee75989283cf7477305cfe3776ff#n89 (arch/x86/entry/common.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=42d9e8b7ccddee75989283cf7477305cfe3776ff (42d9e8b7ccdd)