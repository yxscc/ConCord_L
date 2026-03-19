# SYZBOT-c669c1136495a2e7 - Syzbot Bug Report

## Title
KCSAN: data-race in dev_queue_xmit_nit / packet_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c669c1136495a2e7c31f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6ebfad33161afacb3e1e59ed1c2feefef70f9f97 (packet: annotate data-races around ignore_outgoing)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n4003 (net/packet/af_packet.c:4003)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n2311 (net/socket.c:2311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n2334 (net/socket.c:2334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n2343 (net/socket.c:2343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n2340 (net/socket.c:2340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n2340 (net/socket.c:2340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n2248 (net/core/dev.c:2248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n3527 (net/core/dev.c:3527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n3547 (net/core/dev.c:3547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n4335 (net/core/dev.c:4335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n3091 (include/linux/netdevice.h:3091)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/send.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n108 (net/batman-adv/send.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/send.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n127 (net/batman-adv/send.c:127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/bat_iv_ogm.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n392 (net/batman-adv/bat_iv_ogm.c:392)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/bat_iv_ogm.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n420 (net/batman-adv/bat_iv_ogm.c:420)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/bat_iv_ogm.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n1700 (net/batman-adv/bat_iv_ogm.c:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n3254 (kernel/workqueue.c:3254)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n3335 (kernel/workqueue.c:3335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n3416 (kernel/workqueue.c:3416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=480e035fc4c714fb5536e64ab9db04fedc89e910#n243 (arch/x86/entry/entry_64.S:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=480e035fc4c714fb5536e64ab9db04fedc89e910 (480e035fc4c7)