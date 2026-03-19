# SYZBOT-7f073540b1384a61 - Syzbot Bug Report

## Title
possible deadlock in handle_rx

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7f073540b1384a614e09
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aaa3149bbee9ba9b4e6f0bd6e3e7d191edeae942 (vhost_net: add missing lock nesting notation)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n633 (drivers/vhost/net.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n784 (drivers/vhost/net.c:784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n766 (drivers/vhost/net.c:766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n766 (drivers/vhost/net.c:766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n1761 (kernel/locking/lockdep.c:1761)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n1805 (kernel/locking/lockdep.c:1805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n2401 (kernel/locking/lockdep.c:2401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n3431 (kernel/locking/lockdep.c:3431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n3920 (kernel/locking/lockdep.c:3920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n756 (kernel/locking/mutex.c:756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n893 (kernel/locking/mutex.c:893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n908 (kernel/locking/mutex.c:908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n633 (drivers/vhost/net.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n784 (drivers/vhost/net.c:784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/net.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n910 (drivers/vhost/net.c:910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/vhost/vhost.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n361 (drivers/vhost/vhost.c:361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n238 (kernel/kthread.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=cb6416592bc2a8b731dabcec0d63cda270764fc6#n406 (arch/x86/entry/entry_64.S:406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cb6416592bc2a8b731dabcec0d63cda270764fc6 (cb6416592bc2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bcfc1f4554662d8f2429ac8bd96064a59c149754 (bcfc1f455466)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cb6416592bc2a8b731dabcec0d63cda270764fc6 (cb6416592bc2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cb6416592bc2a8b731dabcec0d63cda270764fc6 (cb6416592bc2)