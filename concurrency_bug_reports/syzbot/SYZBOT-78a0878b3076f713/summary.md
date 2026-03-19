# SYZBOT-78a0878b3076f713 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in break_ksm

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=78a0878b3076f71313b3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d7c0e68dab98f0f5a2af501eaefeb90cc855fc80 (mm/ksm: convert break_ksm() to use walk_page_range_vma())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/ksm.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n500 (mm/ksm.c:500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n9890 (kernel/sched/core.c:9890)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/ksm.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n500 (mm/ksm.c:500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/ksm.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n875 (mm/ksm.c:875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/ksm.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n881 (mm/ksm.c:881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/ksm.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n1021 (mm/ksm.c:1021)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/ksm.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n2983 (mm/ksm.c:2983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/kobject.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n824 (lib/kobject.c:824)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/sysfs/file.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n136 (fs/sysfs/file.c:136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/kernfs/file.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n330 (fs/kernfs/file.c:330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/fs.h?id=acee3e83b493505058d1e48fce167f623dac1a05#n2191 (include/linux/fs.h:2191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/read_write.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=acee3e83b493505058d1e48fce167f623dac1a05#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=acee3e83b493505058d1e48fce167f623dac1a05 (acee3e83b493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a72b55bc981b62f7186600d06d1824f1d0612b27 (a72b55bc981b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a72b55bc981b62f7186600d06d1824f1d0612b27 (a72b55bc981b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a72b55bc981b62f7186600d06d1824f1d0612b27 (a72b55bc981b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a72b55bc981b62f7186600d06d1824f1d0612b27 (a72b55bc981b)