# SYZBOT-c44ca5c9dd7dea10 - Syzbot Bug Report

## Title
KCSAN: data-race in udp_lib_setsockopt / udp_lib_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c44ca5c9dd7dea10158936fb31b64139548ccd0a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=882af43a0fc37e26d85fb0df0c9edd3bed928de4 (udplite: fix various data-races)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2779 (net/ipv4/udp.c:2779)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=f7757129e3dea336c407551c98f50057c22bb266#n3697 (net/core/sock.c:3697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2263 (net/socket.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2274 (net/socket.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f7757129e3dea336c407551c98f50057c22bb266#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f7757129e3dea336c407551c98f50057c22bb266#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2779 (net/ipv4/udp.c:2779)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=f7757129e3dea336c407551c98f50057c22bb266#n3697 (net/core/sock.c:3697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2263 (net/socket.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2274 (net/socket.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f7757129e3dea336c407551c98f50057c22bb266#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f7757129e3dea336c407551c98f50057c22bb266#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f7757129e3dea336c407551c98f50057c22bb266#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f7757129e3dea336c407551c98f50057c22bb266 (f7757129e3de)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f7757129e3dea336c407551c98f50057c22bb266 (f7757129e3de)