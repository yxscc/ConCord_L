# SYZBOT-c8504affd4fdd0c1 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in skb_ensure_writable

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c8504affd4fdd0c1b626
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=58990d1ff3f7896ee341030e9a7c2e4002570683 (bpf: reject passing modified ctx to helper functions)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/skbuff.h?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n2108 (include/linux/skbuff.h:2108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/skbuff.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n5118 (net/core/skbuff.c:5118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/skbuff.h?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n2108 (include/linux/skbuff.h:2108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/skbuff.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n5118 (net/core/skbuff.c:5118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1606 (net/core/filter.c:1606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1612 (net/core/filter.c:1612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1774 (net/core/filter.c:1774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1765 (net/core/filter.c:1765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b (bcece5dc40b9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=75d4e704fa8d2cf33ff295e5b441317603d7f9fd (75d4e704fa8d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=34ea38ca27991466a8fff849514b4181b42ae2eb (34ea38ca2799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=25c1013e0464340aeb090a11c6d0b154bc52afd7 (25c1013e0464)