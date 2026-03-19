# SYZBOT-7c58fd570dde9e29 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in release_sock

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7c58fd570dde9e294c6805ee559e1f373913b081
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90d72256addff9e5f8ad645e8f632750dd1f8935 (gtp: fix bad unlock balance in gtp_encap_enable_socket)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2959 (net/core/sock.c:2959)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n72 (net/core/rtnetlink.c:72)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n5426 (net/core/rtnetlink.c:5426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/spinlock.h?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n343 (include/linux/spinlock.h:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2951 (net/core/sock.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n4008 (kernel/locking/lockdep.c:4008)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n3984 (kernel/locking/lockdep.c:3984)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n4242 (kernel/locking/lockdep.c:4242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n4503 (kernel/locking/lockdep.c:4503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n1496 (include/net/sock.h:1496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/tcp_output.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n885 (net/ipv4/tcp_output.c:885)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2959 (net/core/sock.c:2959)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/gtp.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n830 (drivers/net/gtp.c:830)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/gtp.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n852 (drivers/net/gtp.c:852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/gtp.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n666 (drivers/net/gtp.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n3310 (net/core/rtnetlink.c:3310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n3368 (net/core/rtnetlink.c:3368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n5429 (net/core/rtnetlink.c:5429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2477 (net/netlink/af_netlink.c:2477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n5447 (net/core/rtnetlink.c:5447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n1302 (net/netlink/af_netlink.c:1302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n1328 (net/netlink/af_netlink.c:1328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n1917 (net/netlink/af_netlink.c:1917)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n643 (net/socket.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n663 (net/socket.c:663)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2342 (net/socket.c:2342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2396 (net/socket.c:2396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2429 (net/socket.c:2429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2438 (net/socket.c:2438)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2436 (net/socket.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n2436 (net/socket.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1ece2fbe9b427d379455f18a874bcd3ab86a2419 (1ece2fbe9b42)