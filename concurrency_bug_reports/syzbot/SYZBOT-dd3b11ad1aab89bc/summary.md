# SYZBOT-dd3b11ad1aab89bc - Syzbot Bug Report

## Title
KCSAN: data-race in lru_add_fn / skb_append_pagefrags

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=dd3b11ad1aab89bc0c93d360c257a8d8834a0533
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=228ebc41dfab5b5d34cd76835ddb0ca8ee12f513 (net: do not sense pfmemalloc status in skb_append_pagefrags())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/list.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n73 (include/linux/list.h:73)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/list.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n88 (include/linux/list.h:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm_inline.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n323 (include/linux/mm_inline.h:323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n228 (mm/swap.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n246 (mm/swap.c:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n669 (mm/swap.c:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n773 (mm/swap.c:773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap_state.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n311 (mm/swap_state.c:311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n59 (mm/mmu_gather.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n256 (mm/mmu_gather.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n263 (mm/mmu_gather.c:263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n363 (mm/mmu_gather.c:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n3098 (mm/mmap.c:3098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1185 (kernel/fork.c:1185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1207 (kernel/fork.c:1207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2518 (kernel/fork.c:2518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2671 (kernel/fork.c:2671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2812 (kernel/fork.c:2812)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2796 (kernel/fork.c:2796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2796 (kernel/fork.c:2796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1817 (include/linux/mm.h:1817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2432 (include/linux/skbuff.h:2432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2453 (include/linux/skbuff.h:2453)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n3974 (net/core/skbuff.c:3974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n2338 (net/unix/af_unix.c:2338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n3561 (net/socket.c:3561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1054 (net/socket.c:1054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n361 (fs/splice.c:361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n415 (fs/splice.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n559 (fs/splice.c:559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n594 (fs/splice.c:594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n743 (fs/splice.c:743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n764 (fs/splice.c:764)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n931 (fs/splice.c:931)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n886 (fs/splice.c:886)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n974 (fs/splice.c:974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1255 (fs/read_write.c:1255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1323 (fs/read_write.c:1323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1309 (fs/read_write.c:1309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n1309 (fs/read_write.c:1309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=440b7895c990a63869a9d55e5c2502dd501a124e#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=440b7895c990a63869a9d55e5c2502dd501a124e (440b7895c990)