# SYZBOT-aa8c8ec2538929f1 - Syzbot Bug Report

## Title
KCSAN: data-race in sk_psock_drop / sk_psock_skb_ingress_enqueue

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=aa8c8ec2538929f18f2d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6648e613226e18897231ab5e42ffc29e63fa3365 (bpf, skmsg: Fix NULL pointer dereference in sk_psock_skb_ingress_enqueue)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1257 (net/core/skmsg.c:1257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n843 (net/core/skmsg.c:843)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skmsg.h?id=fe46a7dd189e25604716c03576d05ac8a5209743#n459 (include/linux/skmsg.h:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1648 (net/core/sock_map.c:1648)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1048 (net/unix/af_unix.c:1048)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n659 (net/socket.c:659)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1421 (net/socket.c:1421)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n422 (fs/file_table.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n507 (fs/file_table.c:507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1556 (fs/open.c:1556)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1541 (fs/open.c:1541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1541 (fs/open.c:1541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skmsg.h?id=fe46a7dd189e25604716c03576d05ac8a5209743#n464 (include/linux/skmsg.h:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n555 (net/core/skmsg.c:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n606 (net/core/skmsg.c:606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1008 (net/core/skmsg.c:1008)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1202 (net/core/skmsg.c:1202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2546 (net/unix/af_unix.c:2546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2682 (net/unix/af_unix.c:2682)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n1223 (net/core/skmsg.c:1223)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2339 (net/unix/af_unix.c:2339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n730 (net/socket.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2584 (net/socket.c:2584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2638 (net/socket.c:2638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2667 (net/socket.c:2667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2676 (net/socket.c:2676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fe46a7dd189e25604716c03576d05ac8a5209743#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fe46a7dd189e25604716c03576d05ac8a5209743 (fe46a7dd189e)