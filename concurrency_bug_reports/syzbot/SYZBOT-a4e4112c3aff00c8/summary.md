# SYZBOT-a4e4112c3aff00c8 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in sctp_association_free (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a4e4112c3aff00c8cfd8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0aee4c259849099cb07ead6cd7fff74e561d5225 (sctp: Fix double free in sctp_sendmsg_to_asoc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n332 (net/sctp/associola.c:332)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n433 (mm/kasan/report.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n332 (net/sctp/associola.c:332)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n2075 (net/sctp/socket.c:2075)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/af_inet.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n763 (net/ipv4/af_inet.c:763)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n629 (net/socket.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n639 (net/socket.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1748 (net/socket.c:1748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1716 (net/socket.c:1716)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n552 (mm/kasan/kasan.c:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n3607 (mm/slab.c:3607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n512 (include/linux/slab.h:512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n701 (include/linux/slab.h:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n308 (net/sctp/associola.c:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1705 (net/sctp/socket.c:1705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n2046 (net/sctp/socket.c:2046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/af_inet.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n763 (net/ipv4/af_inet.c:763)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n629 (net/socket.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n639 (net/socket.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1748 (net/socket.c:1748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1716 (net/socket.c:1716)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n520 (mm/kasan/kasan.c:520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n527 (mm/kasan/kasan.c:527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n3485 (mm/slab.c:3485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n3800 (mm/slab.c:3800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n434 (net/sctp/associola.c:434)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n883 (net/sctp/associola.c:883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n8179 (net/sctp/socket.c:8179)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1904 (net/sctp/socket.c:1904)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n2073 (net/sctp/socket.c:2073)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/af_inet.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n763 (net/ipv4/af_inet.c:763)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n629 (net/socket.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n639 (net/socket.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1748 (net/socket.c:1748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n1716 (net/socket.c:1716)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1 (fd372a7a9e5e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=fd372a7a9e5e9d8011a0222d10edd3523abcd3b1 (fd372a7a9e5e)