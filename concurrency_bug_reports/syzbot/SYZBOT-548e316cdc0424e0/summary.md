# SYZBOT-548e316cdc0424e0 - Syzbot Bug Report

## Title
KCSAN: data-race in __ip4_datagram_connect / skb_set_owner_w (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=548e316cdc0424e07eb86a0177f3a7622dfbdd98
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b71eaed8c04f72a919a9c44e83e4ee254e69e7f3 (inet: annotate date races around sk->sk_txhash)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=5ff2756afde08b266fbb673849899fec694f39f1#n1937 (include/net/sock.h:1937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/datagram.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n75 (net/ipv4/datagram.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/datagram.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n189 (net/ipv6/datagram.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/datagram.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n272 (net/ipv6/datagram.c:272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n580 (net/ipv4/af_inet.c:580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1837 (net/socket.c:1837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1854 (net/socket.c:1854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1864 (net/socket.c:1864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1861 (net/socket.c:1861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1861 (net/socket.c:1861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=5ff2756afde08b266fbb673849899fec694f39f1#n2211 (include/net/sock.h:2211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2101 (net/core/sock.c:2101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2359 (net/core/sock.c:2359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2373 (net/core/sock.c:2373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1621 (net/ipv6/ip6_output.c:1621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1983 (net/ipv6/ip6_output.c:1983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n1527 (net/ipv6/udp.c:1527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n642 (net/ipv6/af_inet6.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2490 (net/socket.c:2490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2519 (net/socket.c:2519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5ff2756afde08b266fbb673849899fec694f39f1#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5ff2756afde08b266fbb673849899fec694f39f1 (5ff2756afde0)