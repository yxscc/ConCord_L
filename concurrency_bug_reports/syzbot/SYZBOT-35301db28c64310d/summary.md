# SYZBOT-35301db28c64310d - Syzbot Bug Report

## Title
KCSAN: data-race in macsec_handle_frame / macsec_handle_frame (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=35301db28c64310db23e7891f3dc22f09904d35f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=32d0a49d36a2a306c2e47fe5659361e424f0ed3f (macsec: use DEV_STATS_INC())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/macsec.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1072 (drivers/net/macsec.c:1072)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/macsec.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1119 (drivers/net/macsec.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5346 (net/core/dev.c:5346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5450 (net/core/dev.c:5450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5566 (net/core/dev.c:5566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5652 (net/core/dev.c:5652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5711 (net/core/dev.c:5711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1997 (drivers/net/tun.c:1997)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n2043 (drivers/net/tun.c:2043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1871 (include/linux/fs.h:1871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n649 (fs/read_write.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/macsec.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1072 (drivers/net/macsec.c:1072)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/macsec.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1119 (drivers/net/macsec.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5346 (net/core/dev.c:5346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5450 (net/core/dev.c:5450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5566 (net/core/dev.c:5566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5652 (net/core/dev.c:5652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n5711 (net/core/dev.c:5711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1997 (drivers/net/tun.c:1997)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/tun.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n2043 (drivers/net/tun.c:2043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=7bafbd4027ae86572f308c4ddf93120c90126332#n1871 (include/linux/fs.h:1871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n649 (fs/read_write.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bafbd4027ae86572f308c4ddf93120c90126332#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7bafbd4027ae86572f308c4ddf93120c90126332 (7bafbd4027ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5d0c230f1de8c7515b6567d9afba1f196fb4e2f4 (5d0c230f1de8)