# SYZBOT-52e3dbded1f71729 - Syzbot Bug Report

## Title
KCSAN: data-race in kcm_rfree / unreserve_rx_kcm (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=52e3dbded1f7172968227fb150e7798e3b04eefc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=15e4dabda11b0fa31d510a915d1a580f47dfc92e (kcm: annotate data-races around kcm->rx_psock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n313 (net/kcm/kcmsock.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n373 (net/kcm/kcmsock.c:373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n301 (net/strparser/strparser.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n335 (net/strparser/strparser.c:335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1703 (net/ipv4/tcp.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n358 (net/strparser/strparser.c:358)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n406 (net/strparser/strparser.c:406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/strparser/strparser.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n415 (net/strparser/strparser.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=440b7895c990a63869a9d55e5c2502dd501a124e#n306 (arch/x86/entry/entry_64.S:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n181 (net/kcm/kcmsock.c:181)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n841 (net/core/skbuff.c:841)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n852 (net/core/skbuff.c:852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n868 (net/core/skbuff.c:868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n891 (net/core/skbuff.c:891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1216 (include/linux/skbuff.h:1216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/kcm/kcmsock.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1161 (net/kcm/kcmsock.c:1161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2743 (net/socket.c:2743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2837 (net/socket.c:2837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2916 (net/socket.c:2916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2939 (net/socket.c:2939)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2932 (net/socket.c:2932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2932 (net/socket.c:2932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=440b7895c990a63869a9d55e5c2502dd501a124e (440b7895c990)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aae703b02f92bde9264366c545e87cec451de471 (aae703b02f92)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aae703b02f92bde9264366c545e87cec451de471 (aae703b02f92)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=19d17ab7c68b62180e0537f92400a6f798019775 (19d17ab7c68b)