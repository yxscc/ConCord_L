# SYZBOT-061d370693bdd99f - Syzbot Bug Report

## Title
KCSAN: data-race in __mod_timer / kvfree_call_rcu

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=061d370693bdd99f9d34
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a23da88c6c80e41e0503e0b481a22c9eea63f263 (rcu/kvfree: Fix data-race in __mod_timer / kvfree_call_rcu)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=adc218676eef25575469234709c2d87185ca223a#n3520 (kernel/rcu/tree.c:3520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=adc218676eef25575469234709c2d87185ca223a#n3839 (kernel/rcu/tree.c:3839)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/lpm_trie.c?id=adc218676eef25575469234709c2d87185ca223a#n441 (kernel/bpf/lpm_trie.c:441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=adc218676eef25575469234709c2d87185ca223a#n203 (kernel/bpf/syscall.c:203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=adc218676eef25575469234709c2d87185ca223a#n1849 (kernel/bpf/syscall.c:1849)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=adc218676eef25575469234709c2d87185ca223a#n5162 (kernel/bpf/syscall.c:5162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=adc218676eef25575469234709c2d87185ca223a#n5760 (kernel/bpf/syscall.c:5760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=adc218676eef25575469234709c2d87185ca223a#n5758 (kernel/bpf/syscall.c:5758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=adc218676eef25575469234709c2d87185ca223a#n5758 (kernel/bpf/syscall.c:5758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=adc218676eef25575469234709c2d87185ca223a#n322 (arch/x86/include/generated/asm/syscalls_64.h:322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=adc218676eef25575469234709c2d87185ca223a#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=adc218676eef25575469234709c2d87185ca223a#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=adc218676eef25575469234709c2d87185ca223a#n1173 (kernel/time/timer.c:1173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=adc218676eef25575469234709c2d87185ca223a#n1330 (kernel/time/timer.c:1330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=adc218676eef25575469234709c2d87185ca223a#n2523 (kernel/workqueue.c:2523)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=adc218676eef25575469234709c2d87185ca223a#n2552 (kernel/workqueue.c:2552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/workqueue.h?id=adc218676eef25575469234709c2d87185ca223a#n677 (include/linux/workqueue.h:677)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=adc218676eef25575469234709c2d87185ca223a#n3525 (kernel/rcu/tree.c:3525)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=adc218676eef25575469234709c2d87185ca223a#n3643 (kernel/rcu/tree.c:3643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=adc218676eef25575469234709c2d87185ca223a#n3229 (kernel/workqueue.c:3229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=adc218676eef25575469234709c2d87185ca223a#n3310 (kernel/workqueue.c:3310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=adc218676eef25575469234709c2d87185ca223a#n3391 (kernel/workqueue.c:3391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=adc218676eef25575469234709c2d87185ca223a#n389 (kernel/kthread.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=adc218676eef25575469234709c2d87185ca223a#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=adc218676eef25575469234709c2d87185ca223a#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=adc218676eef25575469234709c2d87185ca223a (adc218676eef)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b5a24181e461e8bfa8cdf35e1804679dc1bebcdd (b5a24181e461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4236f913808cebef1b9e078726a4e5d56064f7ad (4236f913808c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=715ca9dd687f89ddaac8ec8ccb3b5e5a30311a99 (715ca9dd687f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5b7c893ed5ed0fc1cbe28c0e3296a6fb45698486 (5b7c893ed5ed)