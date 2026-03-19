# SYZBOT-45ad78dd48246ac2 - Syzbot Bug Report

## Title
BUG: MAX_STACK_TRACE_ENTRIES too low! (3)

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=45ad78dd48246ac235d9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5dc33592e95534dc8455ce3e9baaaf3dae0fff82 (lockdep: Allow tuning tracing capacity constants.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n549 (kernel/locking/lockdep.c:549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n2999 (kernel/locking/lockdep.c:2999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n3061 (kernel/locking/lockdep.c:3061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n3676 (kernel/locking/lockdep.c:3676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n4902 (kernel/locking/lockdep.c:4902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n5512 (kernel/locking/lockdep.c:5512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n5477 (kernel/locking/lockdep.c:5477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n949 (kernel/locking/mutex.c:949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n1096 (kernel/locking/mutex.c:1096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree_exp.h?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n322 (kernel/rcu/tree_exp.h:322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree_exp.h?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n837 (kernel/rcu/tree_exp.h:837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n3765 (kernel/rcu/tree.c:3765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/l2tp/l2tp_core.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n1182 (net/l2tp/l2tp_core.c:1182)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/l2tp/l2tp_core.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n1551 (net/l2tp/l2tp_core.c:1551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/l2tp/l2tp_core.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n1545 (net/l2tp/l2tp_core.c:1545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/l2tp/l2tp_ppp.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n450 (net/l2tp/l2tp_ppp.c:450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n599 (net/socket.c:599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n1258 (net/socket.c:1258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/file_table.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/task_work.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n164 (kernel/task_work.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/tracehook.h?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n189 (include/linux/tracehook.h:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n174 (kernel/entry/common.c:174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n290 (kernel/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n301 (kernel/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac (1216f02e46a4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1216f02e46a46aad2a9c1c3bb29032f0b42eedac (1216f02e46a4)