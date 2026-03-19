# SYZBOT-e56606435b7bfeea - Syzbot Bug Report

## Title
WARNING: bad unlock balance in mptcp_poll

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e56606435b7bfeea8cf5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e154659ba39a1c2be576aaa0a5bda8088d707950 (mptcp: fix double-unlock in mptcp_poll)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=59832e246515ab6a4f5aa878073e6f415aa35166 (mptcp: subflow: check parent mptcp socket on subflow state change)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mptcp/protocol.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1856 (net/mptcp/protocol.c:1856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n358 (include/linux/spinlock.h:358)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n2974 (net/core/sock.c:2974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n4633 (kernel/locking/lockdep.c:4633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n4941 (kernel/locking/lockdep.c:4941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1539 (include/net/sock.h:1539)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n2984 (net/core/sock.c:2984)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mptcp/protocol.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1856 (net/mptcp/protocol.c:1856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1271 (net/socket.c:1271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/poll.h?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n90 (include/linux/poll.h:90)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n859 (fs/select.c:859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n907 (fs/select.c:907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1001 (fs/select.c:1001)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1101 (fs/select.c:1101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1081 (fs/select.c:1081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n1081 (fs/select.c:1081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25 (ae46d2aa6a7f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=f691a25ce5e5e405156ad4091c8e660b2622b7ad (f691a25ce5e5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=63bef48fd6c9d3f1ba4f0e23b4da1e007db6a3c0 (63bef48fd6c9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5b8b9d0c6d0e0f1993c6c56deaf9646942c49d94 (5b8b9d0c6d0e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ab6f762f0f53162d41497708b33c9a3236d3609e (ab6f762f0f53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c0cc271173b2e1c2d8d0ceaef14e4dfa79eefc0d (c0cc271173b2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae46d2aa6a7fbe8ca0946f24b061b6ccdc6c3f25 (ae46d2aa6a7f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=3b72f84f8fb65e83e85e9be58eabcf95a40b8f46 (3b72f84f8fb6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=9d8592896fd946b27c385d42f5c80b0b5254fce9 (9d8592896fd9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=63bef48fd6c9d3f1ba4f0e23b4da1e007db6a3c0 (63bef48fd6c9)