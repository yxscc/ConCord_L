# SYZBOT-b90df26038d1d5d8 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in do_madvise

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b90df26038d1d5d85c97
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7867fd7cc44e63c6673cd0f8fea155456d34d0de (mm: madvise: fix vma user-after-free)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n293 (mm/madvise.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n942 (mm/madvise.c:942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1145 (mm/madvise.c:1145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n293 (mm/madvise.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n942 (mm/madvise.c:942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1145 (mm/madvise.c:1145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1169 (mm/madvise.c:1169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1171 (mm/madvise.c:1171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1169 (mm/madvise.c:1169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1169 (mm/madvise.c:1169)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n518 (mm/slab.h:518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n3312 (mm/slab.c:3312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n3482 (mm/slab.c:3482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n347 (kernel/fork.c:347)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1743 (mm/mmap.c:1743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1545 (mm/mmap.c:1545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n506 (mm/util.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1596 (mm/mmap.c:1596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n3418 (mm/slab.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n3693 (mm/slab.c:3693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n184 (mm/mmap.c:184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n2613 (mm/mmap.c:2613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n2869 (mm/mmap.c:2869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n2877 (mm/mmap.c:2877)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1716 (mm/mmap.c:1716)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1545 (mm/mmap.c:1545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n506 (mm/util.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n1596 (mm/mmap.c:1596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cd02217a5d813e2bbec984a9eeb8280ff290a150#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd02217a5d813e2bbec984a9eeb8280ff290a150 (cd02217a5d81)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=da2968ff879b9e74688cdc658f646971991d2c56 (da2968ff879b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=da2968ff879b9e74688cdc658f646971991d2c56 (da2968ff879b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=494d311a82bb06a81fa7ef4277367701a792e6ef (494d311a82bb)