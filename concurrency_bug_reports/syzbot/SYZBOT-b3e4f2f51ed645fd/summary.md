# SYZBOT-b3e4f2f51ed645fd - Syzbot Bug Report

## Title
KCSAN: data-race in __flush_work / __flush_work (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b3e4f2f51ed645fd5df2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8bc35475ef1a23b0e224f3242eb11c76cab0ea88 (workqueue: Fix spruious data race in __flush_work())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/instrumented.h?id=810996a36309a56a39b406d9ad2903115714228f#n41 (include/linux/instrumented.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/bitops/instrumented-non-atomic.h?id=810996a36309a56a39b406d9ad2903115714228f#n28 (include/asm-generic/bitops/instrumented-non-atomic.h:28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n3790 (kernel/workqueue.c:3790)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4142 (kernel/workqueue.c:4142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4178 (kernel/workqueue.c:4178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4229 (kernel/workqueue.c:4229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4251 (kernel/workqueue.c:4251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=810996a36309a56a39b406d9ad2903115714228f#n1087 (io_uring/io_uring.c:1087)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=810996a36309a56a39b406d9ad2903115714228f#n1099 (io_uring/io_uring.c:1099)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=810996a36309a56a39b406d9ad2903115714228f#n1124 (io_uring/io_uring.c:1124)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=810996a36309a56a39b406d9ad2903115714228f#n228 (kernel/task_work.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/task_work.h?id=810996a36309a56a39b406d9ad2903115714228f#n40 (include/linux/task_work.h:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=810996a36309a56a39b406d9ad2903115714228f#n882 (kernel/exit.c:882)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=810996a36309a56a39b406d9ad2903115714228f#n1031 (kernel/exit.c:1031)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=810996a36309a56a39b406d9ad2903115714228f#n2917 (kernel/signal.c:2917)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=810996a36309a56a39b406d9ad2903115714228f#n310 (arch/x86/kernel/signal.c:310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=810996a36309a56a39b406d9ad2903115714228f#n111 (kernel/entry/common.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=810996a36309a56a39b406d9ad2903115714228f#n328 (include/linux/entry-common.h:328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=810996a36309a56a39b406d9ad2903115714228f#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=810996a36309a56a39b406d9ad2903115714228f#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=810996a36309a56a39b406d9ad2903115714228f#n89 (arch/x86/entry/common.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4188 (kernel/workqueue.c:4188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4229 (kernel/workqueue.c:4229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n4251 (kernel/workqueue.c:4251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=810996a36309a56a39b406d9ad2903115714228f#n3000 (io_uring/io_uring.c:3000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=810996a36309a56a39b406d9ad2903115714228f#n2779 (io_uring/io_uring.c:2779)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n3231 (kernel/workqueue.c:3231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n3312 (kernel/workqueue.c:3312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=810996a36309a56a39b406d9ad2903115714228f#n3390 (kernel/workqueue.c:3390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=810996a36309a56a39b406d9ad2903115714228f#n389 (kernel/kthread.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=810996a36309a56a39b406d9ad2903115714228f#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=810996a36309a56a39b406d9ad2903115714228f#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=810996a36309a56a39b406d9ad2903115714228f (810996a36309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e5fa841af679cb830da6c609c740a37bdc0b8b35 (e5fa841af679)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7006fe2f7f781fc96c8bab9df0c0417fd670a8e1 (7006fe2f7f78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ee9a43b7cfe2d8a3520335fea7d8ce71b8cabd9d (ee9a43b7cfe2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=de9c2c66ad8e787abec7c9d7eff4f8c3cdd28aed (de9c2c66ad8e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a5dbd76a89423eca9f8de338350f2666aacfb432 (a5dbd76a8942)