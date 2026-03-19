# SYZBOT-2898b053a27b2da1 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in __kernel_write

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2898b053a27b2da1ebcc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=66e58e0ef80a56a1d7857b6ce121141563cdd93e (bpfilter: fix race in pipe access)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n498 (fs/read_write.c:498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n498 (fs/read_write.c:498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bpfilter/bpfilter_kern.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n66 (net/bpfilter/bpfilter_kern.c:66)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/bpfilter/sockopt.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n25 (net/ipv4/bpfilter/sockopt.c:25)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/bpfilter/sockopt.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n42 (net/ipv4/bpfilter/sockopt.c:42)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n1563 (net/ipv4/ip_sockglue.c:1563)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n3532 (net/ipv4/tcp.c:3532)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n3012 (net/core/sock.c:3012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n1972 (net/socket.c:1972)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n1983 (net/socket.c:1983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n1980 (net/socket.c:1980)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n1980 (net/socket.c:1980)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n490 (mm/kasan/kasan.c:490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n3554 (mm/slab.c:3554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n696 (include/linux/slab.h:696)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n122 (fs/file_table.c:122)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n163 (fs/file_table.c:163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/pipe.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n763 (fs/pipe.c:763)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n431 (kernel/umh.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n93 (kernel/umh.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n49 (fs/file_table.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/rcu.h?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n178 (kernel/rcu/rcu.h:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n2558 (kernel/rcu/tree.c:2558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n2818 (kernel/rcu/tree.c:2818)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n2785 (kernel/rcu/tree.c:2785)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n2802 (kernel/rcu/tree.c:2802)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21#n284 (kernel/softirq.c:284)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21 (1c8c5a9d38f6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=410feb75de245664d66bc05ab2e2412751d10acf (410feb75de24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1c8c5a9d38f607c0b6fd12c91cbe1a4418762a21 (1c8c5a9d38f6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=410feb75de245664d66bc05ab2e2412751d10acf (410feb75de24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3a979e8c07e3ee9933016368db0a55943b00a089 (3a979e8c07e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3a979e8c07e3ee9933016368db0a55943b00a089 (3a979e8c07e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7170e6045a6a8b33f4fa5753589dc77b16198e2d (7170e6045a6a)