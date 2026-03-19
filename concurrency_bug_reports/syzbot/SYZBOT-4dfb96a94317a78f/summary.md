# SYZBOT-4dfb96a94317a78f - Syzbot Bug Report

## Title
KCSAN: data-race in call_rcu / rcu_gp_fqs_loop

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=4dfb96a94317a78f44d9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2431774f04d1050292054c763070021bade7b151 (rcu: Mark accesses to rcu_state.n_force_qs)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n1910 (kernel/rcu/tree.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n1971 (kernel/rcu/tree.c:1971)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n2130 (kernel/rcu/tree.c:2130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n319 (kernel/kthread.c:319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n2904 (kernel/rcu/tree.c:2904)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n3020 (kernel/rcu/tree.c:3020)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n3067 (kernel/rcu/tree.c:3067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/dcache.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n596 (fs/dcache.c:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/dcache.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n888 (fs/dcache.c:888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n4172 (fs/namei.c:4172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n4217 (fs/namei.c:4217)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n4215 (fs/namei.c:4215)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n4215 (fs/namei.c:4215)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9c0c4d24ac000e52d55348961d3a3ba42065e0cf (9c0c4d24ac00)