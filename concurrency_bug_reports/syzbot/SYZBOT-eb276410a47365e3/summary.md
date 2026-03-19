# SYZBOT-eb276410a47365e3 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context at ./include/linux/uaccess.h:LINE

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=eb276410a47365e399ee50d68e73650cac178e0f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4d772cb85f64c16eca00177089ecb3cd5d292120 (KVM: x86: fix em_fxstor() sleeping while in atomic)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=91dfed74eabcdae9378131546c446442c29bf769#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=91dfed74eabcdae9378131546c446442c29bf769#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=91dfed74eabcdae9378131546c446442c29bf769#n6014 (kernel/sched/core.c:6014)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=91dfed74eabcdae9378131546c446442c29bf769#n5967 (kernel/sched/core.c:5967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/memory.c?id=91dfed74eabcdae9378131546c446442c29bf769#n4383 (mm/memory.c:4383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/uaccess.h?id=91dfed74eabcdae9378131546c446442c29bf769#n71 (include/linux/uaccess.h:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/paging_tmpl.h?id=91dfed74eabcdae9378131546c446442c29bf769#n369 (arch/x86/kvm/paging_tmpl.h:369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/paging_tmpl.h?id=91dfed74eabcdae9378131546c446442c29bf769#n475 (arch/x86/kvm/paging_tmpl.h:475)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/paging_tmpl.h?id=91dfed74eabcdae9378131546c446442c29bf769#n913 (arch/x86/kvm/paging_tmpl.h:913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/x86.c?id=91dfed74eabcdae9378131546c446442c29bf769#n4399 (arch/x86/kvm/x86.c:4399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/x86.c?id=91dfed74eabcdae9378131546c446442c29bf769#n4466 (arch/x86/kvm/x86.c:4466)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/emulate.c?id=91dfed74eabcdae9378131546c446442c29bf769#n819 (arch/x86/kvm/emulate.c:819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/emulate.c?id=91dfed74eabcdae9378131546c446442c29bf769#n4022 (arch/x86/kvm/emulate.c:4022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/emulate.c?id=91dfed74eabcdae9378131546c446442c29bf769#n5471 (arch/x86/kvm/emulate.c:5471)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/x86.c?id=91dfed74eabcdae9378131546c446442c29bf769#n5698 (arch/x86/kvm/x86.c:5698)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/mmu.c?id=91dfed74eabcdae9378131546c446442c29bf769#n4854 (arch/x86/kvm/mmu.c:4854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/vmx.c?id=91dfed74eabcdae9378131546c446442c29bf769#n6400 (arch/x86/kvm/vmx.c:6400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/vmx.c?id=91dfed74eabcdae9378131546c446442c29bf769#n8718 (arch/x86/kvm/vmx.c:8718)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/x86.c?id=91dfed74eabcdae9378131546c446442c29bf769#n6999 (arch/x86/kvm/x86.c:6999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/x86.c?id=91dfed74eabcdae9378131546c446442c29bf769#n7061 (arch/x86/kvm/x86.c:7061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/x86.c?id=91dfed74eabcdae9378131546c446442c29bf769#n7222 (arch/x86/kvm/x86.c:7222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kvm/../../../virt/kvm/kvm_main.c?id=91dfed74eabcdae9378131546c446442c29bf769#n2591 (arch/x86/kvm/../../../virt/kvm/kvm_main.c:2591)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=91dfed74eabcdae9378131546c446442c29bf769#n45 (fs/ioctl.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=91dfed74eabcdae9378131546c446442c29bf769#n685 (fs/ioctl.c:685)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=91dfed74eabcdae9378131546c446442c29bf769#n700 (fs/ioctl.c:700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=91dfed74eabcdae9378131546c446442c29bf769#n691 (fs/ioctl.c:691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=91dfed74eabcdae9378131546c446442c29bf769 (91dfed74eabc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=91dfed74eabcdae9378131546c446442c29bf769 (91dfed74eabc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=844056fd74ebdd826bd23a7d989597e15f478acb (844056fd74eb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=0c86a6bd85ff0629cd2c5141027fc1c8bb6cde9c (0c86a6bd85ff)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f183459b5144384e2669a3f757d36bacab108cf (1f183459b514)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=31fc38c476237a405651de3faf5d3e5984c46f12 (31fc38c47623)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e9fcbcd00963a2ef9ec7e9ffd892c5a45dc27729 (e9fcbcd00963)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e9fcbcd00963a2ef9ec7e9ffd892c5a45dc27729 (e9fcbcd00963)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=744c56def80933f393da5790862f21acdcfc816d (744c56def809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1d53d908b79d7870d89063062584eead4cf83448 (1d53d908b79d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1d53d908b79d7870d89063062584eead4cf83448 (1d53d908b79d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7159188b70e3a07dd9953f2a0aef9da8c4b1ef2f (7159188b70e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7159188b70e3a07dd9953f2a0aef9da8c4b1ef2f (7159188b70e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bb70832dd42b298d4303fd054bf18a78650ff04a (bb70832dd42b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bb70832dd42b298d4303fd054bf18a78650ff04a (bb70832dd42b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bb70832dd42b298d4303fd054bf18a78650ff04a (bb70832dd42b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bb70832dd42b298d4303fd054bf18a78650ff04a (bb70832dd42b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5d51332f20b270812376cf8751987e283f30de4a (5d51332f20b2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=497247033eb19f49b7cbdfa68387351b8d34f923 (497247033eb1)