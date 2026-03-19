# SYZBOT-951dbb29355ebb16 - Syzbot Bug Report

## Title
KCSAN: data-race in fib_select_path / fib_select_path

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=951dbb29355ebb16cbc9f8e97a1a3bae7c9a2945
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=195374d893681da43a39796e53b30ac4f20400c4 (ipv4: fib: annotate races around nh->nh_saddr_genid and nh->nh_saddr)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n1334 (net/ipv4/fib_semantics.c:1334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n1354 (net/ipv4/fib_semantics.c:1354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2269 (net/ipv4/fib_semantics.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2810 (net/ipv4/route.c:2810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2644 (net/ipv4/route.c:2644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/route.h?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n134 (include/net/route.h:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2872 (net/ipv4/route.c:2872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n61 (drivers/net/wireguard/socket.c:61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n175 (drivers/net/wireguard/socket.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n200 (drivers/net/wireguard/socket.c:200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n40 (drivers/net/wireguard/send.c:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n51 (drivers/net/wireguard/send.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2630 (kernel/workqueue.c:2630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2703 (kernel/workqueue.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2784 (kernel/workqueue.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n1350 (net/ipv4/fib_semantics.c:1350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2269 (net/ipv4/fib_semantics.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2810 (net/ipv4/route.c:2810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2644 (net/ipv4/route.c:2644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/route.h?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n134 (include/net/route.h:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2872 (net/ipv4/route.c:2872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n61 (drivers/net/wireguard/socket.c:61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n175 (drivers/net/wireguard/socket.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n200 (drivers/net/wireguard/socket.c:200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n40 (drivers/net/wireguard/send.c:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n51 (drivers/net/wireguard/send.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2630 (kernel/workqueue.c:2630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2703 (kernel/workqueue.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n2784 (kernel/workqueue.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cbf3a2cb156a2c911d8f38d8247814b4c07f49a2 (cbf3a2cb156a)