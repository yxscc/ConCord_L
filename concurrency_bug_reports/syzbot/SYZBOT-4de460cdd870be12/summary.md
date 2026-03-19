# SYZBOT-4de460cdd870be12 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context at mm/slab.h:LINE (2)

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=4de460cdd870be12a6bd1dbfb3e12290225fef0d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2310035fa03f651dd5b03f19a26a97512aa8842c (bpf: fix incorrect kmalloc usage in lpm_trie MAP_GET_NEXT_KEY rcu region)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n419 (mm/slab.h:419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n836 (kernel/bpf/syscall.c:836)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1881 (kernel/bpf/syscall.c:1881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1846 (kernel/bpf/syscall.c:1846)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/sched/core.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n6060 (kernel/sched/core.c:6060)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/sched/core.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n6013 (kernel/sched/core.c:6013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n419 (mm/slab.h:419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n3368 (mm/slab.c:3368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n3706 (mm/slab.c:3706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n3717 (mm/slab.c:3717)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n504 (include/linux/slab.h:504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/lpm_trie.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n626 (kernel/bpf/lpm_trie.c:626)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n842 (kernel/bpf/syscall.c:842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1881 (kernel/bpf/syscall.c:1881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1846 (kernel/bpf/syscall.c:1846)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/./include/linux/rcupdate.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n302 (./include/linux/rcupdate.h:302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n836 (kernel/bpf/syscall.c:836)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1881 (kernel/bpf/syscall.c:1881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1846 (kernel/bpf/syscall.c:1846)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/lockdep.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n4585 (kernel/locking/lockdep.c:4585)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/rcupdate.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n301 (include/linux/rcupdate.h:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/sched/core.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n6025 (kernel/sched/core.c:6025)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/sched/core.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n6013 (kernel/sched/core.c:6013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n419 (mm/slab.h:419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n3368 (mm/slab.c:3368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n3706 (mm/slab.c:3706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n3717 (mm/slab.c:3717)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n504 (include/linux/slab.h:504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/lpm_trie.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n626 (kernel/bpf/lpm_trie.c:626)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n842 (kernel/bpf/syscall.c:842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1881 (kernel/bpf/syscall.c:1881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0#n1846 (kernel/bpf/syscall.c:1846)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0 (ebdd7b491b8a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=ebdd7b491b8a65d65936e07004caabca4a3c94a0 (ebdd7b491b8a)