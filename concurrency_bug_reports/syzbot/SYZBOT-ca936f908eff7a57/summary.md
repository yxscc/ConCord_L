# SYZBOT-ca936f908eff7a57 - Syzbot Bug Report

## Title
KCSAN: data-race in inet_dgram_connect / udp_lib_get_port (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=ca936f908eff7a5720cce6adc6b061f7fae5905b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dcd01eeac14486b56a790f5cce9b823440ba5b34 (inet: annotate data race in inet_send_prepare() and inet_dgram_connect())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n308 (net/ipv4/udp.c:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n89 (net/ipv6/udp.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n183 (net/ipv4/af_inet.c:183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n807 (net/ipv4/af_inet.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n639 (net/ipv6/af_inet6.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2490 (net/socket.c:2490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2519 (net/socket.c:2519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n578 (net/ipv4/af_inet.c:578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1837 (net/socket.c:1837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1854 (net/socket.c:1854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1864 (net/socket.c:1864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1861 (net/socket.c:1861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1861 (net/socket.c:1861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae (97e5bf604b7a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c4681547bcce777daf576925a966ffa824edd09d (c4681547bcce)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e359bce39d9085ab24eaa0bb0778bb5f6894144a (e359bce39d90)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9f4ad9e425a1d3b6a34617b8ea226d56a119a717 (9f4ad9e425a1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8db5efb83fa99e81c3f8dee92a6589b251f117f3 (8db5efb83fa9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=812da4d39463a060738008a46cfc9f775e4bfcf6 (812da4d39463)