# SYZBOT-f74aa89114a23664 - Syzbot Bug Report

## Title
general protection fault in do_blk_trace_setup

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 2
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=f74aa89114a236643919
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1d1cf156dc176e30eeaced5cf1450d582d387b81 (sg: pass the device name to blk_trace_setup)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=45938335d0a9773d65a82a7ca722bb76e4b997a8 (st: do not allocate a gendisk)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/string.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n130 (lib/string.c:130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/fortify-string.h?id=372b2891c15acbf7b90d948b08ac174bde77102c#n59 (include/linux/fortify-string.h:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/blktrace.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n485 (kernel/trace/blktrace.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/blktrace.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n589 (kernel/trace/blktrace.c:589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/blktrace.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n607 (kernel/trace/blktrace.c:607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/scsi/sg.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n1122 (drivers/scsi/sg.c:1122)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/scsi/sg.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n1164 (drivers/scsi/sg.c:1164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n51 (fs/ioctl.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n874 (fs/ioctl.c:874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n860 (fs/ioctl.c:860)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n860 (fs/ioctl.c:860)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/string.c?id=372b2891c15acbf7b90d948b08ac174bde77102c#n130 (lib/string.c:130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7636510f976d75b860848884169ba985c8f844d8 (7636510f976d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=372b2891c15acbf7b90d948b08ac174bde77102c (372b2891c15a)