# SYZBOT-a8ab6640252500b1 - Syzbot Bug Report

## Title
linux-next test error: WARNING: suspicious RCU usage in veth_set_xdp_features

- **Crash Type**: linux-next test error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a8ab6640252500b16ea41b2180c3b88b7897e652
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5ce76fe1eead179c058d9151ee1f4088cfdc1c6b (veth: rely on rtnl_dereference() instead of on rcu_dereference() in veth_set_xdp_features())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/veth.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n1265 (drivers/net/veth.c:1265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n75 (net/core/rtnetlink.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n6171 (net/core/rtnetlink.c:6171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n6649 (kernel/locking/lockdep.c:6649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/veth.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n1265 (drivers/net/veth.c:1265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/veth.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n1891 (drivers/net/veth.c:1891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n3440 (net/core/rtnetlink.c:3440)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n3657 (net/core/rtnetlink.c:3657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n3670 (net/core/rtnetlink.c:3670)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n6174 (net/core/rtnetlink.c:6174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n2572 (net/netlink/af_netlink.c:2572)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n1942 (net/netlink/af_netlink.c:1942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n2142 (net/socket.c:2142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n2154 (net/socket.c:2154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n2150 (net/socket.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n2150 (net/socket.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=225b6b81afe63b3850b7cee0a3590f51144f2a75#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=225b6b81afe63b3850b7cee0a3590f51144f2a75 (225b6b81afe6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=225b6b81afe63b3850b7cee0a3590f51144f2a75 (225b6b81afe6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=225b6b81afe63b3850b7cee0a3590f51144f2a75 (225b6b81afe6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=225b6b81afe63b3850b7cee0a3590f51144f2a75 (225b6b81afe6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=225b6b81afe63b3850b7cee0a3590f51144f2a75 (225b6b81afe6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=225b6b81afe63b3850b7cee0a3590f51144f2a75 (225b6b81afe6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec0fa9a0a6fac454745c930bdb8619d0a354bac9 (ec0fa9a0a6fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec0fa9a0a6fac454745c930bdb8619d0a354bac9 (ec0fa9a0a6fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec0fa9a0a6fac454745c930bdb8619d0a354bac9 (ec0fa9a0a6fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec0fa9a0a6fac454745c930bdb8619d0a354bac9 (ec0fa9a0a6fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec0fa9a0a6fac454745c930bdb8619d0a354bac9 (ec0fa9a0a6fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec0fa9a0a6fac454745c930bdb8619d0a354bac9 (ec0fa9a0a6fa)