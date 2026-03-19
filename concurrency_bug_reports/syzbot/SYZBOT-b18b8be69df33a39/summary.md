# SYZBOT-b18b8be69df33a39 - Syzbot Bug Report

## Title
possible deadlock in io_worker_cancel_cb

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b18b8be69df33a3918e9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d800c65c2d4eccebb27ffb7808e842d5b533823c (io-wq: drop wqe lock before creating new worker)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=71a85387546e50b1a37b0fa45dadcae3bfb35cf6 (io-wq: check for wq exit after adding new worker task_work)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n187 (fs/io-wq.c:187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n700 (fs/io-wq.c:700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n700 (fs/io-wq.c:700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n2956 (kernel/locking/lockdep.c:2956)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n2999 (kernel/locking/lockdep.c:2999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n3788 (kernel/locking/lockdep.c:3788)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n5027 (kernel/locking/lockdep.c:5027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n5637 (kernel/locking/lockdep.c:5637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n133 (include/linux/spinlock_api_smp.h:133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n154 (kernel/locking/spinlock.c:154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n187 (fs/io-wq.c:187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n1220 (fs/io-wq.c:1220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n372 (fs/io-wq.c:372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n701 (fs/io-wq.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n6295 (kernel/sched/core.c:6295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n6323 (kernel/sched/core.c:6323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n1857 (kernel/time/timer.c:1857)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n460 (kernel/sched/wait.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/unix_bpf.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n32 (net/unix/unix_bpf.c:32)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/unix_bpf.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n77 (net/unix/unix_bpf.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n2832 (net/unix/af_unix.c:2832)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n944 (net/socket.c:944)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n962 (net/socket.c:962)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n1035 (net/socket.c:1035)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n2156 (include/linux/fs.h:2156)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n3501 (fs/io_uring.c:3501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n3558 (fs/io_uring.c:3558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n6671 (fs/io_uring.c:6671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n6836 (fs/io_uring.c:6836)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n574 (fs/io-wq.c:574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967#n630 (fs/io-wq.c:630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967 (a763d5a5abd6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fa36bbe6d43f3bbce1f10a187e153587c7584d83 (fa36bbe6d43f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fa36bbe6d43f3bbce1f10a187e153587c7584d83 (fa36bbe6d43f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fa36bbe6d43f3bbce1f10a187e153587c7584d83 (fa36bbe6d43f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5472f14a37421d1bca3dddf33cabd3bd6dbefbbc (5472f14a3742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5472f14a37421d1bca3dddf33cabd3bd6dbefbbc (5472f14a3742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967 (a763d5a5abd6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a763d5a5abd65797aec3dd1bf01fe2ccbec32967 (a763d5a5abd6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fa36bbe6d43f3bbce1f10a187e153587c7584d83 (fa36bbe6d43f)