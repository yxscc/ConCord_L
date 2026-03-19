# SYZBOT-7b571739e71a7730 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in napi_gro_frags

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7b571739e71a77303e665c793d1f773ce3823226
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a4270d6795b0580287453ea55974d948393e66ef (net-gro: fix use-after-free read in napi_gro_frags())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=aa6daacaa113cda96760c8d3157bae937908f6e3 (tun: use netdev_alloc_frag() in tun_napi_alloc_frags())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n5833 (net/core/dev.c:5833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n5841 (net/core/dev.c:5841)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n188 (mm/kasan/report.c:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n317 (mm/kasan/report.c:317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n614 (mm/kasan/common.c:614)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n142 (mm/kasan/generic_report.c:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n5833 (net/core/dev.c:5833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n5841 (net/core/dev.c:5841)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n1991 (drivers/net/tun.c:1991)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n2037 (drivers/net/tun.c:2037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=20f944965601c59e68865d4ee12225fbabb5652b#n1872 (include/linux/fs.h:1872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n693 (fs/read_write.c:693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n970 (fs/read_write.c:970)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n951 (fs/read_write.c:951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n1015 (fs/read_write.c:1015)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n1058 (fs/read_write.c:1058)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n1131 (fs/read_write.c:1131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n1128 (fs/read_write.c:1128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n1128 (fs/read_write.c:1128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=20f944965601c59e68865d4ee12225fbabb5652b#n301 (arch/x86/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=20f944965601c59e68865d4ee12225fbabb5652b (20f944965601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=20f944965601c59e68865d4ee12225fbabb5652b (20f944965601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=20f944965601c59e68865d4ee12225fbabb5652b (20f944965601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9fb67d643f6f1892a08ee3a04ea54022d1060bb0 (9fb67d643f6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9fb67d643f6f1892a08ee3a04ea54022d1060bb0 (9fb67d643f6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9fb67d643f6f1892a08ee3a04ea54022d1060bb0 (9fb67d643f6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9fb67d643f6f1892a08ee3a04ea54022d1060bb0 (9fb67d643f6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9fb67d643f6f1892a08ee3a04ea54022d1060bb0 (9fb67d643f6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9fb67d643f6f1892a08ee3a04ea54022d1060bb0 (9fb67d643f6f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a6cd0d2d493ab7806b49f738b4f66362437cc09e (a6cd0d2d493a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a6cd0d2d493ab7806b49f738b4f66362437cc09e (a6cd0d2d493a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a6cd0d2d493ab7806b49f738b4f66362437cc09e (a6cd0d2d493a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=36f18439ea16ebb670720602bfbf47c95a6691d4 (36f18439ea16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=36f18439ea16ebb670720602bfbf47c95a6691d4 (36f18439ea16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=36f18439ea16ebb670720602bfbf47c95a6691d4 (36f18439ea16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=36f18439ea16ebb670720602bfbf47c95a6691d4 (36f18439ea16)