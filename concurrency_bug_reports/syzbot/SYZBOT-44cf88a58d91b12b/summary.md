# SYZBOT-44cf88a58d91b12b - Syzbot Bug Report

## Title
KCSAN: data-race in __ip4_datagram_connect / raw_bind (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=44cf88a58d91b12b57090f4e229500a677fc70f8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=153a0d187e767c68733b8e9f46218eb1f41ab902 (ipv4: raw: lock the socket in raw_bind())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/raw.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n739 (net/ipv4/raw.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n443 (net/ipv4/af_inet.c:443)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1697 (net/socket.c:1697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1708 (net/socket.c:1708)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1706 (net/socket.c:1706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1706 (net/socket.c:1706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/datagram.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n39 (net/ipv4/datagram.c:39)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/datagram.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n89 (net/ipv4/datagram.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n576 (net/ipv4/af_inet.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1900 (net/socket.c:1900)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1917 (net/socket.c:1917)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1927 (net/socket.c:1927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1924 (net/socket.c:1924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1924 (net/socket.c:1924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0 (dd81e1c7d5fb)