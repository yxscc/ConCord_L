# SYZBOT-a2215ab5e92b3bb1 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in array_map_update_elem

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a2215ab5e92b3bb1c95f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bbeb6e4323dad9b5e0ee9f60c223dd532e2403b1 (bpf, array: fix overflow in max_entries and undefined behavior in index_mask)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/string.h?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n344 (include/linux/string.h:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/arraymap.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n249 (kernel/bpf/arraymap.c:249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n260 (mm/kasan/kasan.c:260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n267 (mm/kasan/kasan.c:267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n303 (mm/kasan/kasan.c:303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/string.h?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n344 (include/linux/string.h:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/arraymap.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n249 (kernel/bpf/arraymap.c:249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/syscall.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n687 (kernel/bpf/syscall.c:687)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/syscall.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n1811 (kernel/bpf/syscall.c:1811)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/bpf/syscall.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n1782 (kernel/bpf/syscall.c:1782)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n552 (mm/kasan/kasan.c:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n489 (mm/kasan/kasan.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n3541 (mm/slab.c:3541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n138 (fs/namei.c:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n2587 (fs/namei.c:2587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/namei.h?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n57 (include/linux/namei.h:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n384 (fs/open.c:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n353 (fs/open.c:353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n431 (fs/open.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n429 (fs/open.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n520 (mm/kasan/kasan.c:520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n527 (mm/kasan/kasan.c:527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n3485 (mm/slab.c:3485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n3743 (mm/slab.c:3743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n258 (fs/namei.c:258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n2342 (fs/namei.c:2342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n2587 (fs/namei.c:2587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/namei.h?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n57 (include/linux/namei.h:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n384 (fs/open.c:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n353 (fs/open.c:353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n431 (fs/open.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e#n429 (fs/open.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e (8418f8876404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=41aa5e5d712ba3a5f4fac0bbd6d976d70f9aed06 (41aa5e5d712b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c92a9a461dff6140c539c61e457aa97df29517d6 (c92a9a461dff)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c92a9a461dff6140c539c61e457aa97df29517d6 (c92a9a461dff)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1988c7957881a83111599273d3f335dd57a70a3e (1988c7957881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=6bd39bc3da0f4a301fae69c4a32db2768f5118be (6bd39bc3da0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=6bd39bc3da0f4a301fae69c4a32db2768f5118be (6bd39bc3da0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=6bd39bc3da0f4a301fae69c4a32db2768f5118be (6bd39bc3da0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=6bd39bc3da0f4a301fae69c4a32db2768f5118be (6bd39bc3da0f)