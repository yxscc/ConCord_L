# SYZBOT-585fae98d901d5b8 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in skb_release_data

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=585fae98d901d5b81438ddff3ee7f9510562f104
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0bbd7dad34f81e5e724cb08252160a1796c388b2 (tun: make tun_build_skb() thread safe)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/skbuff.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n567 (net/core/skbuff.c:567)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n427 (mm/kasan/report.c:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/skbuff.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n567 (net/core/skbuff.c:567)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/skbuff.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n631 (net/core/skbuff.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/skbuff.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n645 (net/core/skbuff.c:645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/skbuff.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n663 (net/core/skbuff.c:663)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ip_fragment.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n474 (net/ipv4/ip_fragment.c:474)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ip_fragment.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n680 (net/ipv4/ip_fragment.c:680)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ip_input.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n253 (net/ipv4/ip_input.c:253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/net/dst.h?id=497247033eb19f49b7cbdfa68387351b8d34f923#n477 (include/net/dst.h:477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ip_input.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n397 (net/ipv4/ip_input.c:397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/netfilter.h?id=497247033eb19f49b7cbdfa68387351b8d34f923#n248 (include/linux/netfilter.h:248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ip_input.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n488 (net/ipv4/ip_input.c:488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n4418 (net/core/dev.c:4418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n4456 (net/core/dev.c:4456)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n4527 (net/core/dev.c:4527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n4551 (net/core/dev.c:4551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/tun.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n1221 (drivers/net/tun.c:1221)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/tun.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n1542 (drivers/net/tun.c:1542)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/tun.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n1568 (drivers/net/tun.c:1568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/fs.h?id=497247033eb19f49b7cbdfa68387351b8d34f923#n1742 (include/linux/fs.h:1742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n457 (fs/read_write.c:457)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n470 (fs/read_write.c:470)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n518 (fs/read_write.c:518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n565 (fs/read_write.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=497247033eb19f49b7cbdfa68387351b8d34f923#n557 (fs/read_write.c:557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)