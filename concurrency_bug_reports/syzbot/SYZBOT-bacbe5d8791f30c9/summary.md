# SYZBOT-bacbe5d8791f30c9 - Syzbot Bug Report

## Title
possible deadlock in get_user_pages_unlocked

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=bacbe5d8791f30c9cee5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=96312e61282ae3f6537a562625706498cbc75594 (mm/gup.c: teach get_user_pages_unlocked to handle FOLL_NOWAIT)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n909 (mm/gup.c:909)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n990 (mm/gup.c:990)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n989 (mm/gup.c:989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/../../../virt/kvm/kvm_main.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n158 (arch/x86/kvm/../../../virt/kvm/kvm_main.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/x86.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n7064 (arch/x86/kvm/x86.c:7064)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/x86.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n7143 (arch/x86/kvm/x86.c:7143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/x86.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n7310 (arch/x86/kvm/x86.c:7310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n989 (mm/gup.c:989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n1761 (kernel/locking/lockdep.c:1761)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n1805 (kernel/locking/lockdep.c:1805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n2401 (kernel/locking/lockdep.c:2401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n3431 (kernel/locking/lockdep.c:3431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n3920 (kernel/locking/lockdep.c:3920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n24 (kernel/locking/rwsem.c:24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n909 (mm/gup.c:909)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n990 (mm/gup.c:990)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/../../../virt/kvm/kvm_main.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n1388 (arch/x86/kvm/../../../virt/kvm/kvm_main.c:1388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/../../../virt/kvm/kvm_main.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n1493 (arch/x86/kvm/../../../virt/kvm/kvm_main.c:1493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/../../../virt/kvm/kvm_main.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n1549 (arch/x86/kvm/../../../virt/kvm/kvm_main.c:1549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/mmu.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n3802 (arch/x86/kvm/mmu.c:3802)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/mmu.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n3898 (arch/x86/kvm/mmu.c:3898)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/mmu.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n4928 (arch/x86/kvm/mmu.c:4928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/vmx.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n6550 (arch/x86/kvm/vmx.c:6550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/vmx.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n8893 (arch/x86/kvm/vmx.c:8893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/x86.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n7081 (arch/x86/kvm/x86.c:7081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/x86.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n7143 (arch/x86/kvm/x86.c:7143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/x86.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n7310 (arch/x86/kvm/x86.c:7310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kvm/../../../virt/kvm/kvm_main.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n2564 (arch/x86/kvm/../../../virt/kvm/kvm_main.c:2564)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n498 (mm/gup.c:498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n498 (mm/gup.c:498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n498 (mm/gup.c:498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=7109a04eae81c41ed529da9f3c48c3655ccea741#n699 (mm/gup.c:699)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7109a04eae81c41ed529da9f3c48c3655ccea741 (7109a04eae81)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9cb9c07d6b0c5fd97d83b8ab14d7e308ba4b612f (9cb9c07d6b0c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=581e400ff935d34d95811258586128bf11baef15 (581e400ff935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7109a04eae81c41ed529da9f3c48c3655ccea741 (7109a04eae81)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9cb9c07d6b0c5fd97d83b8ab14d7e308ba4b612f (9cb9c07d6b0c)