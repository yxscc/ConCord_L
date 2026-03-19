# SYZBOT-367889b9c9e27921 - Syzbot Bug Report

## Title
possible deadlock in ppp_dev_uninit

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=367889b9c9e279219175
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0171c41835591e9aa2e384b703ef9a6ae367c610 (ppp: unlock all_ppp_mutex before registering device)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1369 (drivers/net/ppp/ppp_generic.c:1369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n981 (drivers/net/ppp/ppp_generic.c:981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1066 (drivers/net/ppp/ppp_generic.c:1066)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n598 (drivers/net/ppp/ppp_generic.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n74 (net/core/rtnetlink.c:74)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n981 (drivers/net/ppp/ppp_generic.c:981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1066 (drivers/net/ppp/ppp_generic.c:1066)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1756 (kernel/locking/lockdep.c:1756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1800 (kernel/locking/lockdep.c:1800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n2396 (kernel/locking/lockdep.c:2396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n3426 (kernel/locking/lockdep.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n3914 (kernel/locking/lockdep.c:3914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n756 (kernel/locking/mutex.c:756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n893 (kernel/locking/mutex.c:893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n908 (kernel/locking/mutex.c:908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1369 (drivers/net/ppp/ppp_generic.c:1369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n7835 (net/core/dev.c:7835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1009 (drivers/net/ppp/ppp_generic.c:1009)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n1066 (drivers/net/ppp/ppp_generic.c:1066)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n3027 (drivers/net/ppp/ppp_generic.c:3027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n866 (drivers/net/ppp/ppp_generic.c:866)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/ppp/ppp_generic.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n602 (drivers/net/ppp/ppp_generic.c:602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c (73005e1a35fd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3219e264b984ec0a13923aa66385819c2e98d582 (3219e264b984)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c92a9a461dff6140c539c61e457aa97df29517d6 (c92a9a461dff)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=73005e1a35fd67c644b0645c9e4c1efabd0fe62c (73005e1a35fd)