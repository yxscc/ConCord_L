# SYZBOT-c3d0d9c42d59ff64 - Syzbot Bug Report

## Title
net test error: WARNING: suspicious RCU usage in veth_set_xdp_features

- **Crash Type**: net test error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c3d0d9c42d59ff644ea6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5ce76fe1eead179c058d9151ee1f4088cfdc1c6b (veth: rely on rtnl_dereference() instead of on rcu_dereference() in veth_set_xdp_features())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/veth.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n1265 (drivers/net/veth.c:1265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/rtnetlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n75 (net/core/rtnetlink.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/rtnetlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n6171 (net/core/rtnetlink.c:6171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/locking/lockdep.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n6599 (kernel/locking/lockdep.c:6599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/veth.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n1265 (drivers/net/veth.c:1265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/drivers/net/veth.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n1891 (drivers/net/veth.c:1891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/rtnetlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n3440 (net/core/rtnetlink.c:3440)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/rtnetlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n3657 (net/core/rtnetlink.c:3657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/rtnetlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n3670 (net/core/rtnetlink.c:3670)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/rtnetlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n6174 (net/core/rtnetlink.c:6174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n2574 (net/netlink/af_netlink.c:2574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n1942 (net/netlink/af_netlink.c:1942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n2142 (net/socket.c:2142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n2154 (net/socket.c:2154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n2150 (net/socket.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n2150 (net/socket.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=248401cb2c4612d83eb0c352ee8103b78b8eb365#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=248401cb2c4612d83eb0c352ee8103b78b8eb365 (248401cb2c46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=248401cb2c4612d83eb0c352ee8103b78b8eb365 (248401cb2c46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=248401cb2c4612d83eb0c352ee8103b78b8eb365 (248401cb2c46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=28e8cabe80f3e6e3c98121576eda898eeb20f1b1 (28e8cabe80f3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=28e8cabe80f3e6e3c98121576eda898eeb20f1b1 (28e8cabe80f3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=28e8cabe80f3e6e3c98121576eda898eeb20f1b1 (28e8cabe80f3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=512dd354718b98c60d4ff6017ff8c9f66c10d03f (512dd354718b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=512dd354718b98c60d4ff6017ff8c9f66c10d03f (512dd354718b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=512dd354718b98c60d4ff6017ff8c9f66c10d03f (512dd354718b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=512dd354718b98c60d4ff6017ff8c9f66c10d03f (512dd354718b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=512dd354718b98c60d4ff6017ff8c9f66c10d03f (512dd354718b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=512dd354718b98c60d4ff6017ff8c9f66c10d03f (512dd354718b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=1a9dc5610ef89d807acdcfbff93a558f341a44da (1a9dc5610ef8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=1a9dc5610ef89d807acdcfbff93a558f341a44da (1a9dc5610ef8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=1a9dc5610ef89d807acdcfbff93a558f341a44da (1a9dc5610ef8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=22a825c541d775c1dbe7b2402786025acad6727b (22a825c541d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=22a825c541d775c1dbe7b2402786025acad6727b (22a825c541d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=22a825c541d775c1dbe7b2402786025acad6727b (22a825c541d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=064d70527aaab23ef46c2481df706451f6814106 (064d70527aaa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=064d70527aaab23ef46c2481df706451f6814106 (064d70527aaa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=064d70527aaab23ef46c2481df706451f6814106 (064d70527aaa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=064d70527aaab23ef46c2481df706451f6814106 (064d70527aaa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=064d70527aaab23ef46c2481df706451f6814106 (064d70527aaa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=064d70527aaab23ef46c2481df706451f6814106 (064d70527aaa)