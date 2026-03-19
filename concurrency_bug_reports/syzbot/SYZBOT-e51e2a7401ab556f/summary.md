# SYZBOT-e51e2a7401ab556f - Syzbot Bug Report

## Title
possible deadlock in smc_close_non_accepted

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e51e2a7401ab556ffde1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3d502067599f0db12e74e6646aee8728efe3e5be (net/smc: simplify wait when closing listen socket)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1463 (include/net/sock.h:1463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/af_smc.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n693 (net/smc/af_smc.c:693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1463 (include/net/sock.h:1463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/smc_close.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n47 (net/smc/smc_close.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/smc_close.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n207 (net/smc/smc_close.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1463 (include/net/sock.h:1463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/smc_close.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n47 (net/smc/smc_close.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/smc_close.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n207 (net/smc/smc_close.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1761 (kernel/locking/lockdep.c:1761)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1805 (kernel/locking/lockdep.c:1805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n2401 (kernel/locking/lockdep.c:2401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n3431 (kernel/locking/lockdep.c:3431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n3920 (kernel/locking/lockdep.c:3920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n2777 (net/core/sock.c:2777)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1463 (include/net/sock.h:1463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/af_smc.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n693 (net/smc/af_smc.c:693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/smc_close.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n30 (net/smc/smc_close.c:30)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/smc_close.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n209 (net/smc/smc_close.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/smc/af_smc.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n127 (net/smc/af_smc.c:127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n595 (net/socket.c:595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n1149 (net/socket.c:1149)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n209 (fs/file_table.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n243 (fs/file_table.c:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/task_work.h?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n22 (include/linux/task_work.h:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n865 (kernel/exit.c:865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n968 (kernel/exit.c:968)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n2469 (kernel/signal.c:2469)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n809 (arch/x86/kernel/signal.c:809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n162 (arch/x86/entry/common.c:162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n196 (arch/x86/entry/common.c:196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n265 (arch/x86/entry/common.c:265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8da5db7ddae1bed11e81ff419496cdea0ad77791#n292 (arch/x86/entry/common.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8da5db7ddae1bed11e81ff419496cdea0ad77791 (8da5db7ddae1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f1c02cfb7b30f5c9d9f4e383260abf89d89c3341 (f1c02cfb7b30)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8da5db7ddae1bed11e81ff419496cdea0ad77791 (8da5db7ddae1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f1c02cfb7b30f5c9d9f4e383260abf89d89c3341 (f1c02cfb7b30)