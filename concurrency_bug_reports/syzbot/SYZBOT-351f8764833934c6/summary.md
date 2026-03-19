# SYZBOT-351f8764833934c6 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in vfree

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=351f8764833934c68836
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=20c0c49720dc4e205d4c1d64add56a5043c5ec5f (ALSA: rawmidi: Fix kvfree() call in spinlock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n3359 (mm/vmalloc.c:3359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mutex.h?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n201 (include/linux/mutex.h:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/rawmidi.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n748 (sound/core/rawmidi.c:748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n376 (include/linux/spinlock.h:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n565 (include/linux/spinlock.h:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/rawmidi.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n727 (sound/core/rawmidi.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n151 (include/linux/spinlock_api_smp.h:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n194 (kernel/locking/spinlock.c:194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n117 (include/linux/spinlock_api_smp.h:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n170 (kernel/locking/spinlock.c:170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n2321 (kernel/fork.c:2321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n8758 (kernel/sched/core.c:8758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n3359 (mm/vmalloc.c:3359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n699 (mm/util.c:699)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/rawmidi.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n736 (sound/core/rawmidi.c:736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/rawmidi.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n751 (sound/core/rawmidi.c:751)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/rawmidi_compat.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n37 (sound/core/rawmidi_compat.c:37)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/rawmidi_compat.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n120 (sound/core/rawmidi_compat.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n1004 (fs/ioctl.c:1004)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n165 (arch/x86/entry/common.c:165)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n386 (arch/x86/entry/common.c:386)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9f16d5e6f220661f73b36a4be1b21575651d8833#n411 (arch/x86/entry/common.c:411)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9f16d5e6f220661f73b36a4be1b21575651d8833 (9f16d5e6f220)