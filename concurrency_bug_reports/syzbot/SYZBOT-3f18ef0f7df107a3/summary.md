# SYZBOT-3f18ef0f7df107a3 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in __rtnl_unlock

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3f18ef0f7df107a3f6a0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f130a0cc1b4ff1ef28a307428d40436032e2b66e (inet: fix lwtunnel_valid_encap_type() lock imbalance)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=1dd2af7963e95df90590fe40425fe1bdf982ae8f (ipv4: fib: Convert RTM_NEWROUTE and RTM_DELROUTE to per-netns RTNL.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=af08cc40ea6176e5c875fa80b665cdb3b9c930bc (net-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=af08cc40ea6176e5c875fa80b665cdb3b9c930bc (net-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n142 (net/core/rtnetlink.c:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n5289 (kernel/locking/lockdep.c:5289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n5518 (kernel/locking/lockdep.c:5518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n5872 (kernel/locking/lockdep.c:5872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/mutex.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n891 (kernel/locking/mutex.c:891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n142 (net/core/rtnetlink.c:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/lwtunnel.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n169 (net/core/lwtunnel.c:169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/lwtunnel.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n209 (net/core/lwtunnel.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/fib_frontend.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n808 (net/ipv4/fib_frontend.c:808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/fib_frontend.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n917 (net/ipv4/fib_frontend.c:917)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n6919 (net/core/rtnetlink.c:6919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n2534 (net/netlink/af_netlink.c:2534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n1313 (net/netlink/af_netlink.c:1313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n1883 (net/netlink/af_netlink.c:1883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n709 (net/socket.c:709)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n2564 (net/socket.c:2564)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n2618 (net/socket.c:2618)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n2650 (net/socket.c:2650)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=3424291dd242c4fe9f5cff236f73beef7b5c4909#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c62e6f056ea308d6382450c1cb32e41727375885 (c62e6f056ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3424291dd242c4fe9f5cff236f73beef7b5c4909 (3424291dd242)