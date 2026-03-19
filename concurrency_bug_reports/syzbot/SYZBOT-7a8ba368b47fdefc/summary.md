# SYZBOT-7a8ba368b47fdefc - Syzbot Bug Report

## Title
KASAN: use-after-free Read in path_lookupat

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7a8ba368b47fdefca61e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1da6c4d9140cb7c13e87667dc4e1488d6c8fc10f (bpf: fix use after free in bpf_evict_inode)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=a435393acafbf0ecff4deb3e3cb554b34f0d0664 (mlx5: move affinity hints assignments to generic code)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2269 (fs/namei.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2318 (fs/namei.c:2318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2269 (fs/namei.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2318 (fs/namei.c:2318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2348 (fs/namei.c:2348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2608 (fs/namei.c:2608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/namei.h?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n62 (include/linux/namei.h:62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n2980 (fs/namespace.c:2980)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3258 (fs/namespace.c:3258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3272 (fs/namespace.c:3272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3269 (fs/namespace.c:3269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3269 (fs/namespace.c:3269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3722 (mm/slab.c:3722)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3737 (mm/slab.c:3737)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/util.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n49 (mm/util.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/inode.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n356 (kernel/bpf/inode.c:356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4127 (fs/namei.c:4127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4154 (fs/namei.c:4154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4173 (fs/namei.c:4173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4171 (fs/namei.c:4171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4171 (fs/namei.c:4171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n3817 (mm/slab.c:3817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/inode.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n565 (kernel/bpf/inode.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/inode.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n558 (fs/inode.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/inode.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n1550 (fs/inode.c:1550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/inode.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n1576 (fs/inode.c:1576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4069 (fs/namei.c:4069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4110 (fs/namei.c:4110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4108 (fs/namei.c:4108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n4108 (fs/namei.c:4108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=442b8cea2477fa95c22f28ca982addb5bc6b0845#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=442b8cea2477fa95c22f28ca982addb5bc6b0845 (442b8cea2477)