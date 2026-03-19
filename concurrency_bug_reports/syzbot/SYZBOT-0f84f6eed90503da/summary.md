# SYZBOT-0f84f6eed90503da - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in qrtr_ns_worker

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0f84f6eed90503da72fc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a7809ff90ce6c48598d3c4ab54eb599bec1e9c42 (net: qrtr: ns: Protect radix_tree_deref_slot() using rcu read locks)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e42671084361302141a09284fde9bbc14fdd16bf (net: qrtr: Do not depend on ARCH_QCOM)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/radix-tree.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n176 (include/linux/radix-tree.h:176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n403 (include/linux/spinlock.h:403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2241 (kernel/workqueue.c:2241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2243 (kernel/workqueue.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/radix-tree.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n176 (include/linux/radix-tree.h:176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/qrtr/ns.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n558 (net/qrtr/ns.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/qrtr/ns.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n674 (net/qrtr/ns.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2268 (kernel/workqueue.c:2268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2414 (kernel/workqueue.c:2414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n268 (kernel/kthread.c:268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)