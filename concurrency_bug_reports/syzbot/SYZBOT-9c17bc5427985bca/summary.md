# SYZBOT-9c17bc5427985bca - Syzbot Bug Report

## Title
KCSAN: data-race in kcm_rcv_strparser / kcm_rfree (7)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=9c17bc5427985bcab2531e895b66087a16358fa9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0c745b5141a45a076f1cb9772a399f7ebcb0948a (kcm: annotate data-races around kcm->rx_wait)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n283 (net/kcm/kcmsock.c:283)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n363 (net/kcm/kcmsock.c:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n301 (net/strparser/strparser.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n335 (net/strparser/strparser.c:335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n1703 (net/ipv4/tcp.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n358 (net/strparser/strparser.c:358)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n406 (net/strparser/strparser.c:406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n415 (net/strparser/strparser.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n306 (arch/x86/entry/entry_64.S:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n181 (net/kcm/kcmsock.c:181)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n841 (net/core/skbuff.c:841)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n852 (net/core/skbuff.c:852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n868 (net/core/skbuff.c:868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n891 (net/core/skbuff.c:891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n1216 (include/linux/skbuff.h:1216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n1161 (net/kcm/kcmsock.c:1161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2743 (net/socket.c:2743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2837 (net/socket.c:2837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2916 (net/socket.c:2916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2939 (net/socket.c:2939)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2932 (net/socket.c:2932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n2932 (net/socket.c:2932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bb1a1146467ad812bb65440696df0782e2bc63c8#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bb1a1146467ad812bb65440696df0782e2bc63c8 (bb1a1146467a)