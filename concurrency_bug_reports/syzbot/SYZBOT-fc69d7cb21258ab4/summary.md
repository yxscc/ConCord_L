# SYZBOT-fc69d7cb21258ab4 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in find_set_and_id

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=fc69d7cb21258ab4ae4d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5038517119d50ed0240059b1d7fc2faa92371c08 (netfilter: ipset: fix suspicious RCU usage in find_set_and_id)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9211bfbff80a7604273086fec5685efcdc10be2b (netfilter: add missing IS_ENABLED(CONFIG_BRIDGE_NETFILTER) checks to header-file.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=47e640af2e492cc28778dd6f894d50313f7fba75 (netfilter: add missing IS_ENABLED(CONFIG_NF_TABLES) check to header-file.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a1b2f04ea527397fcacacd09e0d690927feef429 (netfilter: add missing includes to a number of header-files.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0abc8bf4f2842e409926096f0fa009b468cbd855 (netfilter: add missing IS_ENABLED(CONFIG_NF_CONNTRACK) checks to some header-files.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bd96b4c75675e616eefef6d85d163530eef9c5e5 (netfilter: inline four headers files into another one.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=43dd16efc7f235f153804500a4363769bd2276fc (netfilter: nf_tables: store data in offload context registers)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=78458e3e08cda2aacaec9fde8c295dfc2f88618a (netfilter: add missing IS_ENABLED(CONFIG_NETFILTER) checks to some header-files.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=20a9379d9a03ee0712d225035308973ecc5f6783 (netfilter: remove "#ifdef __KERNEL__" guards from some headers.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bd8699e9e29287b5571b32b68c3dcd05985fa9b1 (netfilter: nft_bitwise: add offload support)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2a475c409fe81a76fb26a6b023509d648237bbe6 (kbuild: remove all netfilter headers from header-test blacklist.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7e59b3fea2a2510b52761c20ccc71d3e9f6b7db8 (netfilter: remove unnecessary spaces)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1b90af292e71b20d03b837d39406acfbdc5d4b2a (ipvs: Improve robustness to the ipvs sysctl)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5785cf15fd74ec3b1a076fd39bc67382a8455fe7 (netfilter: nf_tables: add missing prototypes.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0a30ba509fdeea740bedb81ce3bee4f74a759654 (netfilter: nf_nat_proto: make tables static)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e84fb4b3666dabd3917952fb33588daa891a6ad3 (netfilter: conntrack: use shared sysctl constants)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=105333435b4f3b21ffc325f32fae17719310db64 (netfilter: connlabels: prefer static lock initialiser)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8c0bb7873815bf8c3c4dfb24e8ebf4fefb4c35d2 (netfilter: synproxy: rename mss synproxy_options field)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c162610c7db2e9611a7b3ec806f9c97fcfec0b0b (Merge git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipset/ip_set_core.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n1001 (net/netfilter/ipset/ip_set_core.c:1001)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2199 (net/netlink/af_netlink.c:2199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n5435 (kernel/locking/lockdep.c:5435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipset/ip_set_core.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n1001 (net/netfilter/ipset/ip_set_core.c:1001)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipset/ip_set_core.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n1506 (net/netfilter/ipset/ip_set_core.c:1506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipset/ip_set_core.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n1541 (net/netfilter/ipset/ip_set_core.c:1541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2244 (net/netlink/af_netlink.c:2244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2000 (net/netlink/af_netlink.c:2000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n873 (net/socket.c:873)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n891 (net/socket.c:891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2042 (net/socket.c:2042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2060 (net/socket.c:2060)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2056 (net/socket.c:2056)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n2056 (net/socket.c:2056)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ab7541c3addd344939e76d0636da0048ce24f2db#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ab7541c3addd344939e76d0636da0048ce24f2db (ab7541c3addd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f4353c3e2aaf7f7d3c5a18271b368bf5292854c3 (f4353c3e2aaf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=5a9ef19454cd5daec8041bc7c3c11deb7456d9a0 (5a9ef19454cd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=56f200c78ce4d94680a27a1ce97a29ebeb4f23e1 (56f200c78ce4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=2747d5fdab78f43210256cd52fb2718e0b3cce74 (2747d5fdab78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=61678d28d4a45ef376f5d02a839cc37509ae9281 (61678d28d4a4)