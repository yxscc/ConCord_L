# SYZBOT-72af434e4b341731 - Syzbot Bug Report

## Title
possible deadlock in rxrpc_put_peer

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=72af434e4b3417318f84
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=60034d3d146b11922ab1db613bce062dddc0327a (rxrpc: Fix potential deadlock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/linux/spinlock.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n343 (/./include/linux/spinlock.h:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_object.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n415 (/net/rxrpc/peer_object.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_object.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n435 (/net/rxrpc/peer_object.c:435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/linux/spinlock.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n343 (/./include/linux/spinlock.h:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_event.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n378 (/net/rxrpc/peer_event.c:378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_event.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n430 (/net/rxrpc/peer_event.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/linux/compiler.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n226 (/./include/linux/compiler.h:226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./arch/x86/include/asm/atomic64_64.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n34 (/./arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/asm-generic/atomic-instrumented.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n855 (/./include/asm-generic/atomic-instrumented.h:855)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/asm-generic/atomic-long.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n40 (/./include/asm-generic/atomic-long.h:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/workqueue.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n620 (/kernel/workqueue.c:620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/workqueue.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n647 (/kernel/workqueue.c:647)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/workqueue.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2240 (/kernel/workqueue.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/workqueue.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2244 (/kernel/workqueue.c:2244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/linux/spinlock.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n343 (/./include/linux/spinlock.h:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_event.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n378 (/net/rxrpc/peer_event.c:378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_event.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n430 (/net/rxrpc/peer_event.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//lib/dump_stack.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n77 (/lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//lib/dump_stack.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n113 (/lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/locking/lockdep.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2301 (/kernel/locking/lockdep.c:2301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/locking/lockdep.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2342 (/kernel/locking/lockdep.c:2342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/locking/lockdep.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2881 (/kernel/locking/lockdep.c:2881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/locking/lockdep.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n3880 (/kernel/locking/lockdep.c:3880)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/locking/lockdep.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n4413 (/kernel/locking/lockdep.c:4413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/linux/spinlock_api_smp.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n135 (/./include/linux/spinlock_api_smp.h:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/locking/spinlock.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n175 (/kernel/locking/spinlock.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//./include/linux/spinlock.h?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n343 (/./include/linux/spinlock.h:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_object.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n415 (/net/rxrpc/peer_object.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_object.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n435 (/net/rxrpc/peer_object.c:435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_event.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n381 (/net/rxrpc/peer_event.c:381)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//net/rxrpc/peer_event.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n430 (/net/rxrpc/peer_event.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/workqueue.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2269 (/kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/workqueue.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n2415 (/kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//kernel/kthread.c?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n255 (/kernel/kthread.c:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree//arch/x86/entry/entry_64.S?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9#n352 (/arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6d21a41b7b1f46d5d5c3ddc26b55c5c4a6a826b9 (6d21a41b7b1f)