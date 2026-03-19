# SYZBOT-6f72c20560060c98 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context at crypto/skcipher.c:LINE

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6f72c20560060c98b566
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=44427c0fbc09b448b22410978a4ef6ee37599d25 (crypto: xts - Fix atomic sleep when walking skcipher)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/skcipher.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n477 (crypto/skcipher.c:477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/compiler.h?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n220 (include/linux/compiler.h:220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/include/asm/atomic64_64.h?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/asm-generic/atomic-instrumented.h?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n855 (include/asm-generic/atomic-instrumented.h:855)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/asm-generic/atomic-long.h?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n40 (include/asm-generic/atomic-long.h:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n619 (kernel/workqueue.c:619)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n646 (kernel/workqueue.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n2240 (kernel/workqueue.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n2244 (kernel/workqueue.c:2244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/bottom_half.h?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n19 (include/linux/bottom_half.h:19)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/cryptd.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n471 (crypto/cryptd.c:471)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/core.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n6190 (kernel/sched/core.c:6190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/core.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n6143 (kernel/sched/core.c:6143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/skcipher.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n477 (crypto/skcipher.c:477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/xts.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n105 (crypto/xts.c:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/xts.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n133 (crypto/xts.c:133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/xts.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n141 (crypto/xts.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/cryptd.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n472 (crypto/cryptd.c:472)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/cryptd.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n532 (crypto/cryptd.c:532)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/cryptd.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n193 (crypto/cryptd.c:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n253 (kernel/kthread.c:253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7#n352 (arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=e0a092ebebf714c7b6723cae764fc865e2f8c2a7 (e0a092ebebf7)