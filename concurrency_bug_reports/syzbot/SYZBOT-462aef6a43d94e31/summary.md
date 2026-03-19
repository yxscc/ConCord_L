# SYZBOT-462aef6a43d94e31 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in vxlan_xmit

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=462aef6a43d94e31a8055fff535444eee55decf4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=85e8b032d6ebb0f698a34dd22c2f13443d905888 (vxlan: add missing rcu_read_lock() in neigh_reduce())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/addrconf.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n313 (include/net/addrconf.h:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/include/asm/atomic64_64.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/asm-generic/atomic-instrumented.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/asm-generic/atomic-long.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n617 (kernel/workqueue.c:617)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n644 (kernel/workqueue.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n2247 (kernel/workqueue.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n2251 (kernel/workqueue.c:2251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/dev.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n4180 (net/core/dev.c:4180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/addrconf.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n313 (include/net/addrconf.h:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/addrconf.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n311 (include/net/addrconf.h:311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/vxlan.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n2167 (drivers/net/vxlan.c:2167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/vxlan.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n2919 (drivers/net/vxlan.c:2919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/netdevice.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n4944 (include/linux/netdevice.h:4944)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/netdevice.h?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n4958 (include/linux/netdevice.h:4958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/dev.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n3654 (net/core/dev.c:3654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/dev.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n3670 (net/core/dev.c:3670)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/dev.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n4246 (net/core/dev.c:4246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n287 (drivers/net/ipvlan/ipvlan_core.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n2276 (kernel/workqueue.c:2276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n2422 (kernel/workqueue.c:2422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/kthread.c?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/entry_64.S?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=dda2626b86c2c1813b7bfdd10d2fdd849611fc97 (dda2626b86c2)