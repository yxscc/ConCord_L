# SYZBOT-ebc945fdb4acd72c - Syzbot Bug Report

## Title
KCSAN: data-race in rxrpc_send_data / rxrpc_set_call_completion

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=ebc945fdb4acd72cba78
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2b5fdc0f5caa505afe34d608e2eefadadf2ee67a (rxrpc: Fix potential data race in rxrpc_wait_to_be_connected())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_state.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n22 (net/rxrpc/call_state.c:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/output.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n479 (net/rxrpc/output.c:479)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/output.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n714 (net/rxrpc/output.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_event.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n326 (net/rxrpc/call_event.c:326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_event.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n350 (net/rxrpc/call_event.c:350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_event.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n464 (net/rxrpc/call_event.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/io_thread.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n461 (net/rxrpc/io_thread.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=148341f0a2f53b5e8808d093333d85170586a15d#n308 (arch/x86/entry/entry_64.S:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/sendmsg.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n296 (net/rxrpc/sendmsg.c:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/sendmsg.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n726 (net/rxrpc/sendmsg.c:726)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/af_rxrpc.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n565 (net/rxrpc/af_rxrpc.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n2501 (net/socket.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n2555 (net/socket.c:2555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n2641 (net/socket.c:2641)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n2670 (net/socket.c:2670)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n2667 (net/socket.c:2667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n2667 (net/socket.c:2667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=148341f0a2f53b5e8808d093333d85170586a15d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=148341f0a2f53b5e8808d093333d85170586a15d (148341f0a2f5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3a93e40326c8f470e71d20b4c42d36767450f38f (3a93e40326c8)