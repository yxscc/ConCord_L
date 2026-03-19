# SYZBOT-e156a232c04f5624 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in packet_getsockopt (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e156a232c04f562480a0394f4f06372e1fe4061d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=509c7a1ecc8601f94ffba8a00889fefb239c00c6 (packet: avoid panic in packet_getsockopt())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/compiler.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n276 (include/linux/compiler.h:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n21 (arch/x86/include/asm/atomic64_64.h:21)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n44 (include/asm-generic/atomic-long.h:44)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3934 (net/packet/af_packet.c:3934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/compiler.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n276 (include/linux/compiler.h:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n21 (arch/x86/include/asm/atomic64_64.h:21)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n44 (include/asm-generic/atomic-long.h:44)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3934 (net/packet/af_packet.c:3934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1883 (net/socket.c:1883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1865 (net/socket.c:1865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/stacktrace.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n59 (arch/x86/kernel/stacktrace.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3627 (mm/slab.c:3627)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n493 (include/linux/slab.h:493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=ce43f4fd6f103681c7485c2b1967179647e73555#n666 (include/linux/slab.h:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1694 (net/packet/af_packet.c:1694)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3805 (net/packet/af_packet.c:3805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1852 (net/socket.c:1852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1831 (net/socket.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/stacktrace.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n59 (arch/x86/kernel/stacktrace.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3503 (mm/slab.c:3503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3820 (mm/slab.c:3820)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1772 (net/packet/af_packet.c:1772)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n3805 (net/packet/af_packet.c:3805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1852 (net/socket.c:1852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ce43f4fd6f103681c7485c2b1967179647e73555#n1831 (net/socket.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ce43f4fd6f103681c7485c2b1967179647e73555 (ce43f4fd6f10)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3e0cc09a3a2c40ec1ffb6b4e12da86e98feccb11 (3e0cc09a3a2c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=36ef71cae353f88fd6e095e2aaa3e5953af1685d (36ef71cae353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=36ef71cae353f88fd6e095e2aaa3e5953af1685d (36ef71cae353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=36ef71cae353f88fd6e095e2aaa3e5953af1685d (36ef71cae353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=36ef71cae353f88fd6e095e2aaa3e5953af1685d (36ef71cae353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=36ef71cae353f88fd6e095e2aaa3e5953af1685d (36ef71cae353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a7dd40274d75326ca868479c62090b1198a357ad (a7dd40274d75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ce43f4fd6f103681c7485c2b1967179647e73555 (ce43f4fd6f10)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3e0cc09a3a2c40ec1ffb6b4e12da86e98feccb11 (3e0cc09a3a2c)