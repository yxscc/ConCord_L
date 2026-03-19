# SYZBOT-92beb3d46aab4987 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in bond_ethtool_get_ts_info

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=92beb3d46aab498710fa
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9b80ccda233fa6c59de411bf889cc4d0e028f2c7 (bonding: fix missed rcu protection)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=aa6034678e873db8bd5c5a4b73f8b88c469374d6 (bonding: use rcu_dereference_rtnl when get bonding active slave)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/bonding.h?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n353 (include/net/bonding.h:353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n1682 (include/net/sock.h:1682)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n1043 (net/core/sock.c:1043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/bonding.h?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n353 (include/net/bonding.h:353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_main.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n5595 (drivers/net/bonding/bond_main.c:5595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ethtool/common.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n551 (net/ethtool/common.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ethtool/common.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n565 (net/ethtool/common.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n846 (net/core/sock.c:846)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n893 (net/core/sock.c:893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n1198 (net/core/sock.c:1198)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n2176 (net/socket.c:2176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n2191 (net/socket.c:2191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=feb9c5e19e913b53cb536a7aa7c9f20107bb51ec (feb9c5e19e91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ec7f49619d8ee13e108740c82f942cd401b989e9 (ec7f49619d8e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=3cc5c6a7829a67d943a8e9c42edbcc0db18493e2 (3cc5c6a7829a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=01f4685797a5723b0046da03c30185ac9ff42b30 (01f4685797a5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0ac824f379fba2c2b17b75fd5ada69cd68c66348 (0ac824f379fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=01f4685797a5723b0046da03c30185ac9ff42b30 (01f4685797a5)