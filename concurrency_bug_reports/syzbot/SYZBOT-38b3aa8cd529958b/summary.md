# SYZBOT-38b3aa8cd529958b - Syzbot Bug Report

## Title
possible deadlock in unix_notinflight

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=38b3aa8cd529958bd27a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b46f4eaa4f0ec38909fb0072eea3aeddb32f954e (af_unix: Clear stale u->oob_skb.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=443574b033876c85a35de4c65c14f7fe092222b2 (https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git 443574b03387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/spinlock.h?id=443574b033876c85a35de4c65c14f7fe092222b2#n351 (include/linux/spinlock.h:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/garbage.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n140 (net/unix/garbage.c:140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/spinlock.h?id=443574b033876c85a35de4c65c14f7fe092222b2#n351 (include/linux/spinlock.h:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/garbage.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n261 (net/unix/garbage.c:261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3229 (kernel/workqueue.c:3229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3335 (kernel/workqueue.c:3335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3230 (kernel/workqueue.c:3230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3335 (kernel/workqueue.c:3335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/spinlock.h?id=443574b033876c85a35de4c65c14f7fe092222b2#n351 (include/linux/spinlock.h:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/garbage.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n261 (net/unix/garbage.c:261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/lib/dump_stack.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/lib/dump_stack.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/locking/lockdep.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3062 (kernel/locking/lockdep.c:3062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/locking/lockdep.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3856 (kernel/locking/lockdep.c:3856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/locking/lockdep.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n5137 (kernel/locking/lockdep.c:5137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/locking/lockdep.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n5754 (kernel/locking/lockdep.c:5754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/spinlock_api_smp.h?id=443574b033876c85a35de4c65c14f7fe092222b2#n133 (include/linux/spinlock_api_smp.h:133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/locking/spinlock.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n154 (kernel/locking/spinlock.c:154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/spinlock.h?id=443574b033876c85a35de4c65c14f7fe092222b2#n351 (include/linux/spinlock.h:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/garbage.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n140 (net/unix/garbage.c:140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/af_unix.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n1819 (net/unix/af_unix.c:1819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/af_unix.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n1876 (net/unix/af_unix.c:1876)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/core/skbuff.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n1188 (net/core/skbuff.c:1188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/core/skbuff.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n1200 (net/core/skbuff.c:1200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/core/skbuff.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n1216 (net/core/skbuff.c:1216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/core/skbuff.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n1252 (net/core/skbuff.c:1252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/skbuff.h?id=443574b033876c85a35de4c65c14f7fe092222b2#n1267 (include/linux/skbuff.h:1267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/net/unix/garbage.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n330 (net/unix/garbage.c:330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3254 (kernel/workqueue.c:3254)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3335 (kernel/workqueue.c:3335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n3416 (kernel/workqueue.c:3416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/kthread.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/arch/x86/kernel/process.c?id=443574b033876c85a35de4c65c14f7fe092222b2#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/arch/x86/entry/entry_64.S?id=443574b033876c85a35de4c65c14f7fe092222b2#n243 (arch/x86/entry/entry_64.S:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=443574b033876c85a35de4c65c14f7fe092222b2 (443574b03387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=f99c5f563c174a49ea1cbf4754539b05cfde40c4 (f99c5f563c17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=14bb1e8c8d4ad5d9d2febb7d19c70a3cf536e1e5 (14bb1e8c8d4a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=707081b61156a186b32dc5346cdcf91b08ae73a9 (707081b61156)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e33c4963bf536900f917fb65a687724d5539bc21 (e33c4963bf53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e88c4cfcb7b888ac374916806f86c17d8ecaeb67 (e88c4cfcb7b8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=14bb1e8c8d4ad5d9d2febb7d19c70a3cf536e1e5 (14bb1e8c8d4a)