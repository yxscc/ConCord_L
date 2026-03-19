# SYZBOT-c368d5b2978d76ad - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context at mm/slab.h:LINE

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c368d5b2978d76adb9975561a254d2b59bfafa56
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=36f41f8fc6d8aa9f8c9072d66ff7cf9055f5e69b (af_key: do not use GFP_KERNEL in atomic contexts)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n3649 (net/key/af_key.c:3649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n293 (net/key/af_key.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=623ce3456671ea842c0ebda79c38655c8c04af74#n304 (include/linux/spinlock.h:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n1028 (net/xfrm/xfrm_policy.c:1028)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n5994 (kernel/sched/core.c:5994)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n5947 (kernel/sched/core.c:5947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=623ce3456671ea842c0ebda79c38655c8c04af74#n416 (mm/slab.h:416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n3383 (mm/slab.c:3383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n3559 (mm/slab.c:3559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n1037 (net/core/skbuff.c:1037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n207 (net/key/af_key.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n281 (net/key/af_key.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2685 (net/key/af_key.c:2685)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n1042 (net/xfrm/xfrm_policy.c:1042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2695 (net/key/af_key.c:2695)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n299 (net/key/af_key.c:299)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2722 (net/key/af_key.c:2722)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2814 (net/key/af_key.c:2814)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/key/af_key.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n3650 (net/key/af_key.c:3650)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n633 (net/socket.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n643 (net/socket.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2035 (net/socket.c:2035)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2069 (net/socket.c:2069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2080 (net/socket.c:2080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=623ce3456671ea842c0ebda79c38655c8c04af74#n2076 (net/socket.c:2076)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=623ce3456671ea842c0ebda79c38655c8c04af74 (623ce3456671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=043cd07c555f74ab51c9589d1f5baff4b29929ae (043cd07c555f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=623ce3456671ea842c0ebda79c38655c8c04af74 (623ce3456671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3b2b69efeca734b78bc85fd02253b0465bb2bec7 (3b2b69efeca7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3b2b69efeca734b78bc85fd02253b0465bb2bec7 (3b2b69efeca7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=91dfed74eabcdae9378131546c446442c29bf769 (91dfed74eabc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=91dfed74eabcdae9378131546c446442c29bf769 (91dfed74eabc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ef954844c7ace62f773f4f23e28d2d915adc419f (ef954844c7ac)