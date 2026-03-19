# SYZBOT-0cd33d8e114be941 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in rxrpc_recvmsg

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0cd33d8e114be941da0773f8980488e1ca71ed58
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6dce3c20ac429e7a651d728e375853370c796e8d (rxrpc: bad unlock balance in rxrpc_recvmsg)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/recvmsg.c?id=24b888d8d59847871387aa3b241b524661070a6e#n598 (net/rxrpc/recvmsg.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=24b888d8d59847871387aa3b241b524661070a6e#n334 (include/linux/spinlock.h:334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=24b888d8d59847871387aa3b241b524661070a6e#n2798 (net/core/sock.c:2798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=24b888d8d59847871387aa3b241b524661070a6e#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=24b888d8d59847871387aa3b241b524661070a6e#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=24b888d8d59847871387aa3b241b524661070a6e#n3391 (kernel/locking/lockdep.c:3391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=24b888d8d59847871387aa3b241b524661070a6e#n3368 (kernel/locking/lockdep.c:3368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=24b888d8d59847871387aa3b241b524661070a6e#n3601 (kernel/locking/lockdep.c:3601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=24b888d8d59847871387aa3b241b524661070a6e#n3860 (kernel/locking/lockdep.c:3860)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=24b888d8d59847871387aa3b241b524661070a6e#n1471 (include/net/sock.h:1471)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=24b888d8d59847871387aa3b241b524661070a6e#n2808 (net/core/sock.c:2808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/recvmsg.c?id=24b888d8d59847871387aa3b241b524661070a6e#n598 (net/rxrpc/recvmsg.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n794 (net/socket.c:794)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n801 (net/socket.c:801)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n797 (net/socket.c:797)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n1845 (net/socket.c:1845)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n1863 (net/socket.c:1863)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n1859 (net/socket.c:1859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=24b888d8d59847871387aa3b241b524661070a6e#n1859 (net/socket.c:1859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=24b888d8d59847871387aa3b241b524661070a6e#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=24b888d8d59847871387aa3b241b524661070a6e (24b888d8d598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=24b888d8d59847871387aa3b241b524661070a6e (24b888d8d598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=24b888d8d59847871387aa3b241b524661070a6e (24b888d8d598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=24b888d8d59847871387aa3b241b524661070a6e (24b888d8d598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8834f5600cf3c8db365e18a3d5cac2c2780c81e5 (8834f5600cf3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=dc4c899977350728714d44b6e0d39673f6a97281 (dc4c89997735)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=fc4aa1ca1628d31d1e2770b96a3bd8e25eef118d (fc4aa1ca1628)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5468e82f7034f0ae175a3ce075441356099bdaa3 (5468e82f7034)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=dc4c899977350728714d44b6e0d39673f6a97281 (dc4c89997735)