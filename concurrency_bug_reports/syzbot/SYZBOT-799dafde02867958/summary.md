# SYZBOT-799dafde02867958 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_group_is_open

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=799dafde0286795858ac
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=60c2530696320ee6ffe4491c17079fa403790c98 (tipc: fix race between poll() and setsockopt())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/group.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n106 (net/tipc/group.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n427 (mm/kasan/report.c:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/group.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n106 (net/tipc/group.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n740 (net/tipc/socket.c:740)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1111 (net/socket.c:1111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/select.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n822 (fs/select.c:822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/select.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n872 (fs/select.c:872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/select.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n966 (fs/select.c:966)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/select.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1024 (fs/select.c:1024)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/select.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1012 (fs/select.c:1012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n3610 (mm/slab.c:3610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n499 (include/linux/slab.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n688 (include/linux/slab.h:688)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/group.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n180 (net/tipc/group.c:180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n2762 (net/tipc/socket.c:2762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n2877 (net/tipc/socket.c:2877)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1823 (net/socket.c:1823)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1802 (net/socket.c:1802)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n3488 (mm/slab.c:3488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n3803 (mm/slab.c:3803)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/group.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n234 (net/tipc/group.c:234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n2775 (net/tipc/socket.c:2775)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n2877 (net/tipc/socket.c:2877)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1823 (net/socket.c:1823)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=594831a8aba3fd045c3212a3e3bb9788c77b989d#n1802 (net/socket.c:1802)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=594831a8aba3fd045c3212a3e3bb9788c77b989d (594831a8aba3)