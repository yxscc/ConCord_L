# SYZBOT-d41c51e767d847d3 - Syzbot Bug Report

## Title
KCSAN: data-race in packet_do_bind / packet_sendmsg (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=d41c51e767d847d3053971b174ae6e2903bf93a6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c7d2ef5dd4b03ed0ee1d13bc0c55f9cf62d49bd6 (net/packet: annotate accesses to po->bind)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n3181 (net/packet/af_packet.c:3181)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n3255 (net/packet/af_packet.c:3255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n1637 (net/socket.c:1637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n1648 (net/socket.c:1648)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n1646 (net/socket.c:1646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n1646 (net/socket.c:1646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2899 (net/packet/af_packet.c:2899)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n3040 (net/packet/af_packet.c:3040)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2433 (net/socket.c:2433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2442 (net/socket.c:2442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2440 (net/socket.c:2440)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n2440 (net/socket.c:2440)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=324c92e5e0ee0e993bdb106fac407846ed677f6b#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=324c92e5e0ee0e993bdb106fac407846ed677f6b (324c92e5e0ee)