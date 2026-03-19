# SYZBOT-d79e205d463e603f - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in mas_start

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d79e205d463e603f47ff
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6db504ce55bdbc575723938fc480713c9183f6a2 (mm/ksm: fix race with VMA iteration and mm_struct teardown)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6db504ce55bdbc575723938fc480713c9183f6a2 (mm/ksm: fix race with VMA iteration and mm_struct teardown)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/maple_tree.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n856 (lib/maple_tree.c:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n580 (fs/read_write.c:580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n325 (fs/kernfs/file.c:325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n326 (fs/kernfs/file.c:326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/ksm.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n2953 (mm/ksm.c:2953)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n117 (include/linux/mmap_lock.h:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/ksm.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n990 (mm/ksm.c:990)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/ksm.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n2959 (mm/ksm.c:2959)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n6599 (kernel/locking/lockdep.c:6599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/maple_tree.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n856 (lib/maple_tree.c:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/maple_tree.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n1357 (lib/maple_tree.c:1357)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/maple_tree.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n3838 (lib/maple_tree.c:3838)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/maple_tree.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n5052 (lib/maple_tree.c:5052)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/maple_tree.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n6030 (lib/maple_tree.c:6030)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n745 (include/linux/mm.h:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/ksm.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n991 (mm/ksm.c:991)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/ksm.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n2959 (mm/ksm.c:2959)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n334 (fs/kernfs/file.c:334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n1851 (include/linux/fs.h:1851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f (f3a2439f20d9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1e760fa3596e8c7f08412712c168288b79670d78 (1e760fa3596e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2faac9a98f010cf5b342fa89ac489c4586364e6e (2faac9a98f01)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a3671bd86a9770e34969522d29bb30a1b66fd88a (a3671bd86a97)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=478a351ce0d69cef2d2bf2a686a09b356b63a66c (478a351ce0d6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=38e04b3e4240a6d8fb43129ebad41608db64bc6f (38e04b3e4240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fc89d7fb499b0162e081f434d45e8d1b47e82ece (fc89d7fb499b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fc89d7fb499b0162e081f434d45e8d1b47e82ece (fc89d7fb499b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f3a2439f20d918930cc4ae8f76fe1c1afd26958f (f3a2439f20d9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2980d8d826554fa6981d621e569a453787472f8 (d2980d8d8265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e8d018dd0257f744ca50a729e3d042cf2ec9da65 (e8d018dd0257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e8d018dd0257f744ca50a729e3d042cf2ec9da65 (e8d018dd0257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e8d018dd0257f744ca50a729e3d042cf2ec9da65 (e8d018dd0257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=fe15c26ee26efa11741a7b632e9f23b01aca4cc6 (fe15c26ee26e)