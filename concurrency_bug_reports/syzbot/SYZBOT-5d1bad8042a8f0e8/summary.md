# SYZBOT-5d1bad8042a8f0e8 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __fdget_pos

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=5d1bad8042a8f0e8117a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=821720b9f34ec54106ebf012a712ba73bbcf47c2 (crypto: x86/aes-ni - add missing error checks in XTS code)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n938 (kernel/locking/mutex.c:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/fpu/core.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n156 (arch/x86/kernel/fpu/core.c:156)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n105 (lib/dump_stack.c:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n9154 (kernel/sched/core.c:9154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n938 (kernel/locking/mutex.c:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1104 (kernel/locking/mutex.c:1104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1119 (kernel/locking/mutex.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n974 (fs/file.c:974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/file.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n75 (include/linux/file.h:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n625 (fs/read_write.c:625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/fpu/core.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n156 (arch/x86/kernel/fpu/core.c:156)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78 (85a90500f9a1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3dbdb38e286903ec220aaf1fb29a8d94297da246 (3dbdb38e2869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7426cedc7dad67bf3c71ea6cc29ab7822e1a453f (7426cedc7dad)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=57f780f1c43362b86fd23d20bd940e2468237716 (57f780f1c433)