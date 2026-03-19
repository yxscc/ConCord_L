# SYZBOT-55c548ad445cef60 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in validate_chain

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=55c548ad445cef6063ab
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=95fa145479fbc0a0c1fd3274ceb42ec03c042a4a (bpf: sockmap/tls, close can race with map free)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e9db4ef6bf4ca9894bb324c76e01b8f1a16b2650 (bpf: sockhash fix omitted bucket lock in sock_close)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf#n2298 (kernel/locking/lockdep.c:2298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf#n2418 (kernel/locking/lockdep.c:2418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf#n2800 (kernel/locking/lockdep.c:2800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/stackdepot.c?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf#n201 (lib/stackdepot.c:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/stackdepot.c?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf#n201 (lib/stackdepot.c:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6fbc7275c7a9ba97877050335f290341a1fd8dbf (6fbc7275c7a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=249155c20f9b0754bc1b932a33344cfb4e0c2101 (249155c20f9b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abf02e2964b3aaf1d5197c5d7c671e771b0e109e (abf02e2964b3)