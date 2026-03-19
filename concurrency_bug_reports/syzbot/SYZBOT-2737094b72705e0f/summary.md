# SYZBOT-2737094b72705e0f - Syzbot Bug Report

## Title
KCSAN: data-race in __inet_hash_connect / inet_getname

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=2737094b72705e0fb1f2d100060e50925a2748f8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9dfc685e0262d4c5e44e13302f89841fa75173ca (inet: remove races in inet{6}_getname())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_hashtables.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n831 (net/ipv4/inet_hashtables.c:831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_hashtables.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n853 (net/ipv4/inet_hashtables.c:853)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_ipv4.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n275 (net/ipv4/tcp_ipv4.c:275)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n664 (net/ipv4/af_inet.c:664)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n728 (net/ipv4/af_inet.c:728)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1896 (net/socket.c:1896)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1913 (net/socket.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1923 (net/socket.c:1923)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1920 (net/socket.c:1920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1920 (net/socket.c:1920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n790 (net/ipv4/af_inet.c:790)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1946 (net/socket.c:1946)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1961 (net/socket.c:1961)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1958 (net/socket.c:1958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n1958 (net/socket.c:1958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=02d5e016800d082058b3d3b7c3ede136cdc6ddcb (02d5e016800d)