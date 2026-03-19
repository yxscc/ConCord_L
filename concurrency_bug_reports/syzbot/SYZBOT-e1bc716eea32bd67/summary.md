# SYZBOT-e1bc716eea32bd67 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_send_group_bcast

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e1bc716eea32bd67d0cedfcfda72362454782c57
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e233df01576bba9f5bafacccd571353b72152bd5 (tipc: fix a dangling pointer)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1021 (net/tipc/socket.c:1021)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n427 (mm/kasan/report.c:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1021 (net/tipc/socket.c:1021)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1284 (net/tipc/socket.c:1284)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1249 (net/tipc/socket.c:1249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n633 (net/socket.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n643 (net/socket.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n912 (net/socket.c:912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/fs.h?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1770 (include/linux/fs.h:1770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n468 (fs/read_write.c:468)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n481 (fs/read_write.c:481)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n543 (fs/read_write.c:543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n588 (fs/read_write.c:588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n580 (fs/read_write.c:580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/kernel/stacktrace.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n59 (arch/x86/kernel/stacktrace.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n3627 (mm/slab.c:3627)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n493 (include/linux/slab.h:493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n666 (include/linux/slab.h:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/group.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n167 (net/tipc/group.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n2747 (net/tipc/socket.c:2747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n2859 (net/tipc/socket.c:2859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1852 (net/socket.c:1852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1831 (net/socket.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/kernel/stacktrace.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n59 (arch/x86/kernel/stacktrace.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n3503 (mm/slab.c:3503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n3820 (mm/slab.c:3820)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/group.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n206 (net/tipc/group.c:206)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n2760 (net/tipc/socket.c:2760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n2859 (net/tipc/socket.c:2859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1852 (net/socket.c:1852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e#n1831 (net/socket.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=058c8d59124193f46db4efa5abcd9d6d0f04c88e (058c8d591241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f8ddadc4db6c7b7029b6d0e0d9af24f74ad27ca2 (f8ddadc4db6c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3c467bf399106030d5a97d844ee119caec04e817 (3c467bf39910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d18b4b35e310c5e30a3726309a93db8893cd3251 (d18b4b35e310)