# SYZBOT-4a39558c9173c9cc - Syzbot Bug Report

## Title
possible deadlock in __unix_dgram_recvmsg (2)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=4a39558c9173c9cce29ed10d63c5ec1f4d813b25
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=56667da7399eb19af857e30f41bea89aa6fa812c (net: implement lockless setsockopt(SO_PEEK_OFF))
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1691 (include/net/sock.h:1691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2415 (net/unix/af_unix.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2378 (net/unix/af_unix.c:2378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n5754 (kernel/locking/lockdep.c:5754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n608 (kernel/locking/mutex.c:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n752 (kernel/locking/mutex.c:752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n789 (net/unix/af_unix.c:789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2307 (net/socket.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2334 (net/socket.c:2334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2343 (net/socket.c:2343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2340 (net/socket.c:2340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2340 (net/socket.c:2340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3134 (kernel/locking/lockdep.c:3134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3253 (kernel/locking/lockdep.c:3253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3869 (kernel/locking/lockdep.c:3869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n5137 (kernel/locking/lockdep.c:5137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n5754 (kernel/locking/lockdep.c:5754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3524 (net/core/sock.c:3524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1691 (include/net/sock.h:1691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2415 (net/unix/af_unix.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1046 (net/socket.c:1046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1068 (net/socket.c:1068)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2803 (net/socket.c:2803)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2845 (net/socket.c:2845)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2875 (net/socket.c:2875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2378 (net/unix/af_unix.c:2378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2187 (kernel/locking/lockdep.c:2187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3134 (kernel/locking/lockdep.c:3134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3253 (kernel/locking/lockdep.c:3253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3869 (kernel/locking/lockdep.c:3869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n5137 (kernel/locking/lockdep.c:5137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n5754 (kernel/locking/lockdep.c:5754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n3524 (net/core/sock.c:3524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1691 (include/net/sock.h:1691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2415 (net/unix/af_unix.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1046 (net/socket.c:1046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n1068 (net/socket.c:1068)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2803 (net/socket.c:2803)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2845 (net/socket.c:2845)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b401b621758e46812da61fa58a67c3fd8d91de0d#n2875 (net/socket.c:2875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b401b621758e46812da61fa58a67c3fd8d91de0d (b401b621758e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b401b621758e46812da61fa58a67c3fd8d91de0d (b401b621758e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4f5e5092fdbf5cec6bedc19fbe69cce4f5f08372 (4f5e5092fdbf)