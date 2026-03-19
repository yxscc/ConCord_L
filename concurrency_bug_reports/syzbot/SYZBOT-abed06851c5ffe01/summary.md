# SYZBOT-abed06851c5ffe01 - Syzbot Bug Report

## Title
linux-next test error: BUG: sleeping function called from invalid context in sta_info_move_state

- **Crash Type**: linux-next test error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=abed06851c5ffe010921
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7bc40aedf24d31d8bea80e1161e996ef4299fb10 (mac80211: free sta in sta_info_insert_finish() on errors)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/sta_info.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n1962 (net/mac80211/sta_info.c:1962)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n955 (kernel/locking/mutex.c:955)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n1103 (kernel/locking/mutex.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n7293 (kernel/sched/core.c:7293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/sta_info.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n1962 (net/mac80211/sta_info.c:1962)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/sta_info.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n274 (net/mac80211/sta_info.c:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/sta_info.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n738 (net/mac80211/sta_info.c:738)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/ibss.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n592 (net/mac80211/ibss.c:592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/ibss.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n1700 (net/mac80211/ibss.c:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/mac80211/iface.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n1478 (net/mac80211/iface.c:1478)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n2272 (kernel/workqueue.c:2272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n2418 (kernel/workqueue.c:2418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=2ad4382198191b634e69a370d041928484ef0bf8#n292 (kernel/kthread.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=2ad4382198191b634e69a370d041928484ef0bf8#n296 (arch/x86/entry/entry_64.S:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=2ad4382198191b634e69a370d041928484ef0bf8 (2ad438219819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=2ad4382198191b634e69a370d041928484ef0bf8 (2ad438219819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=cf7cd542d1b538f6e9e83490bc090dd773f4266d (cf7cd542d1b5)