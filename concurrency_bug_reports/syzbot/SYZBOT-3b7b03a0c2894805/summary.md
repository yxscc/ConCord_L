# SYZBOT-3b7b03a0c2894805 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in get_block

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3b7b03a0c28948054fb5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=270ef41094e9fa95273f288d7d785313ceab2ff3 (fs/minix: reject too-large maximum file size)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n14 (fs/minix/itree_common.c:14)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n52 (fs/minix/itree_common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n160 (fs/minix/itree_common.c:160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n14 (fs/minix/itree_common.c:14)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n52 (fs/minix/itree_common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n160 (fs/minix/itree_common.c:160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/inode.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n376 (fs/minix/inode.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n2012 (fs/buffer.c:2012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n2062 (fs/buffer.c:2062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n2121 (fs/buffer.c:2121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/inode.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n412 (fs/minix/inode.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n3318 (mm/filemap.c:3318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n3447 (mm/filemap.c:3447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n3479 (mm/filemap.c:3479)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n1908 (include/linux/fs.h:1908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n503 (fs/read_write.c:503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n530 (fs/read_write.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n522 (kernel/acct.c:522)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n581 (kernel/acct.c:581)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n607 (kernel/acct.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n795 (kernel/exit.c:795)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n903 (kernel/exit.c:903)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n914 (kernel/exit.c:914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n912 (kernel/exit.c:912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n912 (kernel/exit.c:912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b#n384 (arch/x86/entry/common.c:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=423b8baf18a8c03f2d6fa99aa447ed0da189bb95 (423b8baf18a8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=423b8baf18a8c03f2d6fa99aa447ed0da189bb95 (423b8baf18a8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=444565650a5fe9c63ddf153e6198e31705dedeb2 (444565650a5f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1ae7efb388540adc1653a51a3bc3b2c9cef5ec1a (1ae7efb38854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8c1684bb81f173543599f1848c29a2a3b1ee5907 (8c1684bb81f1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=189522da8b3a796d56d802e067d591d2ffff7f40 (189522da8b3a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0aea6d5c5be33ce94c16f9ab2f64de1f481f424b (0aea6d5c5be3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=42f82040ee66db13525dc6f14b8559890b2f4c1c (42f82040ee66)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7cc2a8ea104820dd9e702202621e8fd4d9f6c8cf (7cc2a8ea1048)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7cc2a8ea104820dd9e702202621e8fd4d9f6c8cf (7cc2a8ea1048)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7cc2a8ea104820dd9e702202621e8fd4d9f6c8cf (7cc2a8ea1048)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1590a2e1c681b0991bd42c992cabfd380e0338f2 (1590a2e1c681)