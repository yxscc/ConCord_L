# SYZBOT-c2de99a72baaa06d - Syzbot Bug Report

## Title
KCSAN: data-race in strscpy / strscpy (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c2de99a72baaa06d31f3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cf587db2ee0261c74d04f61f39783db88a0b65e4 (kernel: Allow a kernel thread's name to be set in copy_process)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/string.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n165 (lib/string.c:165)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/string_helpers.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n835 (lib/string_helpers.c:835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n1232 (fs/exec.c:1232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched.h?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n1984 (include/linux/sched.h:1984)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n474 (kernel/kthread.c:474)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n512 (kernel/kthread.c:512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3848 (fs/ext4/super.c:3848)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3983 (fs/ext4/super.c:3983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n5480 (fs/ext4/super.c:5480)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n5637 (fs/ext4/super.c:5637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n1303 (fs/super.c:1303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n5668 (fs/ext4/super.c:5668)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n1510 (fs/super.c:1510)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3042 (fs/namespace.c:3042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3372 (fs/namespace.c:3372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3385 (fs/namespace.c:3385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3594 (fs/namespace.c:3594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3571 (fs/namespace.c:3571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n3571 (fs/namespace.c:3571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/string.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n174 (lib/string.c:174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/helpers.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n260 (kernel/bpf/helpers.c:260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/helpers.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n252 (kernel/bpf/helpers.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/core.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n1822 (kernel/bpf/core.c:1822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/core.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n2043 (kernel/bpf/core.c:2043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n1124 (include/linux/bpf.h:1124)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/filter.h?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n601 (include/linux/filter.h:601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/filter.h?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n608 (include/linux/filter.h:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/bpf_trace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n2263 (kernel/trace/bpf_trace.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/bpf_trace.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n2304 (kernel/trace/bpf_trace.c:2304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/trace/events/sched.h?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n222 (include/trace/events/sched.h:222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/trace/events/sched.h?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n222 (include/trace/events/sched.h:222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n6622 (kernel/sched/core.c:6622)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n6701 (kernel/sched/core.c:6701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n6760 (kernel/sched/core.c:6760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n369 (kernel/kthread.c:369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8#n308 (arch/x86/entry/entry_64.S:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=76f598ba7d8e2bfb4855b5298caedd5af0c374a8 (76f598ba7d8e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fc89d7fb499b0162e081f434d45e8d1b47e82ece (fc89d7fb499b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae3419fbac845b4d3f3a9fae4cc80c68d82cdf6e (ae3419fbac84)