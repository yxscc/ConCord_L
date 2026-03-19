# SYZBOT-99f20222fc5018d2 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_mcast_xmit

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=99f20222fc5018d2b97a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3c6306d44082ef007a258ae1b86ea58e6974ee3f (tipc: check group dests after tipc_wait_for_cond())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/bcast.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n305 (net/tipc/bcast.c:305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/report.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/report.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/report.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/report.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/bcast.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n305 (net/tipc/bcast.c:305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1054 (net/tipc/socket.c:1054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1310 (net/tipc/socket.c:1310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1275 (net/tipc/socket.c:1275)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n621 (net/socket.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n631 (net/socket.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2116 (net/socket.c:2116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2211 (net/socket.c:2211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2240 (net/socket.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2237 (net/socket.c:2237)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2237 (net/socket.c:2237)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/slab.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/slab.h?id=369a094d500fb4962071f2a91793f66cdfef00aa#n546 (include/linux/slab.h:546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/slab.h?id=369a094d500fb4962071f2a91793f66cdfef00aa#n741 (include/linux/slab.h:741)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/group.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n171 (net/tipc/group.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2836 (net/tipc/socket.c:2836)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2951 (net/tipc/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1902 (net/socket.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1913 (net/socket.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/kasan/kasan.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/slab.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/mm/slab.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n3817 (mm/slab.c:3817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/group.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n227 (net/tipc/group.c:227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2870 (net/tipc/socket.c:2870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/tipc/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n2954 (net/tipc/socket.c:2954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1902 (net/socket.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1913 (net/socket.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=369a094d500fb4962071f2a91793f66cdfef00aa#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=369a094d500fb4962071f2a91793f66cdfef00aa (369a094d500f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=8203e2d844d34af247a151d8ebd68553a6e91785 (8203e2d844d3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6648e120dd1a7a1d6eedea1b7dbe21108a189947 (6648e120dd1a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6648e120dd1a7a1d6eedea1b7dbe21108a189947 (6648e120dd1a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=369a094d500fb4962071f2a91793f66cdfef00aa (369a094d500f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=369a094d500fb4962071f2a91793f66cdfef00aa (369a094d500f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=8203e2d844d34af247a151d8ebd68553a6e91785 (8203e2d844d3)