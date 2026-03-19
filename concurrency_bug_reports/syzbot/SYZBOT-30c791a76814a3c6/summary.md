# SYZBOT-30c791a76814a3c6 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tls_wait_data

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=30c791a76814a3c6c9f9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5d92e631b8be8965a90c144320f06e096081a551 (net/tls: partially revert fix transition through disconnect with close)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_sw.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n1261 (net/tls/tls_sw.c:1261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n482 (mm/kasan/report.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n610 (mm/kasan/common.c:610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic_report.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n132 (mm/kasan/generic_report.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_sw.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n1261 (net/tls/tls_sw.c:1261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_sw.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n1730 (net/tls/tls_sw.c:1730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/af_inet.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n838 (net/ipv4/af_inet.c:838)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n871 (net/socket.c:871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2480 (net/socket.c:2480)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2601 (net/socket.c:2601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2680 (net/socket.c:2680)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2703 (net/socket.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2696 (net/socket.c:2696)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2696 (net/socket.c:2696)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n69 (mm/kasan/common.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n77 (mm/kasan/common.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n486 (mm/kasan/common.c:486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n459 (mm/kasan/common.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n500 (mm/kasan/common.c:500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n3550 (mm/slab.c:3550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n552 (include/linux/slab.h:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n686 (include/linux/slab.h:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_sw.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2243 (net/tls/tls_sw.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_main.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n594 (net/tls/tls_main.c:594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_main.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n630 (net/tls/tls_main.c:630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_main.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n649 (net/tls/tls_main.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/sock.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n3130 (net/core/sock.c:3130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2084 (net/socket.c:2084)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2100 (net/socket.c:2100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2097 (net/socket.c:2097)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2097 (net/socket.c:2097)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n69 (mm/kasan/common.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n77 (mm/kasan/common.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n448 (mm/kasan/common.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n456 (mm/kasan/common.c:456)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n3425 (mm/slab.c:3425)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_sw.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2145 (net/tls/tls_sw.c:2145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/tls/tls_main.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n279 (net/tls/tls_main.c:279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n255 (kernel/kthread.c:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=7b4980e0bcf46f797e8ba6ca38e15418df253647#n352 (arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7b4980e0bcf46f797e8ba6ca38e15418df253647 (7b4980e0bcf4)