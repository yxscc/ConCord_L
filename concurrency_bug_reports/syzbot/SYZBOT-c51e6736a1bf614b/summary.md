# SYZBOT-c51e6736a1bf614b - Syzbot Bug Report

## Title
KASAN: use-after-free Read in iotlb_access_ok

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c51e6736a1bf614b3272
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b13f9c6364373a1b9f71e9846dc4fb199296f926 (vhost: reset metadata cache when initializing new IOTLB)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n702 (drivers/vhost/vhost.c:702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1177 (drivers/vhost/vhost.c:1177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n433 (mm/kasan/report.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n702 (drivers/vhost/vhost.c:702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1177 (drivers/vhost/vhost.c:1177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1214 (drivers/vhost/vhost.c:1214)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n799 (drivers/vhost/net.c:799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n934 (drivers/vhost/net.c:934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n360 (drivers/vhost/vhost.c:360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n246 (kernel/kthread.c:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n513 (include/linux/slab.h:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n911 (drivers/vhost/vhost.c:911)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1000 (drivers/vhost/vhost.c:1000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1043 (drivers/vhost/vhost.c:1043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1399 (drivers/vhost/net.c:1399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1793 (include/linux/fs.h:1793)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n474 (fs/read_write.c:474)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n487 (fs/read_write.c:487)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n549 (fs/read_write.c:549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n598 (fs/read_write.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n610 (fs/read_write.c:610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n607 (fs/read_write.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n576 (drivers/vhost/vhost.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n588 (drivers/vhost/vhost.c:588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1568 (drivers/vhost/vhost.c:1568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1292 (drivers/vhost/net.c:1292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n1357 (drivers/vhost/net.c:1357)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n500 (fs/ioctl.c:500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n684 (fs/ioctl.c:684)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n708 (fs/ioctl.c:708)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n706 (fs/ioctl.c:706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n706 (fs/ioctl.c:706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e30cb13c5a09ff5f043a6570c32e49b063bea6a1 (e30cb13c5a09)