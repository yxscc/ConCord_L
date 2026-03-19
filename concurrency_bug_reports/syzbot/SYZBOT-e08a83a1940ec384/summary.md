# SYZBOT-e08a83a1940ec384 - Syzbot Bug Report

## Title
KCSAN: data-race in call_rcu / rcu_gp_kthread

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e08a83a1940ec3846cd5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2431774f04d1050292054c763070021bade7b151 (rcu: Mark accesses to rcu_state.n_force_qs)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1949 (kernel/rcu/tree.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2010 (kernel/rcu/tree.c:2010)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2169 (kernel/rcu/tree.c:2169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n319 (kernel/kthread.c:319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n295 (arch/x86/entry/entry_64.S:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2946 (kernel/rcu/tree.c:2946)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3062 (kernel/rcu/tree.c:3062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3109 (kernel/rcu/tree.c:3109)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n58 (fs/file_table.c:58)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n298 (fs/file_table.c:298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n313 (fs/file_table.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n164 (kernel/task_work.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2581 (kernel/signal.c:2581)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n865 (arch/x86/kernel/signal.c:865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n148 (kernel/entry/common.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n172 (kernel/entry/common.c:172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n209 (kernel/entry/common.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n291 (kernel/entry/common.c:291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n302 (kernel/entry/common.c:302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n86 (arch/x86/entry/common.c:86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3 (e73f0f0ee754)