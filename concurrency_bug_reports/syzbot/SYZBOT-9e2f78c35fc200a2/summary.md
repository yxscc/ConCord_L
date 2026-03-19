# SYZBOT-9e2f78c35fc200a2 - Syzbot Bug Report

## Title
KCSAN: data-race in packet_setsockopt / packet_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=9e2f78c35fc200a21eef7c09fd4ffcf823e2deb4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e42e70ad6ae2ae511a6143d2e8da929366e58bd9 (af_packet: fix data-race in packet_setsockopt / packet_setsockopt)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n1791 (net/packet/af_packet.c:1791)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n3931 (net/packet/af_packet.c:3931)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2180 (net/socket.c:2180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2191 (net/socket.c:2191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n3935 (net/packet/af_packet.c:3935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2180 (net/socket.c:2180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2191 (net/socket.c:2191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f079ab01b5609fb0c9acc52c88168bf1eed82373#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f079ab01b5609fb0c9acc52c88168bf1eed82373 (f079ab01b560)