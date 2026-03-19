# SYZBOT-2422c9e35796659d - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in rt6_check_expired

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2422c9e35796659d2273
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c3c14da0288de79ccef2c2380cf5737077fa64ed (net/ipv6: add rcu locking to ip6_negative_advice)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/route.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n410 (net/ipv6/route.c:410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1469 (include/net/sock.h:1469)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n717 (net/core/sock.c:717)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n4592 (kernel/locking/lockdep.c:4592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/route.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n410 (net/ipv6/route.c:410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/route.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n2204 (net/ipv6/route.c:2204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1786 (include/net/sock.h:1786)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1051 (net/core/sock.c:1051)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1899 (net/socket.c:1899)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1914 (net/socket.c:1914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1911 (net/socket.c:1911)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n1911 (net/socket.c:1911)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=a56e6bcd34b55182159d16fcf6d6105578dfa192#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=a56e6bcd34b55182159d16fcf6d6105578dfa192 (a56e6bcd34b5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=e0ada51db907ed2db5d46ad7ff86a8b5df68e59b (e0ada51db907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=0638eb573cde5888c0886c7f35da604e5db209a6 (0638eb573cde)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=0638eb573cde5888c0886c7f35da604e5db209a6 (0638eb573cde)