# SYZBOT-0e4bddc579aeb72e - Syzbot Bug Report

## Title
KCSAN: data-race in xfrm_sk_policy_insert / xfrm_sk_policy_insert (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0e4bddc579aeb72ec19400cda288e89d72b2d71d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3e4bc23926b83c3c67e5f61ae8571602754131a6 (xfrm: fix a data-race in xfrm_gen_index())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n1385 (net/xfrm/xfrm_policy.c:1385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_policy.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2347 (net/xfrm/xfrm_policy.c:2347)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_state.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2639 (net/xfrm/xfrm_state.c:2639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n943 (net/ipv6/ipv6_sockglue.c:943)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n1012 (net/ipv6/ipv6_sockglue.c:1012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/raw.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n1054 (net/ipv6/raw.c:1054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n3697 (net/core/sock.c:3697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2263 (net/socket.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2274 (net/socket.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/xfrm/xfrm_state.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2639 (net/xfrm/xfrm_state.c:2639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n943 (net/ipv6/ipv6_sockglue.c:943)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n1012 (net/ipv6/ipv6_sockglue.c:1012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/raw.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n1054 (net/ipv6/raw.c:1054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n3697 (net/core/sock.c:3697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2263 (net/socket.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2274 (net/socket.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9106536c1aa37bcf60202ad93bb8b94bcd29f3f0 (9106536c1aa3)