# SYZBOT-6745e272378d071c - Syzbot Bug Report

## Title
KASAN: use-after-free Read in eth_type_trans

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6745e272378d071cac7f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=96aa1b22bd6bb9fccf62f6261f390ed6f3e7967f (tun: correct header offsets in napi frags mode)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90e33d45940793def6f773b2d528e9f3c84ffdc7 (tun: enable napi_gro_frags() for TUN/TAP driver)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a94c43323342f1522034d6566c5129a7386a0ab (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a94c43323342f1522034d6566c5129a7386a0ab (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a94c43323342f1522034d6566c5129a7386a0ab (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a94c43323342f1522034d6566c5129a7386a0ab (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a94c43323342f1522034d6566c5129a7386a0ab (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/etherdevice.h?id=4a94c43323342f1522034d6566c5129a7386a0ab#n348 (include/linux/etherdevice.h:348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ethernet/eth.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n167 (net/ethernet/eth.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n374 (mm/kasan/report.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n506 (mm/kasan/report.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n639 (mm/kasan/common.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n135 (mm/kasan/generic_report.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/etherdevice.h?id=4a94c43323342f1522034d6566c5129a7386a0ab#n348 (include/linux/etherdevice.h:348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ethernet/eth.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n167 (net/ethernet/eth.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n5924 (net/core/dev.c:5924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n5999 (net/core/dev.c:5999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1976 (drivers/net/tun.c:1976)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n2022 (drivers/net/tun.c:2022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1902 (include/linux/fs.h:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n693 (fs/read_write.c:693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n970 (fs/read_write.c:970)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n951 (fs/read_write.c:951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1015 (fs/read_write.c:1015)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1058 (fs/read_write.c:1058)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1131 (fs/read_write.c:1131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1128 (fs/read_write.c:1128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n1128 (fs/read_write.c:1128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4a94c43323342f1522034d6566c5129a7386a0ab#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4a94c43323342f1522034d6566c5129a7386a0ab (4a94c4332334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4a94c43323342f1522034d6566c5129a7386a0ab (4a94c4332334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7ddd09fc4b745fb1d8942f95389583e08412e0cd (7ddd09fc4b74)