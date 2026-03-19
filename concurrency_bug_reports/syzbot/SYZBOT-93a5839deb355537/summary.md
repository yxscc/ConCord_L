# SYZBOT-93a5839deb355537 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in rds_find_bound

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=93a5839deb355537440f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ebeeb1ad9b8adcc37c2ec21a96f39e9d35199b46 (rds: tcp: use rds_destroy_pending() to synchronize netns/module teardown and rds connection/workq management)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/include/asm/bitops.h?id=fba961ab29e5ffb055592442808bb0f7962e05da#n325 (arch/x86/include/asm/bitops.h:325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=fba961ab29e5ffb055592442808bb0f7962e05da#n800 (include/net/sock.h:800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/bind.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n64 (net/rds/bind.c:64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/include/asm/bitops.h?id=fba961ab29e5ffb055592442808bb0f7962e05da#n325 (arch/x86/include/asm/bitops.h:325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=fba961ab29e5ffb055592442808bb0f7962e05da#n800 (include/net/sock.h:800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/bind.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n64 (net/rds/bind.c:64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/recv.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n360 (net/rds/recv.c:360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/loop.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n82 (net/rds/loop.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/send.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n349 (net/rds/send.c:349)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/threads.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n189 (net/rds/threads.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n2112 (kernel/workqueue.c:2112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n2246 (kernel/workqueue.c:2246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n238 (kernel/kthread.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=fba961ab29e5ffb055592442808bb0f7962e05da#n515 (arch/x86/entry/entry_64.S:515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n489 (mm/kasan/kasan.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n3544 (mm/slab.c:3544)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1465 (net/core/sock.c:1465)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1525 (net/core/sock.c:1525)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/af_rds.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n535 (net/rds/af_rds.c:535)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1257 (net/socket.c:1257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1297 (net/socket.c:1297)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1327 (net/socket.c:1327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1307 (net/socket.c:1307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n3488 (mm/slab.c:3488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n3746 (mm/slab.c:3746)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1506 (net/core/sock.c:1506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1590 (net/core/sock.c:1590)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1598 (net/core/sock.c:1598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1609 (net/core/sock.c:1609)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1620 (net/core/sock.c:1620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1652 (include/net/sock.h:1652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/rds/af_rds.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n89 (net/rds/af_rds.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n593 (net/socket.c:593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n1121 (net/socket.c:1121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n210 (fs/file_table.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n244 (fs/file_table.c:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/task_work.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/tracehook.h?id=fba961ab29e5ffb055592442808bb0f7962e05da#n191 (include/linux/tracehook.h:191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n162 (arch/x86/entry/common.c:162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n195 (arch/x86/entry/common.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=fba961ab29e5ffb055592442808bb0f7962e05da#n264 (arch/x86/entry/common.c:264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=fba961ab29e5ffb055592442808bb0f7962e05da (fba961ab29e5)