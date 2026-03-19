# SYZBOT-76715a05746cd5db - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in bond_mii_monitor

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=76715a05746cd5db16bc8a77c1e65591953c8dae
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=42c7ded0eeacd2ba5db599205c71c279dc715de7 (bonding: fix lockdep splat in bond_miimon_commit())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/bonding/bond_main.c?id=89529367293c975c3580f49f38568f44848d5683#n2704 (drivers/net/bonding/bond_main.c:2704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/include/asm/atomic64_64.h?id=89529367293c975c3580f49f38568f44848d5683#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/atomic/atomic-long.h?id=89529367293c975c3580f49f38568f44848d5683#n41 (include/linux/atomic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/atomic/atomic-instrumented.h?id=89529367293c975c3580f49f38568f44848d5683#n1280 (include/linux/atomic/atomic-instrumented.h:1280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=89529367293c975c3580f49f38568f44848d5683#n636 (kernel/workqueue.c:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=89529367293c975c3580f49f38568f44848d5683#n663 (kernel/workqueue.c:663)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=89529367293c975c3580f49f38568f44848d5683#n2260 (kernel/workqueue.c:2260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=89529367293c975c3580f49f38568f44848d5683#n2264 (kernel/workqueue.c:2264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/bonding/bond_main.c?id=89529367293c975c3580f49f38568f44848d5683#n2785 (drivers/net/bonding/bond_main.c:2785)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=89529367293c975c3580f49f38568f44848d5683#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=89529367293c975c3580f49f38568f44848d5683#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/bonding/bond_main.c?id=89529367293c975c3580f49f38568f44848d5683#n2704 (drivers/net/bonding/bond_main.c:2704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/bonding/bond_main.c?id=89529367293c975c3580f49f38568f44848d5683#n2794 (drivers/net/bonding/bond_main.c:2794)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=89529367293c975c3580f49f38568f44848d5683#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/workqueue.c?id=89529367293c975c3580f49f38568f44848d5683#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/kthread.c?id=89529367293c975c3580f49f38568f44848d5683#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/entry_64.S?id=89529367293c975c3580f49f38568f44848d5683#n306 (arch/x86/entry/entry_64.S:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=89529367293c975c3580f49f38568f44848d5683 (89529367293c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=88603b6dc419445847923fcb7fe5080067a30f98 (88603b6dc419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2258c2dc850b8605cb66b3383e50b9dddd1c6580 (2258c2dc850b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1b929c02afd37871d5afb9d498426f83432e71c2 (1b929c02afd3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=98dbec0a0adc10d9441b6c29315406e275532eb3 (98dbec0a0adc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=89529367293c975c3580f49f38568f44848d5683 (89529367293c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=2d7afdcbc9d32423f177ee12b7c93783aea338fb (2d7afdcbc9d3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=0471005efac9ac70bffd50532f8de07a28eac5aa (0471005efac9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1f47510ed50a511e7085a61d1a52fbe21f097a7c (1f47510ed50a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c183e6c3ec342624c43269c099050d01eeb67e63 (c183e6c3ec34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c183e6c3ec342624c43269c099050d01eeb67e63 (c183e6c3ec34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c183e6c3ec342624c43269c099050d01eeb67e63 (c183e6c3ec34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c183e6c3ec342624c43269c099050d01eeb67e63 (c183e6c3ec34)