# SYZBOT-cb2264a0f3b303a2 - Syzbot Bug Report

## Title
KCSAN: data-race in netlink_recvmsg / netlink_recvmsg (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=cb2264a0f3b303a24e4c4a88752d551e35bae757
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d5076fe4049cadef1f040eda4aaa001bb5424225 (netlink: do not reset transport header in netlink_recvmsg())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n1978 (net/netlink/af_netlink.c:1978)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n995 (net/socket.c:995)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n1013 (net/socket.c:1013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2169 (net/socket.c:2169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2187 (net/socket.c:2187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2183 (net/socket.c:2183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2183 (net/socket.c:2183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n1979 (net/netlink/af_netlink.c:1979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n995 (net/socket.c:995)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n1013 (net/socket.c:1013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2169 (net/socket.c:2169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2187 (net/socket.c:2187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2183 (net/socket.c:2183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n2183 (net/socket.c:2183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c757fc92a3f73734872c7793b97f06434773d65d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c757fc92a3f73734872c7793b97f06434773d65d (c757fc92a3f7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=eb037f16f7e843722db5f0275d84b3f738d5649d (eb037f16f7e8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=23758867219c8d84c8363316e6dd2f9fd7ae3049 (23758867219c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=46452d3786a82bd732ba73fb308ae5cbe4e1e591 (46452d3786a8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=80e78fcce86de0288793a0ef0f6acf37656ee4cf (80e78fcce86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7726d4c3e60bfe206738894267414a5f10510f1a (7726d4c3e60b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ff6992735ade75aae3e35d16b17da1008d753d28 (ff6992735ade)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9f09069cde34dcd86f5ecf3a3139fd752020812f (9f09069cde34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=34f4335c16a5f4bb7da6c8d2d5e780b6a163846a (34f4335c16a5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e1f700ebd6bea293abe3c7e2807b252018efde01 (e1f700ebd6be)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f022814633e1c600507b3a99691b4d624c2813f0 (f022814633e1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=14702b3b2438e2f2d07ae93b5d695c166e5c83d1 (14702b3b2438)