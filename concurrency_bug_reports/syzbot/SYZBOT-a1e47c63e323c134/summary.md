# SYZBOT-a1e47c63e323c134 - Syzbot Bug Report

## Title
KCSAN: data-race in udp_lib_setsockopt / udpv6_sendmsg

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a1e47c63e323c13447b5151695a982a631e319de
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=18a419bad63b7f68a1979e28459782518e7b6bbe (udp: annotate data races around unix_sk(sk)->gso_size)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=62fb9874f5da54fdb243003b386128037319b219#n2696 (net/ipv4/udp.c:2696)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=62fb9874f5da54fdb243003b386128037319b219#n1630 (net/ipv6/udp.c:1630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=62fb9874f5da54fdb243003b386128037319b219#n3265 (net/core/sock.c:3265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2104 (net/socket.c:2104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2115 (net/socket.c:2115)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2112 (net/socket.c:2112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2112 (net/socket.c:2112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=62fb9874f5da54fdb243003b386128037319b219#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=62fb9874f5da54fdb243003b386128037319b219#n1299 (net/ipv6/udp.c:1299)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=62fb9874f5da54fdb243003b386128037319b219#n642 (net/ipv6/af_inet6.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2337 (net/socket.c:2337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2391 (net/socket.c:2391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2477 (net/socket.c:2477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2506 (net/socket.c:2506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=62fb9874f5da54fdb243003b386128037319b219#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=62fb9874f5da54fdb243003b386128037319b219#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=62fb9874f5da54fdb243003b386128037319b219 (62fb9874f5da)