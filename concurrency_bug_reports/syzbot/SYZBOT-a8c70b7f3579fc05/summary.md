# SYZBOT-a8c70b7f3579fc05 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in __get_user_pages_remote

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a8c70b7f3579fc0587dc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c7b6a566b98524baea6a244186e665d22b633545 (mm/gup: Mark lock taken only after a successful retake)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=71335f37c5e8ec9225285206f7f875057b9737ad (mm/gup: allow to react to fatal signals)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=763dede1b24886d327bfaed7cf59ee3c01c7913e (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1366 (mm/gup.c:1366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1831 (mm/gup.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1806 (mm/gup.c:1806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n4633 (kernel/locking/lockdep.c:4633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n4941 (kernel/locking/lockdep.c:4941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1573 (kernel/locking/rwsem.c:1573)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1366 (mm/gup.c:1366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1831 (mm/gup.c:1831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1806 (mm/gup.c:1806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n2897 (mm/gup.c:2897)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/process_vm_access.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n108 (mm/process_vm_access.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/process_vm_access.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n218 (mm/process_vm_access.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/process_vm_access.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n343 (mm/process_vm_access.c:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/process_vm_access.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n370 (mm/process_vm_access.c:370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/process_vm_access.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n363 (mm/process_vm_access.c:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/process_vm_access.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n363 (mm/process_vm_access.c:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n337 (arch/x86/entry/common.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n396 (arch/x86/entry/common.c:396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64_compat.S?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n139 (arch/x86/entry/entry_64_compat.S:139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1435 (kernel/locking/rwsem.c:1435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1435 (kernel/locking/rwsem.c:1435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1435 (kernel/locking/rwsem.c:1435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=763dede1b24886d327bfaed7cf59ee3c01c7913e#n1574 (kernel/locking/rwsem.c:1574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=763dede1b24886d327bfaed7cf59ee3c01c7913e (763dede1b248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=763dede1b24886d327bfaed7cf59ee3c01c7913e (763dede1b248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5fab54423a0a88c4333e802155eeee944e82195b (5fab54423a0a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=763dede1b24886d327bfaed7cf59ee3c01c7913e (763dede1b248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bef7b2a7be28638770972ab2709adf11d601c11a (bef7b2a7be28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=763dede1b24886d327bfaed7cf59ee3c01c7913e (763dede1b248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=763dede1b24886d327bfaed7cf59ee3c01c7913e (763dede1b248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e63420847ae5f1036e4f7c42f0b3282e73efbc2 (7e63420847ae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5fab54423a0a88c4333e802155eeee944e82195b (5fab54423a0a)