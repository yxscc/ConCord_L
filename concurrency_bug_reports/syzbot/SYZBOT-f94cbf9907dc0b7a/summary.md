# SYZBOT-f94cbf9907dc0b7a - Syzbot Bug Report

## Title
KCSAN: data-race in __ip_append_data / __ip_append_data

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f94cbf9907dc0b7ac2ee8f9fc3b7172495c2c175
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a1cdec57e03a1352e92fbbe7974039dda4efcec0 (net-timestamp: convert sk->sk_tskey to atomic_t)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n994 (net/ipv4/ip_output.c:994)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n1636 (net/ipv4/ip_output.c:1636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n1249 (net/ipv4/udp.c:1249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n819 (net/ipv4/af_inet.c:819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2467 (net/socket.c:2467)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2553 (net/socket.c:2553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2582 (net/socket.c:2582)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2579 (net/socket.c:2579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2579 (net/socket.c:2579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n994 (net/ipv4/ip_output.c:994)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n1636 (net/ipv4/ip_output.c:1636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n1249 (net/ipv4/udp.c:1249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n819 (net/ipv4/af_inet.c:819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2467 (net/socket.c:2467)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2553 (net/socket.c:2553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2582 (net/socket.c:2582)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2579 (net/socket.c:2579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n2579 (net/socket.c:2579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dcb85f85fa6f142aae1fe86f399d4503d49f2b60 (dcb85f85fa6f)