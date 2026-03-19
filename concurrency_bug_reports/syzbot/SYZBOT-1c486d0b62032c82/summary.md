# SYZBOT-1c486d0b62032c82 - Syzbot Bug Report

## Title
KCSAN: data-race in bprm_execve / copy_fs (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=1c486d0b62032c82a968
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=af7bb0d2ca459f15cb5ca604dab5d9af103643f0 (exec: fix the racy usage of fs_struct->in_exec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n1884 (fs/exec.c:1884)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n1966 (fs/exec.c:1966)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n2051 (fs/exec.c:2051)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n2125 (fs/exec.c:2125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n2119 (fs/exec.c:2119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n2119 (fs/exec.c:2119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n323 (arch/x86/include/generated/asm/syscalls_64.h:323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n1770 (kernel/fork.c:1770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n2394 (kernel/fork.c:2394)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n2815 (kernel/fork.c:2815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n3119 (kernel/fork.c:3119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n3098 (kernel/fork.c:3098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n3098 (kernel/fork.c:3098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n436 (arch/x86/include/generated/asm/syscalls_64.h:436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a7f2e10ecd8f18b83951b0bab47ddaf48f93bf47 (a7f2e10ecd8f)