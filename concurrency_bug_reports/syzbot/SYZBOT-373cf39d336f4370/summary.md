# SYZBOT-373cf39d336f4370 - Syzbot Bug Report

## Title
KCSAN: data-race in sk_stream_wait_connect / tcp_disconnect (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=373cf39d336f4370440ef27ff9e67ba9b45ea280
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d0ac89f6f9879fae316c155de77b5173b3e2c9c9 (net: deal with most data-races in sk_wait_event())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n911 (net/ipv4/af_inet.c:911)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2343 (net/socket.c:2343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2355 (net/socket.c:2355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2363 (net/socket.c:2363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2361 (net/socket.c:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2361 (net/socket.c:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/stream.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n75 (net/core/stream.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n1266 (net/ipv4/tcp.c:1266)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n1484 (net/ipv4/tcp.c:1484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n651 (net/ipv6/af_inet6.c:651)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2142 (net/socket.c:2142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2154 (net/socket.c:2154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2150 (net/socket.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n2150 (net/socket.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa318c48808c0aa73216bd94c54c4553d3663add#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aa318c48808c0aa73216bd94c54c4553d3663add (aa318c48808c)