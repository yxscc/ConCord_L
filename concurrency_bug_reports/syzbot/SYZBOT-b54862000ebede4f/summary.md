# SYZBOT-b54862000ebede4f - Syzbot Bug Report

## Title
WARNING: bad unlock balance in sockopt_release_sock

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b54862000ebede4f7ab455ed31ea995c5d986fb5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8be6f88b9d3fe1f6724daec4a70d6023742c9df7 (inet: fix IP_TRANSPARENT error handling)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=4bd0623f04eef65c0a324000fad73c4d3a677f8e (inet: move inet->transparent to inet->inet_flags)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n1073 (net/core/sock.c:1073)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/spinlock.h?id=59da9885767a75df697c84c06aaf2296e10d85a4#n356 (include/linux/spinlock.h:356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n3517 (net/core/sock.c:3517)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n5438 (kernel/locking/lockdep.c:5438)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n5781 (kernel/locking/lockdep.c:5781)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=59da9885767a75df697c84c06aaf2296e10d85a4#n1824 (include/net/sock.h:1824)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n3527 (net/core/sock.c:3527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n1073 (net/core/sock.c:1073)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ip_sockglue.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n1364 (net/ipv4/ip_sockglue.c:1364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ip_sockglue.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n1419 (net/ipv4/ip_sockglue.c:1419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/raw.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n833 (net/ipv4/raw.c:833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n2305 (net/socket.c:2305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n2316 (net/socket.c:2316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n2313 (net/socket.c:2313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n2313 (net/socket.c:2313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=59da9885767a75df697c84c06aaf2296e10d85a4#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=59da9885767a75df697c84c06aaf2296e10d85a4 (59da9885767a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=59da9885767a75df697c84c06aaf2296e10d85a4 (59da9885767a)