# SYZBOT-3d0b2441dbb71751 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in bpf_csum_update

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3d0b2441dbb71751615e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=58990d1ff3f7896ee341030e9a7c2e4002570683 (bpf: reject passing modified ctx to helper functions)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1907 (net/core/filter.c:1907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1901 (net/core/filter.c:1901)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1907 (net/core/filter.c:1907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/filter.c?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b#n1901 (net/core/filter.c:1901)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=bcece5dc40b9e00d0a9a91fc0acc9a825c23362b (bcece5dc40b9)