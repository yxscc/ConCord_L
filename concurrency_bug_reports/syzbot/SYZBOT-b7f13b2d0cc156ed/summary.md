# SYZBOT-b7f13b2d0cc156ed - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in cgroup_rstat_flush

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b7f13b2d0cc156edf61a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5a4d8944d6b1e1aaaa83ea42c116b520b4ed0394 (cachestat: do not flush stats in recency check)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/cgroup/rstat.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n351 (kernel/cgroup/rstat.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/rcupdate.h?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n329 (include/linux/rcupdate.h:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/rcupdate.h?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n781 (include/linux/rcupdate.h:781)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n4251 (mm/filemap.c:4251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n4407 (mm/filemap.c:4407)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n4372 (mm/filemap.c:4372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n114 (lib/dump_stack.c:114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n10196 (kernel/sched/core.c:10196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/cgroup/rstat.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n351 (kernel/cgroup/rstat.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/workingset.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n473 (mm/workingset.c:473)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n4314 (mm/filemap.c:4314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n4407 (mm/filemap.c:4407)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n4372 (mm/filemap.c:4372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=34afb82a3c67f869267a26f593b6f8fc6bf35905#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=34afb82a3c67f869267a26f593b6f8fc6bf35905 (34afb82a3c67)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c6653f49e4fd3b0d52c12a1fc814d6c5b234ea15 (c6653f49e4fd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c6653f49e4fd3b0d52c12a1fc814d6c5b234ea15 (c6653f49e4fd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e9d22f7a6655941fc8b2b942ed354ec780936b3e (e9d22f7a6655)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7c16f0a4ed1ce7b0dd1c01fc012e5bde89fe7748 (7c16f0a4ed1c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5f583a3162ffd9f7999af76b8ab634ce2dac9f90 (5f583a3162ff)