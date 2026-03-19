# SYZBOT-996ca41bcf340798 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_disconnect / tcp_poll (7)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=996ca41bcf3407980daa9c27fe3d1185fa34e6a1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e14cadfd80d76f01bfaa1a8d745b1db19b57d6be (tcp: add annotations around sk->sk_shutdown accesses)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=3e7bb4f2461710b70887704af7f175383251088e#n3121 (net/ipv4/tcp.c:3121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=3e7bb4f2461710b70887704af7f175383251088e#n715 (net/ipv4/af_inet.c:715)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=3e7bb4f2461710b70887704af7f175383251088e#n727 (net/ipv4/af_inet.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3e7bb4f2461710b70887704af7f175383251088e#n2001 (net/socket.c:2001)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3e7bb4f2461710b70887704af7f175383251088e#n2018 (net/socket.c:2018)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3e7bb4f2461710b70887704af7f175383251088e#n2028 (net/socket.c:2028)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3e7bb4f2461710b70887704af7f175383251088e#n2025 (net/socket.c:2025)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3e7bb4f2461710b70887704af7f175383251088e#n2025 (net/socket.c:2025)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=3e7bb4f2461710b70887704af7f175383251088e#n562 (net/ipv4/tcp.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3e7bb4f2461710b70887704af7f175383251088e#n1383 (net/socket.c:1383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/poll.h?id=3e7bb4f2461710b70887704af7f175383251088e#n88 (include/linux/poll.h:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/poll.c?id=3e7bb4f2461710b70887704af7f175383251088e#n281 (io_uring/poll.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/poll.c?id=3e7bb4f2461710b70887704af7f175383251088e#n333 (io_uring/poll.c:333)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=3e7bb4f2461710b70887704af7f175383251088e#n1184 (io_uring/io_uring.c:1184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=3e7bb4f2461710b70887704af7f175383251088e#n1246 (io_uring/io_uring.c:1246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=3e7bb4f2461710b70887704af7f175383251088e#n179 (kernel/task_work.c:179)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=3e7bb4f2461710b70887704af7f175383251088e#n2635 (kernel/signal.c:2635)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=3e7bb4f2461710b70887704af7f175383251088e#n306 (arch/x86/kernel/signal.c:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n168 (kernel/entry/common.c:168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n204 (kernel/entry/common.c:204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n286 (kernel/entry/common.c:286)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n297 (kernel/entry/common.c:297)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3e7bb4f2461710b70887704af7f175383251088e#n86 (arch/x86/entry/common.c:86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3e7bb4f2461710b70887704af7f175383251088e (3e7bb4f24617)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=65aca32efdcb0965502d3db2f1fa33838c070952 (65aca32efdcb)