# SYZBOT-c44661be258661b5 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in tcp_disconnect

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c44661be258661b54d2b77ea844570252ba203f0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=13a9499e833387fcc7a53915bbe5cddf3c336b59 (mptcp: fix locking in mptcp_disconnect())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=76e2a55d16259b51116767b28b19d759bff43f72 (mptcp: better msk-level shutdown.)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/sock.h?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n1974 (include/net/sock.h:1974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/sock.h?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n1594 (include/net/sock.h:1594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/af_inet.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n871 (net/ipv4/af_inet.c:871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/sock.h?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n1974 (include/net/sock.h:1974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/sock.h?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n1994 (include/net/sock.h:1994)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/tcp.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2963 (net/ipv4/tcp.c:2963)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/mptcp/protocol.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2650 (net/mptcp/protocol.c:2650)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/af_inet.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n901 (net/ipv4/af_inet.c:901)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2184 (net/socket.c:2184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2178 (net/socket.c:2178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2196 (net/socket.c:2196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2204 (net/socket.c:2204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2202 (net/socket.c:2202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n2202 (net/socket.c:2202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=5b55299eed78538cc4746e50ee97103a1643249c (5b55299eed78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=5b55299eed78538cc4746e50ee97103a1643249c (5b55299eed78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=5b55299eed78538cc4746e50ee97103a1643249c (5b55299eed78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a95d25dd7b94a5ba18246da09b4218f132fed60e (a95d25dd7b94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a95d25dd7b94a5ba18246da09b4218f132fed60e (a95d25dd7b94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a95d25dd7b94a5ba18246da09b4218f132fed60e (a95d25dd7b94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a95d25dd7b94a5ba18246da09b4218f132fed60e (a95d25dd7b94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=c8a8ead01736419a14c3106e1f26a79d74fc84c7 (c8a8ead01736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=9152a993930d53e94f4857d79681152b9b58636b (9152a993930d)