# SYZBOT-453b4249be2d6230 - Syzbot Bug Report

## Title
KCSAN: data-race in xfrm_lookup_with_ifid / xfrm_lookup_with_ifid (7)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=453b4249be2d6230df3fe02b5674d1467266b90c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de5724ca38fd5e442bae9c1fab31942b6544012d (xfrm: fix a data-race in xfrm_lookup_with_ifid())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n3218 (net/xfrm/xfrm_policy.c:3218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n3270 (net/xfrm/xfrm_policy.c:3270)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n3281 (net/xfrm/xfrm_policy.c:3281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n1246 (net/ipv6/ip6_output.c:1246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n139 (drivers/net/wireguard/socket.c:139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n178 (drivers/net/wireguard/socket.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n200 (drivers/net/wireguard/socket.c:200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n40 (drivers/net/wireguard/send.c:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n51 (drivers/net/wireguard/send.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n2630 (kernel/workqueue.c:2630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n2703 (kernel/workqueue.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n2784 (kernel/workqueue.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n3218 (net/xfrm/xfrm_policy.c:3218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n3270 (net/xfrm/xfrm_policy.c:3270)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n3281 (net/xfrm/xfrm_policy.c:3281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n1246 (net/ipv6/ip6_output.c:1246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n139 (drivers/net/wireguard/socket.c:139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n178 (drivers/net/wireguard/socket.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n200 (drivers/net/wireguard/socket.c:200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n40 (drivers/net/wireguard/send.c:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n51 (drivers/net/wireguard/send.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n2630 (kernel/workqueue.c:2630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n2703 (kernel/workqueue.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n2784 (kernel/workqueue.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5e62ed3b1c8a397185af53d6b94f04b9ff21ec7d (5e62ed3b1c8a)