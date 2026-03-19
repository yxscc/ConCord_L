# SYZBOT-b910411d3d253dab - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in vm_area_dup

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b910411d3d253dab25d8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d7c0e68dab98f0f5a2af501eaefeb90cc855fc80 (mm/ksm: convert break_ksm() to use walk_page_range_vma())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/sched/mm.h?id=acee3e83b493505058d1e48fce167f623dac1a05#n274 (include/linux/sched/mm.h:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n9890 (kernel/sched/core.c:9890)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/sched/mm.h?id=acee3e83b493505058d1e48fce167f623dac1a05#n274 (include/linux/sched/mm.h:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.h?id=acee3e83b493505058d1e48fce167f623dac1a05#n727 (mm/slab.h:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n3323 (mm/slub.c:3323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n3411 (mm/slub.c:3411)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n3418 (mm/slub.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n3427 (mm/slub.c:3427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n466 (kernel/fork.c:466)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mmap.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n3216 (mm/mmap.c:3216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mremap.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n626 (mm/mremap.c:626)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mremap.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n1075 (mm/mremap.c:1075)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)