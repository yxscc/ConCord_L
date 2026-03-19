# SYZBOT-e7b24c7fbe3a66b1 - Syzbot Bug Report

## Title
possible deadlock in kcm_sendpage

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e7b24c7fbe3a66b1949eeae09a6f8378b54115b9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=351050ecd6523374b370341cc29fe61e2201556b (kcm: do not attach PF_KCM sockets to avoid deadlock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1459 (include/net/sock.h:1459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/kcm/kcmsock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n774 (net/kcm/kcmsock.c:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1459 (include/net/sock.h:1459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/kcm/kcmsock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n910 (net/kcm/kcmsock.c:910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1459 (include/net/sock.h:1459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/kcm/kcmsock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n910 (net/kcm/kcmsock.c:910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1743 (kernel/locking/lockdep.c:1743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1787 (kernel/locking/lockdep.c:1787)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n2265 (kernel/locking/lockdep.c:2265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n3367 (kernel/locking/lockdep.c:3367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n3855 (kernel/locking/lockdep.c:3855)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n2762 (net/core/sock.c:2762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1459 (include/net/sock.h:1459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/kcm/kcmsock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n774 (net/kcm/kcmsock.c:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n3387 (net/socket.c:3387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/kcm/kcmsock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n646 (net/kcm/kcmsock.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/kcm/kcmsock.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1035 (net/kcm/kcmsock.c:1035)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n633 (net/socket.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n643 (net/socket.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n912 (net/socket.c:912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/fs.h?id=d081a16db80ef7a260fb178aa1199e01f7432625#n1743 (include/linux/fs.h:1743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n457 (fs/read_write.c:457)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n470 (fs/read_write.c:470)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n518 (fs/read_write.c:518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n565 (fs/read_write.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=d081a16db80ef7a260fb178aa1199e01f7432625#n557 (fs/read_write.c:557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d081a16db80ef7a260fb178aa1199e01f7432625 (d081a16db80e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9458bf6edfa820c6a4eea26bfd80ad05425aa58f (9458bf6edfa8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4cc5b44b29a9de9b3f841efedaa3f769066c63cc (4cc5b44b29a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4cc5b44b29a9de9b3f841efedaa3f769066c63cc (4cc5b44b29a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4cc5b44b29a9de9b3f841efedaa3f769066c63cc (4cc5b44b29a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8fd682072335e98b53823c89efa4d2460e79a3d5 (8fd682072335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=8fd682072335e98b53823c89efa4d2460e79a3d5 (8fd682072335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=acfb98b99647aa7dc7c111db52d5f4199d2b641f (acfb98b99647)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=acfb98b99647aa7dc7c111db52d5f4199d2b641f (acfb98b99647)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=acfb98b99647aa7dc7c111db52d5f4199d2b641f (acfb98b99647)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d081a16db80ef7a260fb178aa1199e01f7432625 (d081a16db80e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d081a16db80ef7a260fb178aa1199e01f7432625 (d081a16db80e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c8488a8ad7c284b1159973baf536ca58fba0ad36 (c8488a8ad7c2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c8488a8ad7c284b1159973baf536ca58fba0ad36 (c8488a8ad7c2)