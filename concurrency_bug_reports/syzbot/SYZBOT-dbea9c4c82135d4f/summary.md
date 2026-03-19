# SYZBOT-dbea9c4c82135d4f - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in tomoyo_encode2

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=dbea9c4c82135d4f5da3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n847 (security/tomoyo/file.c:847)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/mm.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n197 (include/linux/sched/mm.h:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n497 (mm/slab.h:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2827 (mm/slub.c:2827)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2916 (mm/slub.c:2916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4054 (mm/slub.c:4054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n561 (include/linux/slab.h:561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n686 (include/linux/slab.h:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/realpath.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n45 (security/tomoyo/realpath.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/realpath.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n31 (security/tomoyo/realpath.c:31)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/realpath.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n80 (security/tomoyo/realpath.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/realpath.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n288 (security/tomoyo/realpath.c:288)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n151 (security/tomoyo/file.c:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n822 (security/tomoyo/file.c:822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1295 (security/security.c:1295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n131 (fs/stat.c:131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n199 (fs/stat.c:199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n217 (fs/stat.c:217)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n3380 (include/linux/fs.h:3380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n359 (fs/stat.c:359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)