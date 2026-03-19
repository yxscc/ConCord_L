# SYZBOT-441582c1592938fc - Syzbot Bug Report

## Title
possible deadlock in print_event_fields

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=441582c1592938fccf09
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0a8f11f8569e7ed16cbcedeb28c4350f6378fea6 (tracing: Do not take trace_event_sem in print_event_fields())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_output.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n1049 (kernel/trace/trace_output.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n6658 (kernel/trace/trace.c:6658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n1213 (fs/file.c:1213)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mutex.h?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n201 (include/linux/mutex.h:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n6626 (kernel/trace/trace.c:6626)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n6658 (kernel/trace/trace.c:6658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n933 (kernel/trace/trace.c:933)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n929 (kernel/trace/trace.c:929)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n6659 (kernel/trace/trace.c:6659)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n3042 (kernel/locking/lockdep.c:3042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n3094 (kernel/locking/lockdep.c:3094)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n3896 (kernel/locking/lockdep.c:3896)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n5235 (kernel/locking/lockdep.c:5235)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n5866 (kernel/locking/lockdep.c:5866)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n5823 (kernel/locking/lockdep.c:5823)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n1524 (kernel/locking/rwsem.c:1524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_output.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n1049 (kernel/trace/trace_output.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n4208 (kernel/trace/trace.c:4208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n4376 (kernel/trace/trace.c:4376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n6664 (kernel/trace/trace.c:6664)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n568 (fs/read_write.c:568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n713 (fs/read_write.c:713)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27 (5bc1018675ec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5bc1018675ec28a8a60d83b378d8c3991faa5a27 (5bc1018675ec)