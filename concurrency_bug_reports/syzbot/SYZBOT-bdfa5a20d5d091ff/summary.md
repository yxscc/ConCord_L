# SYZBOT-bdfa5a20d5d091ff - Syzbot Bug Report

## Title
KASAN: use-after-free Read in worker_thread (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=bdfa5a20d5d091fffa3d4e8d37ec24962970ebd0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=581e7226a5d43f629eb6399a121f85f6a15f81be (kcm: Only allow TCP sockets to be attached to a KCM mux)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n2244 (kernel/workqueue.c:2244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n2244 (kernel/workqueue.c:2244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n238 (kernel/kthread.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n437 (arch/x86/entry/entry_64.S:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n489 (mm/kasan/kasan.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n3548 (mm/slab.c:3548)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n693 (include/linux/slab.h:693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/kcm/kcmsock.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1394 (net/kcm/kcmsock.c:1394)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/kcm/kcmsock.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1460 (net/kcm/kcmsock.c:1460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/kcm/kcmsock.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1695 (net/kcm/kcmsock.c:1695)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n960 (net/socket.c:960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1057 (net/socket.c:1057)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n3492 (mm/slab.c:3492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n3750 (mm/slab.c:3750)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/kcm/kcmsock.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1563 (net/kcm/kcmsock.c:1563)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/kcm/kcmsock.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1608 (net/kcm/kcmsock.c:1608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/kcm/kcmsock.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1705 (net/kcm/kcmsock.c:1705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n960 (net/socket.c:960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n1057 (net/socket.c:1057)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=d9e0e63d9a6f88440eb201e1491fcf730272c706#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d9e0e63d9a6f88440eb201e1491fcf730272c706 (d9e0e63d9a6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=6363b3f3ac5be096d08c8c504128befa0c033529 (6363b3f3ac5b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=bee955cd3ab4f1a1eb8fc16e7ed69364143df8d7 (bee955cd3ab4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=54985120a1c461b74f9510e5d730971f2a2383b1 (54985120a1c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4dc6758d7824a6d25717ccceefc488cafdb07210 (4dc6758d7824)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7dfaa7bc99498da1c6c4a48bee8d2d5265161a8c (7dfaa7bc9949)