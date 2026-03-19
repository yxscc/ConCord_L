# SYZBOT-a442480cb3e34336 - Syzbot Bug Report

## Title
KCSAN: data-race in __ip4_datagram_connect / __ip_make_skb (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a442480cb3e3433613bd7566b8efff5429552885
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f866fbc842de5976e41ba874b76ce31710b634b5 (ipv4: fix data-races around inet->inet_id)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/datagram.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n76 (net/ipv4/datagram.c:76)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/datagram.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n90 (net/ipv4/datagram.c:90)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n580 (net/ipv4/af_inet.c:580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n1992 (net/socket.c:1992)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n2009 (net/socket.c:2009)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n2019 (net/socket.c:2019)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n2016 (net/socket.c:2016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n2016 (net/socket.c:2016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip.h?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n541 (include/net/ip.h:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip.h?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n556 (include/net/ip.h:556)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n1437 (net/ipv4/ip_output.c:1437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n1551 (net/ipv4/ip_output.c:1551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n1256 (net/ipv4/udp.c:1256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n830 (net/ipv4/af_inet.c:830)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n748 (net/socket.c:748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n1129 (net/socket.c:1129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n1871 (include/linux/fs.h:1871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n649 (fs/read_write.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=18b44bc5a67275641fb26f2c54ba7eef80ac5950 (18b44bc5a672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3f01e9fed8454dcd89727016c3e5b2fbb8f8e50c (3f01e9fed845)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1639fae5132bc8a904af28d97cea0bedb3af802e (1639fae5132b)