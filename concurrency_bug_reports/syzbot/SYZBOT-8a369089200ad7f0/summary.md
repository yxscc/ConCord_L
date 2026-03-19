# SYZBOT-8a369089200ad7f0 - Syzbot Bug Report

## Title
KCSAN: data-race in lru_add_fn / tcp_build_frag

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=8a369089200ad7f0904ee9ba541aca89fe3c5af4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=84ce071e38a6e25ea3ea91188e5482ac1f17b3af (net: introduce __skb_fill_page_desc_noacc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/list.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n73 (include/linux/list.h:73)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/list.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n88 (include/linux/list.h:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm_inline.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n105 (include/linux/mm_inline.h:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n228 (mm/swap.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n246 (mm/swap.c:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n263 (mm/swap.c:263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n490 (mm/swap.c:490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n948 (mm/filemap.c:948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1981 (mm/filemap.c:1981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/folio-compat.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n104 (mm/folio-compat.c:104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/folio-compat.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n116 (mm/folio-compat.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n2988 (fs/ext4/inode.c:2988)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n3738 (mm/filemap.c:3738)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n270 (fs/ext4/file.c:270)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n2187 (include/linux/fs.h:2187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n578 (fs/read_write.c:578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n631 (fs/read_write.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n643 (fs/read_write.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n640 (fs/read_write.c:640)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n640 (fs/read_write.c:640)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1747 (include/linux/mm.h:1747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n2422 (include/linux/skbuff.h:2422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=0066f1b0e27556381402db3ff31f85d2a2265858#n2443 (include/linux/skbuff.h:2443)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1018 (net/ipv4/tcp.c:1018)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1075 (net/ipv4/tcp.c:1075)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1140 (net/ipv4/tcp.c:1140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1150 (net/ipv4/tcp.c:1150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n833 (net/ipv4/af_inet.c:833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n3561 (net/socket.c:3561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1054 (net/socket.c:1054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n361 (fs/splice.c:361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n415 (fs/splice.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n559 (fs/splice.c:559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n594 (fs/splice.c:594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n743 (fs/splice.c:743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n764 (fs/splice.c:764)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n931 (fs/splice.c:931)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n886 (fs/splice.c:886)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n974 (fs/splice.c:974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1249 (fs/read_write.c:1249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1317 (fs/read_write.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1303 (fs/read_write.c:1303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n1303 (fs/read_write.c:1303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0066f1b0e27556381402db3ff31f85d2a2265858#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0066f1b0e27556381402db3ff31f85d2a2265858 (0066f1b0e275)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e022620b5d056e822e42eb9bc0f24fcb97389d86 (e022620b5d05)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e022620b5d056e822e42eb9bc0f24fcb97389d86 (e022620b5d05)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=274a2eebf80c60246f9edd6ef8e9a095ad121264 (274a2eebf80c)