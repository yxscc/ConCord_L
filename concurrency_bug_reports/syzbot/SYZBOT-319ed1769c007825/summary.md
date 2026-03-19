# SYZBOT-319ed1769c007825 - Syzbot Bug Report

## Title
KCSAN: data-race in inode_doinit_with_dentry / selinux_file_open

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=319ed1769c0078257262
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2571bb9d553ba2b8db1971bd3c903bff07d0bb11 (selinux: annotate false positive data race to avoid KCSAN warnings)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n1443 (security/selinux/hooks.c:1443)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n295 (security/selinux/hooks.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n320 (security/selinux/hooks.c:320)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n3979 (security/selinux/hooks.c:3979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n2988 (security/security.c:2988)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n946 (fs/open.c:946)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n1089 (fs/open.c:1089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n1112 (fs/open.c:1112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/pidfs.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n404 (fs/pidfs.c:404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n2013 (kernel/fork.c:2013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n2074 (kernel/fork.c:2074)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n608 (kernel/pid.c:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n644 (kernel/pid.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n629 (kernel/pid.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n629 (kernel/pid.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n435 (arch/x86/include/generated/asm/syscalls_64.h:435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n286 (security/selinux/hooks.c:286)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n320 (security/selinux/hooks.c:320)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n3979 (security/selinux/hooks.c:3979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n2988 (security/security.c:2988)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n946 (fs/open.c:946)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n1089 (fs/open.c:1089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n1112 (fs/open.c:1112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/pidfs.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n404 (fs/pidfs.c:404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n2013 (kernel/fork.c:2013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n2074 (kernel/fork.c:2074)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n608 (kernel/pid.c:608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n644 (kernel/pid.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n629 (kernel/pid.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/pid.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n629 (kernel/pid.c:629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n435 (arch/x86/include/generated/asm/syscalls_64.h:435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aa0743a229366e8c1963f1b72a1c974a9d15f08f (aa0743a22936)