# SYZBOT-1ab0ab6049e3e38c - Syzbot Bug Report

## Title
KASAN: use-after-free Read in __schedule

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=1ab0ab6049e3e38c56d313bd2982bbf6b007ad6c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8dbfb2bf1bb3848a8069164e205635b2675c24fe (KVM: x86: don't forget vcpu_put() in kvm_arch_vcpu_ioctl_set_sregs())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7dc9f647127d6955ffacaf51cb6a627b31dceec2 (7dc9f647127d)