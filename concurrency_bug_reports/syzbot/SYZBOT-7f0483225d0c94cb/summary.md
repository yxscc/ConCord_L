# SYZBOT-7f0483225d0c94cb - Syzbot Bug Report

## Title
WARNING: bad unlock balance in rxrpc_do_sendmsg

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: inconclusive

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7f0483225d0c94cb3441
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b0f571ecd7943423c25947439045f0d352ca3dbf (rxrpc: Fix locking in rxrpc's sendmsg)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git/commit/?id=f1e941dbf80a9b8bab0bffbc4cbe41cc7f4c6fb6 (git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1c23f9e627a7b412978b4e852793c5e3c3efc555 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://github.com/torvalds/linux/commit/568035b01cfb107af8d2e4bd2fb9aea22cf5b868 (https://github.com/torvalds/linux.git 568035b01cfb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=568035b01cfb107af8d2e4bd2fb9aea22cf5b868 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git 568035b01cfb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=15b3f48a4339e3c16acf18624e2b7f60bc5e9a2c (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=88084a3df1672e131ddc1b4e39eeacfd39864acf (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=59250f8a7f3a60a2661b84cbafc1e0eb5d05ec9b (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=59250f8a7f3a60a2661b84cbafc1e0eb5d05ec9b (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=438645193e59e91761ccb3fa55f6ce70b615ff93 (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=438645193e59e91761ccb3fa55f6ce70b615ff93 (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/sendmsg.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n754 (net/rxrpc/sendmsg.c:754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/trace/events/lock.h?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n69 (include/trace/events/lock.h:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n5332 (kernel/locking/lockdep.c:5332)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n5685 (kernel/locking/lockdep.c:5685)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n907 (kernel/locking/mutex.c:907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/sendmsg.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n754 (net/rxrpc/sendmsg.c:754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/af_rxrpc.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n561 (net/rxrpc/af_rxrpc.c:561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n714 (net/socket.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n734 (net/socket.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n2488 (net/socket.c:2488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n2542 (net/socket.c:2542)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n2571 (net/socket.c:2571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n2580 (net/socket.c:2580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n2578 (net/socket.c:2578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n2578 (net/socket.c:2578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=88084a3df1672e131ddc1b4e39eeacfd39864acf#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=88084a3df1672e131ddc1b4e39eeacfd39864acf (88084a3df167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=59250f8a7f3a60a2661b84cbafc1e0eb5d05ec9b (59250f8a7f3a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=438645193e59e91761ccb3fa55f6ce70b615ff93 (438645193e59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=819d11507f6637731947836e6308f5966d64cf9d (819d11507f66)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=e6007b85dfa284c4726c249e3c2fc4181ca8e179 (e6007b85dfa2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=4b443bc1785f28df56fdbd6a107dc68ef7d5aa8e (4b443bc1785f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7c63f26cb518f57aa5feaef7e0abe2697155df35 (7c63f26cb518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3123109284176b1532874591f7c81f3837bbdc17 (312310928417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=438645193e59e91761ccb3fa55f6ce70b615ff93 (438645193e59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=d6d86830705f173fca6087a3e67ceaf68db80523 (d6d86830705f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=eaa266d83a3730a15de2ceebcc89e8f6290e8cf6 (eaa266d83a37)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=242db6ce976a75072a898db53e1f3b0f3667f0ba (242db6ce976a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=4b443bc1785f28df56fdbd6a107dc68ef7d5aa8e (4b443bc1785f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=4b443bc1785f28df56fdbd6a107dc68ef7d5aa8e (4b443bc1785f)