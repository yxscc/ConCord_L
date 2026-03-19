# SYZBOT-d24f940f770afda8 - Syzbot Bug Report

## Title
KCSAN: data-race in fib_table_lookup / fib_table_lookup (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d24f940f770afda885cf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6e84fc395e90465f1418f582a9f7d53c87ab010e (ipv4: fib: Annotate access to struct fib_alias.fa_state.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_lookup.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n32 (net/ipv4/fib_lookup.h:32)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n1565 (net/ipv4/fib_trie.c:1565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip_fib.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n390 (include/net/ip_fib.h:390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2814 (net/ipv4/route.c:2814)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2705 (net/ipv4/route.c:2705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/route.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n169 (include/net/route.h:169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2932 (net/ipv4/route.c:2932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n1450 (net/ipv4/udp.c:1450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n859 (net/ipv4/af_inet.c:859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n727 (net/socket.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n742 (net/socket.c:742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2592 (net/socket.c:2592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2646 (net/socket.c:2646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2735 (net/socket.c:2735)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2762 (net/socket.c:2762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2759 (net/socket.c:2759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2759 (net/socket.c:2759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n308 (arch/x86/include/generated/asm/syscalls_64.h:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_lookup.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n31 (net/ipv4/fib_lookup.h:31)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n1565 (net/ipv4/fib_trie.c:1565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip_fib.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n390 (include/net/ip_fib.h:390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2814 (net/ipv4/route.c:2814)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2705 (net/ipv4/route.c:2705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/route.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n169 (include/net/route.h:169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2932 (net/ipv4/route.c:2932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n1450 (net/ipv4/udp.c:1450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n859 (net/ipv4/af_inet.c:859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n727 (net/socket.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n742 (net/socket.c:742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2592 (net/socket.c:2592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2646 (net/socket.c:2646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2735 (net/socket.c:2735)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2762 (net/socket.c:2762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2759 (net/socket.c:2759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n2759 (net/socket.c:2759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n308 (arch/x86/include/generated/asm/syscalls_64.h:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fcb70a56f4d81450114034b2c61f48ce7444a0e2 (fcb70a56f4d8)