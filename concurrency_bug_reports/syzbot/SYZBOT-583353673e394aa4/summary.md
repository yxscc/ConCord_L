# SYZBOT-583353673e394aa4 - Syzbot Bug Report

## Title
possible deadlock in blk_trace_remove

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=583353673e394aa41e5fb68ddc8b8d9d5c8d576f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2967acbb257a6a9bf912f4778b727e00972eac9b (blktrace: fix trace mutex deadlock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/blktrace.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n373 (kernel/trace/blktrace.c:373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/blktrace.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n606 (kernel/trace/blktrace.c:606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/blktrace.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n606 (kernel/trace/blktrace.c:606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n1809 (kernel/locking/lockdep.c:1809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n1856 (kernel/locking/lockdep.c:1856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n2457 (kernel/locking/lockdep.c:2457)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n3500 (kernel/locking/lockdep.c:3500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n4004 (kernel/locking/lockdep.c:4004)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n756 (kernel/locking/mutex.c:756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n893 (kernel/locking/mutex.c:893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n908 (kernel/locking/mutex.c:908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/blktrace.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n373 (kernel/trace/blktrace.c:373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/blktrace.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n594 (kernel/trace/blktrace.c:594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/blktrace.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n607 (kernel/trace/blktrace.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/scsi/sg.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n1089 (drivers/scsi/sg.c:1089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=e60e1ee60630cafef5e430c2ae364877e061d980#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e60e1ee60630cafef5e430c2ae364877e061d980 (e60e1ee60630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=844056fd74ebdd826bd23a7d989597e15f478acb (844056fd74eb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7753ea09640807104c8e353f6d5dc47ee55307cf (7753ea096408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=aa1fbe633d3034f9f838ff13387af04771e68e31 (aa1fbe633d30)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d9e0e63d9a6f88440eb201e1491fcf730272c706 (d9e0e63d9a6f)