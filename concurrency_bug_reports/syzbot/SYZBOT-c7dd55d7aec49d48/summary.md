# SYZBOT-c7dd55d7aec49d48 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in sctp_id2assoc

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c7dd55d7aec49d48e49a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b336decab22158937975293aea79396525f92bb3 (sctp: fix race on sctp_id2asoc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n276 (net/sctp/socket.c:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n433 (mm/kasan/report.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n276 (net/sctp/socket.c:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n5327 (net/sctp/socket.c:5327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n5376 (net/sctp/socket.c:5376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n5452 (net/sctp/socket.c:5452)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n7474 (net/sctp/socket.c:7474)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n2997 (net/core/sock.c:2997)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1939 (net/socket.c:1939)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1950 (net/socket.c:1950)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1947 (net/socket.c:1947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1947 (net/socket.c:1947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n3620 (mm/slab.c:3620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n513 (include/linux/slab.h:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n707 (include/linux/slab.h:707)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n311 (net/sctp/associola.c:311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1209 (net/sctp/socket.c:1209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1368 (net/sctp/socket.c:1368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1400 (net/sctp/socket.c:1400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n4359 (net/sctp/socket.c:4359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n3038 (net/core/sock.c:3038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1902 (net/socket.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1913 (net/socket.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n437 (net/sctp/associola.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/associola.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n885 (net/sctp/associola.c:885)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n8677 (net/sctp/socket.c:8677)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1260 (net/sctp/socket.c:1260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1368 (net/sctp/socket.c:1368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1400 (net/sctp/socket.c:1400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/sctp/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n4359 (net/sctp/socket.c:4359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n3038 (net/core/sock.c:3038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1902 (net/socket.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1913 (net/socket.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n1910 (net/socket.c:1910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4e6d47206c32d1bbb4931f1d851dae3870e0df81 (4e6d47206c32)