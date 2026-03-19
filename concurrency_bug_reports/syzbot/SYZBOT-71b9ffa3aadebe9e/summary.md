# SYZBOT-71b9ffa3aadebe9e - Syzbot Bug Report

## Title
KCSAN: data-race in skb_queue_tail / unix_dgram_poll (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=71b9ffa3aadebe9e64a01cdb11d94f8940ec05f3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=04f08eb44b5011493d77b602fdec29ff0f5c6cd5 (net/af_unix: fix a data-race in unix_dgram_poll)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n1943 (include/linux/skbuff.h:1943)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2048 (include/linux/skbuff.h:2048)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2081 (include/linux/skbuff.h:2081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n3310 (net/core/skbuff.c:3310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n1902 (net/unix/af_unix.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n704 (net/socket.c:704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2409 (net/socket.c:2409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2463 (net/socket.c:2463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2492 (net/socket.c:2492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2501 (net/socket.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2499 (net/socket.c:2499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2499 (net/socket.c:2499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n1874 (include/linux/skbuff.h:1874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n195 (net/unix/af_unix.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n3076 (net/unix/af_unix.c:3076)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n1302 (net/socket.c:1302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/poll.h?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n90 (include/linux/poll.h:90)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n846 (fs/eventpoll.c:846)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n1685 (fs/eventpoll.c:1685)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n1799 (fs/eventpoll.c:1799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2227 (fs/eventpoll.c:2227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2239 (fs/eventpoll.c:2239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2234 (fs/eventpoll.c:2234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/eventpoll.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n2234 (fs/eventpoll.c:2234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c605c39677b9842b0566013e0cf30bc13e90bdbc#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c605c39677b9842b0566013e0cf30bc13e90bdbc (c605c39677b9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8596e589b787732c8346f0482919e83cc9362db1 (8596e589b787)