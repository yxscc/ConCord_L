# SYZBOT-11210d3673819185 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in unmap_page_range (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: unreliable

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=11210d36738191856de4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=337546e83fc7e50917f44846beee936abb9c9f1f (mm/oom_kill.c: prevent a race between process_mrelease and exit_mmap)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1ccf7294b76d28d5151f024351c747ccf101d66e (drm/i915/guc: Relax CTB response timeout)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n4885 (kernel/locking/lockdep.c:4885)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n5625 (kernel/locking/lockdep.c:5625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n5590 (kernel/locking/lockdep.c:5590)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n142 (include/linux/spinlock_api_smp.h:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n154 (kernel/locking/spinlock.c:154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n363 (include/linux/spinlock.h:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n1320 (mm/memory.c:1320)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n1481 (mm/memory.c:1481)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n1510 (mm/memory.c:1510)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n1531 (mm/memory.c:1531)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n1552 (mm/memory.c:1552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/oom_kill.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n555 (mm/oom_kill.c:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/oom_kill.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n1199 (mm/oom_kill.c:1199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816#n4885 (kernel/locking/lockdep.c:4885)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816 (1fc596a56b33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816 (1fc596a56b33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=42eb8fdac2fc5d62392dcfcf0253753e821a97b0 (42eb8fdac2fc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bdcc9f6a568275aed4cc32fd2312432d2ff1b704 (bdcc9f6a5682)