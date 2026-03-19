# SYZBOT-fb731ca573367b7f - Syzbot Bug Report

## Title
KASAN: use-after-free Read in link_path_walk

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=fb731ca573367b7f6564
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1da6c4d9140cb7c13e87667dc4e1488d6c8fc10f (bpf: fix use after free in bpf_evict_inode)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0f98621bef5d2b7ad41f6595899660af344f5016 (bpf, inode: add support for symlinks and fix mtime/ctime)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/dborkman/bpf.git/commit/?id=e9879de3cd712b7982be6f310f0fcbdfa97c254d (git://git.kernel.org/pub/scm/linux/kernel/git/dborkman/bpf.git bpf-fs-fix)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2091 (fs/namei.c:2091)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2091 (fs/namei.c:2091)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2269 (fs/namei.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2317 (fs/namei.c:2317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2348 (fs/namei.c:2348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2608 (fs/namei.c:2608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/namei.h?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n62 (include/linux/namei.h:62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n2741 (fs/namespace.c:2741)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3017 (fs/namespace.c:3017)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3031 (fs/namespace.c:3031)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3028 (fs/namespace.c:3028)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3028 (fs/namespace.c:3028)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3722 (mm/slab.c:3722)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3737 (mm/slab.c:3737)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n49 (mm/util.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/inode.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n356 (kernel/bpf/inode.c:356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4127 (fs/namei.c:4127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4154 (fs/namei.c:4154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4173 (fs/namei.c:4173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4171 (fs/namei.c:4171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4171 (fs/namei.c:4171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n3817 (mm/slab.c:3817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/inode.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n565 (kernel/bpf/inode.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n558 (fs/inode.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n1550 (fs/inode.c:1550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n1576 (fs/inode.c:1576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4069 (fs/namei.c:4069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4110 (fs/namei.c:4110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4108 (fs/namei.c:4108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n4108 (fs/namei.c:4108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6 (f5d582777bcb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ef78e5ec9214376c5cb989f5da70b02d0c117b66 (ef78e5ec9214)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ca40dc225d19ae84fadffa2b289fb7aacebc52fc (ca40dc225d19)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f5d582777bcb1c7ff19a5a2343f66ea01de401c6 (f5d582777bcb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ef78e5ec9214376c5cb989f5da70b02d0c117b66 (ef78e5ec9214)