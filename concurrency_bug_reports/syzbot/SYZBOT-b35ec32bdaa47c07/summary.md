# SYZBOT-b35ec32bdaa47c07 - Syzbot Bug Report

## Title
KCSAN: data-race in do_recvmmsg / do_recvmmsg (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b35ec32bdaa47c0784311360176a48eadaec0599
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e05a5f510f26607616fecdd4ac136310c8bea56b (net: annotate sk->sk_err write from do_recvmmsg())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2912 (net/socket.c:2912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2935 (net/socket.c:2935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2958 (net/socket.c:2958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2912 (net/socket.c:2912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2935 (net/socket.c:2935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2958 (net/socket.c:2958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0bcc4025550403ae28d2984bddacafbca0a2f112#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0bcc4025550403ae28d2984bddacafbca0a2f112 (0bcc40255504)