# SYZBOT-b743957adcee51f5 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in tipc_bearer_find

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b743957adcee51f5e0e3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ed4ffdfec26dfe1bb02435afd1e01f61426f7212 (tipc: Fix missing RTNL lock protection during setting link properties)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/bearer.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n177 (net/tipc/bearer.c:177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n634 (net/netlink/genetlink.c:634)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n33 (net/netlink/genetlink.c:33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n622 (net/netlink/genetlink.c:622)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n4592 (kernel/locking/lockdep.c:4592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/bearer.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n177 (net/tipc/bearer.c:177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/netlink_compat.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n729 (net/tipc/netlink_compat.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/netlink_compat.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n288 (net/tipc/netlink_compat.c:288)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/netlink_compat.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n335 (net/tipc/netlink_compat.c:335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/netlink_compat.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n1119 (net/tipc/netlink_compat.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/netlink_compat.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n1201 (net/tipc/netlink_compat.c:1201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n599 (net/netlink/genetlink.c:599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n624 (net/netlink/genetlink.c:624)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n2442 (net/netlink/af_netlink.c:2442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n635 (net/netlink/genetlink.c:635)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n1308 (net/netlink/af_netlink.c:1308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n1334 (net/netlink/af_netlink.c:1334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n1897 (net/netlink/af_netlink.c:1897)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n630 (net/socket.c:630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n640 (net/socket.c:640)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n2046 (net/socket.c:2046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n2080 (net/socket.c:2080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n2091 (net/socket.c:2091)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n2087 (net/socket.c:2087)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f9f1e414128ea58d8e848a0275db0f644c9e9f45 (f9f1e414128e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)