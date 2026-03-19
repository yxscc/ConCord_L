# SYZBOT-bd051aba08653751 - Syzbot Bug Report

## Title
possible deadlock in team_vlan_rx_add_vid

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=bd051aba086537515cdb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=471b83bd8bbe4e89743683ef8ecb78f7029d8288 (team: Forbid enslaving team device to itself)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/team/team.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1868 (drivers/net/team/team.c:1868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/team/team.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1947 (drivers/net/team/team.c:1947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n77 (net/core/rtnetlink.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n4662 (net/core/rtnetlink.c:4662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/team/team.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1947 (drivers/net/team/team.c:1947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1765 (kernel/locking/lockdep.c:1765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1809 (kernel/locking/lockdep.c:1809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2405 (kernel/locking/lockdep.c:2405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n3435 (kernel/locking/lockdep.c:3435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n3924 (kernel/locking/lockdep.c:3924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n757 (kernel/locking/mutex.c:757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n894 (kernel/locking/mutex.c:894)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n909 (kernel/locking/mutex.c:909)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/team/team.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1868 (drivers/net/team/team.c:1868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/8021q/vlan_core.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n210 (net/8021q/vlan_core.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/8021q/vlan_core.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n278 (net/8021q/vlan_core.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/8021q/vlan_core.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n308 (net/8021q/vlan_core.c:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/8021q/vlan.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n381 (net/8021q/vlan.c:381)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n93 (kernel/notifier.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n394 (kernel/notifier.c:394)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n401 (kernel/notifier.c:401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1735 (net/core/dev.c:1735)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1753 (net/core/dev.c:1753)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1433 (net/core/dev.c:1433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/team/team.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1219 (drivers/net/team/team.c:1219)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/team/team.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1948 (drivers/net/team/team.c:1948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2248 (net/core/rtnetlink.c:2248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2382 (net/core/rtnetlink.c:2382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2636 (net/core/rtnetlink.c:2636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n4665 (net/core/rtnetlink.c:4665)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2455 (net/netlink/af_netlink.c:2455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n4683 (net/core/rtnetlink.c:4683)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1317 (net/netlink/af_netlink.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1343 (net/netlink/af_netlink.c:1343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n1908 (net/netlink/af_netlink.c:1908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n642 (net/socket.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n652 (net/socket.c:652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2126 (net/socket.c:2126)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2164 (net/socket.c:2164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2173 (net/socket.c:2173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2171 (net/socket.c:2171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n2171 (net/socket.c:2171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8 (0b5b1f9a78b5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0b5b1f9a78b5e1bb3c3972fcd27dc013367550f8 (0b5b1f9a78b5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=7c5cca3588545e7f255171e28e0dd6e384ebb91d (7c5cca358854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=1be52e97ed3e524f82e25d6e53f48df3c6e85282 (1be52e97ed3e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=6feddb4913011437aaafe34d672aceebdb7c201f (6feddb491301)