# SYZBOT-9c619be9c692f74f - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in console_conditional_schedule

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=9c619be9c692f74f89f9c8085ef1000e079a9f8e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_ldisc.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n267 (drivers/tty/tty_ldisc.c:267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1703 (drivers/tty/n_tty.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n824 (drivers/tty/n_tty.c:824)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1645 (drivers/tty/n_tty.c:1645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1740 (drivers/tty/n_tty.c:1740)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/vt/vt.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n2868 (drivers/tty/vt/vt.c:2868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/printk/printk.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n2687 (kernel/printk/printk.c:2687)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/video/fbdev/core/fbcon.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1667 (drivers/video/fbdev/core/fbcon.c:1667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/video/fbdev/core/fbcon.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1782 (drivers/video/fbdev/core/fbcon.c:1782)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/vt/vt.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n630 (drivers/tty/vt/vt.c:630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/vt/vt.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1490 (drivers/tty/vt/vt.c:1490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/vt/vt.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n2170 (drivers/tty/vt/vt.c:2170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/vt/vt.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n2911 (drivers/tty/vt/vt.c:2911)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/vt/vt.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n3255 (drivers/tty/vt/vt.c:3255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n444 (drivers/tty/n_tty.c:444)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n736 (drivers/tty/n_tty.c:736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n826 (drivers/tty/n_tty.c:826)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1645 (drivers/tty/n_tty.c:1645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1740 (drivers/tty/n_tty.c:1740)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_io.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n2315 (drivers/tty/tty_io.c:2315)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_io.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n2721 (drivers/tty/tty_io.c:2721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n51 (fs/ioctl.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1069 (fs/ioctl.c:1069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f36edc5533b2653a2d3df2d38cbef25cfd37e32e (f36edc5533b2)