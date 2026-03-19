# SYZBOT-c59e6bb54e762049 - Syzbot Bug Report

## Title
possible deadlock in ipv6_sock_mc_close (4)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c59e6bb54e7620495725
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b98f06f9a5d3b32cf1b3998b4115fb3b5478752d (sctp: Fetch inet6_sk() after setting ->pinet6 in sctp_clone_sock().)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=b7ddb55f31279f4e59acde3395fc03c3d94b6e5f (sctp: Use sctp_clone_sock() in sctp_do_peeloff().)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (net-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (net-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n1700 (include/net/sock.h:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/mcast.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n348 (net/ipv6/mcast.c:348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n1700 (include/net/sock.h:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n8131 (net/sctp/socket.c:8131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n1700 (include/net/sock.h:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n8131 (net/sctp/socket.c:8131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n3041 (kernel/locking/lockdep.c:3041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n3093 (kernel/locking/lockdep.c:3093)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n3895 (kernel/locking/lockdep.c:3895)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n5237 (kernel/locking/lockdep.c:5237)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n5868 (kernel/locking/lockdep.c:5868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n3780 (net/core/sock.c:3780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n1700 (include/net/sock.h:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/mcast.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n348 (net/ipv6/mcast.c:348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/af_inet6.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n482 (net/ipv6/af_inet6.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n653 (net/socket.c:653)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n681 (net/socket.c:681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n5732 (net/sctp/socket.c:5732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n5801 (net/sctp/socket.c:5801)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n8151 (net/sctp/socket.c:8151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n2399 (net/socket.c:2399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n2428 (net/socket.c:2428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n2435 (net/socket.c:2435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n2432 (net/socket.c:2432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n2432 (net/socket.c:2432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/syscall_64.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/syscall_64.c?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (8f7aa3d3c732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (8f7aa3d3c732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (8f7aa3d3c732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (8f7aa3d3c732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (8f7aa3d3c732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6987d58a9cbc5bd57c983baa514474a86c945d56 (6987d58a9cbc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8f7aa3d3c7323f4ca2768a9e74ebbe359c4f8f88 (8f7aa3d3c732)