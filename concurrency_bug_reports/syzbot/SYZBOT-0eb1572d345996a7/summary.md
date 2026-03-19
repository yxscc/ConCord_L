# SYZBOT-0eb1572d345996a7 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in tomoyo_update_domain

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0eb1572d345996a7aa07b362b0e9ed3561526d17
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=13311e74253fe64329390df80bed3f07314ddd61#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n847 (security/tomoyo/file.c:847)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=13311e74253fe64329390df80bed3f07314ddd61#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=13311e74253fe64329390df80bed3f07314ddd61#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=13311e74253fe64329390df80bed3f07314ddd61#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=13311e74253fe64329390df80bed3f07314ddd61#n938 (kernel/locking/mutex.c:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=13311e74253fe64329390df80bed3f07314ddd61#n1104 (kernel/locking/mutex.c:1104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/domain.c?id=13311e74253fe64329390df80bed3f07314ddd61#n121 (security/tomoyo/domain.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n398 (security/tomoyo/file.c:398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n1022 (security/tomoyo/file.c:1022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=13311e74253fe64329390df80bed3f07314ddd61#n1152 (security/tomoyo/common.c:1152)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=13311e74253fe64329390df80bed3f07314ddd61#n2042 (security/tomoyo/common.c:2042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=13311e74253fe64329390df80bed3f07314ddd61#n2103 (security/tomoyo/common.c:2103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n168 (security/tomoyo/file.c:168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n587 (security/tomoyo/file.c:587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n573 (security/tomoyo/file.c:573)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=13311e74253fe64329390df80bed3f07314ddd61#n838 (security/tomoyo/file.c:838)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=13311e74253fe64329390df80bed3f07314ddd61#n1332 (security/security.c:1332)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=13311e74253fe64329390df80bed3f07314ddd61#n139 (fs/stat.c:139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=13311e74253fe64329390df80bed3f07314ddd61#n207 (fs/stat.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=13311e74253fe64329390df80bed3f07314ddd61#n225 (fs/stat.c:225)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=13311e74253fe64329390df80bed3f07314ddd61#n3384 (include/linux/fs.h:3384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=13311e74253fe64329390df80bed3f07314ddd61#n380 (fs/stat.c:380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=13311e74253fe64329390df80bed3f07314ddd61#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=13311e74253fe64329390df80bed3f07314ddd61 (13311e74253f)