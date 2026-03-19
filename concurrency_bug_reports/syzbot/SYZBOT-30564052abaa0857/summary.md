# SYZBOT-30564052abaa0857 - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_try_recv_datagram / sock_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=30564052abaa085752d69922b4780a8056d671c9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0dbffbb5335a1e3aa6855e4ee317e25e669dd302 (net: annotate data race around sk_ll_usec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=62fb9874f5da54fdb243003b386128037319b219#n1175 (net/core/sock.c:1175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2100 (net/socket.c:2100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2115 (net/socket.c:2115)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2112 (net/socket.c:2112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2112 (net/socket.c:2112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=62fb9874f5da54fdb243003b386128037319b219#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/busy_poll.h?id=62fb9874f5da54fdb243003b386128037319b219#n41 (include/net/busy_poll.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/datagram.c?id=62fb9874f5da54fdb243003b386128037319b219#n273 (net/core/datagram.c:273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=62fb9874f5da54fdb243003b386128037319b219#n2101 (net/unix/af_unix.c:2101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=62fb9874f5da54fdb243003b386128037319b219#n2067 (net/unix/af_unix.c:2067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/uio.h?id=62fb9874f5da54fdb243003b386128037319b219#n244 (include/linux/uio.h:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2598 (net/socket.c:2598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2692 (net/socket.c:2692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2771 (net/socket.c:2771)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2794 (net/socket.c:2794)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2787 (net/socket.c:2787)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2787 (net/socket.c:2787)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=62fb9874f5da54fdb243003b386128037319b219#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=62fb9874f5da54fdb243003b386128037319b219 (62fb9874f5da)