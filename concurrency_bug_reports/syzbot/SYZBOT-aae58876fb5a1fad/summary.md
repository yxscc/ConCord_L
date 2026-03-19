# SYZBOT-aae58876fb5a1fad - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_group_size

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=aae58876fb5a1fad0a4b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=60c2530696320ee6ffe4491c17079fa403790c98 (tipc: fix race between poll() and setsockopt())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/group.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n159 (net/tipc/group.c:159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n428 (mm/kasan/report.c:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/group.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n159 (net/tipc/group.c:159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n739 (net/tipc/socket.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1119 (net/socket.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n822 (fs/select.c:822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n872 (fs/select.c:872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n966 (fs/select.c:966)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1024 (fs/select.c:1024)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/select.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1012 (fs/select.c:1012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n3610 (mm/slab.c:3610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n499 (include/linux/slab.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n688 (include/linux/slab.h:688)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/group.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n168 (net/tipc/group.c:168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n2747 (net/tipc/socket.c:2747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n2861 (net/tipc/socket.c:2861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1831 (net/socket.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1810 (net/socket.c:1810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n3488 (mm/slab.c:3488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n3803 (mm/slab.c:3803)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/group.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n207 (net/tipc/group.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n2760 (net/tipc/socket.c:2760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n2861 (net/tipc/socket.c:2861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1831 (net/socket.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a8750ddca918032d6349adbf9a4b6555e7db20da#n1810 (net/socket.c:1810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a8750ddca918032d6349adbf9a4b6555e7db20da (a8750ddca918)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b2cd1df66037e7c4697c7e40496bf7e4a5e16a2d (b2cd1df66037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a8750ddca918032d6349adbf9a4b6555e7db20da (a8750ddca918)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b2cd1df66037e7c4697c7e40496bf7e4a5e16a2d (b2cd1df66037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f66faae2f80a45feafc04ce63ef744ac4b6e8c05 (f66faae2f80a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=895c0dde398510a5b5ded60e5064c11b94bd30ca (895c0dde3985)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f66faae2f80a45feafc04ce63ef744ac4b6e8c05 (f66faae2f80a)