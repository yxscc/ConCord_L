# SYZBOT-7e6c930532b46ac2 - Syzbot Bug Report

## Title
KCSAN: data-race in packet_do_bind / packet_getname (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7e6c930532b46ac2a499073733f97acca40b3fe4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e032f7c9c7cefffcfb79b9fc16c53011d2d9d11f (net/packet: annotate accesses to po->ifindex)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n3191 (net/packet/af_packet.c:3191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n3255 (net/packet/af_packet.c:3255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1637 (net/socket.c:1637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1648 (net/socket.c:1648)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1646 (net/socket.c:1646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1646 (net/socket.c:1646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n3525 (net/packet/af_packet.c:3525)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1887 (net/socket.c:1887)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1902 (net/socket.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1899 (net/socket.c:1899)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1899 (net/socket.c:1899)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=009c9aa5be652675a06d5211e1640e02bbb1c33d (009c9aa5be65)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=88b06399c9c766c283e070b022b5ceafa4f63f19 (88b06399c9c7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2d743660786ec51f5c1fefd5782bbdee7b227db0 (2d743660786e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0f4498cef9f5cd18d7c6639a2a902ec1edc5be4e (0f4498cef9f5)