# SYZBOT-3025b9294f8cb0ed - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in ctrl_cmd_new_lookup

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3025b9294f8cb0ede850
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a7809ff90ce6c48598d3c4ab54eb599bec1e9c42 (net: qrtr: ns: Protect radix_tree_deref_slot() using rcu read locks)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e42671084361302141a09284fde9bbc14fdd16bf (net: qrtr: Do not depend on ARCH_QCOM)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a7809ff90ce6c48598d3c4ab54eb599bec1e9c42 (net: qrtr: ns: Protect radix_tree_deref_slot() using rcu read locks)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/radix-tree.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n176 (include/linux/radix-tree.h:176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/compiler.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n279 (include/linux/compiler.h:279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-instrumented.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n855 (include/asm-generic/atomic-instrumented.h:855)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n40 (include/asm-generic/atomic-long.h:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n615 (kernel/workqueue.c:615)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n642 (kernel/workqueue.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2239 (kernel/workqueue.c:2239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2243 (kernel/workqueue.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/radix-tree.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n176 (include/linux/radix-tree.h:176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/radix-tree.h?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n174 (include/linux/radix-tree.h:174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/qrtr/ns.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n558 (net/qrtr/ns.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/qrtr/ns.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n674 (net/qrtr/ns.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7ae77150d94d3b535c7b85e6b3647113095e79bf#n2268 (kernel/workqueue.c:2268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e7b08814b16b80a0bf76eeca16317f8c2ed23b8c (e7b08814b16b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6ba1b005ffc388c2aeaddae20da29e4810dea298 (6ba1b005ffc3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1590a2e1c681b0991bd42c992cabfd380e0338f2 (1590a2e1c681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ae77150d94d3b535c7b85e6b3647113095e79bf (7ae77150d94d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e28f0104343d0c132fa37f479870c9e43355fee4 (e28f0104343d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b10b8ad862118bf42c28a98b0f067619aadcfb23 (b10b8ad86211)