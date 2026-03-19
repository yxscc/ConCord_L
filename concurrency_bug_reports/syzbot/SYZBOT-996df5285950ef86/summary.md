# SYZBOT-996df5285950ef86 - Syzbot Bug Report

## Title
KCSAN: data-race in inet_send_prepare / udp_lib_get_port (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=996df5285950ef8610ad78ee45d402ba99c95c13
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dcd01eeac14486b56a790f5cce9b823440ba5b34 (inet: annotate data race in inet_send_prepare() and inet_dgram_connect())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n308 (net/ipv4/udp.c:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n89 (net/ipv6/udp.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n183 (net/ipv4/af_inet.c:183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n578 (net/ipv4/af_inet.c:578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n1837 (net/socket.c:1837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n1854 (net/socket.c:1854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n1864 (net/socket.c:1864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n1861 (net/socket.c:1861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n1861 (net/socket.c:1861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n806 (net/ipv4/af_inet.c:806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n639 (net/ipv6/af_inet6.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2490 (net/socket.c:2490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2519 (net/socket.c:2519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9 (cd1245d75ce9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4c8684fe555e95100030bd330d0a2780ac27952e (4c8684fe555e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=decad3e1d1ed150588dd9d44beacf82295b9d5a5 (decad3e1d1ed)