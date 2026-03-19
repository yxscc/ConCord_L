# SYZBOT-bacbe62fee49e685 - Syzbot Bug Report

## Title
KCSAN: data-race in unix_inflight / wait_for_unix_gc (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=bacbe62fee49e685eff53b7147652f97aa953791
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9d6d7f1cb67cdee15f1a0e85aacfb924e0e02435 (af_unix: annote lockless accesses to unix_tot_inflight & gc_in_progress)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/scm.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n63 (net/unix/scm.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/scm.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n121 (net/unix/scm.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n1674 (net/unix/af_unix.c:1674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n1817 (net/unix/af_unix.c:1817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2258 (net/unix/af_unix.c:2258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n704 (net/socket.c:704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2409 (net/socket.c:2409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2463 (net/socket.c:2463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2549 (net/socket.c:2549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2578 (net/socket.c:2578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2575 (net/socket.c:2575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2575 (net/socket.c:2575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/garbage.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n196 (net/unix/garbage.c:196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n1772 (net/unix/af_unix.c:1772)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2258 (net/unix/af_unix.c:2258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n704 (net/socket.c:704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2409 (net/socket.c:2409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2463 (net/socket.c:2463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2549 (net/socket.c:2549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2578 (net/socket.c:2578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2575 (net/socket.c:2575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n2575 (net/socket.c:2575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4f3d93c6eaff6b84e43b63e0d7a119c5920e1020 (4f3d93c6eaff)