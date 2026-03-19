# SYZBOT-97522333291430dd - Syzbot Bug Report

## Title
KCSAN: data-race in bpf_percpu_array_update / bpf_percpu_array_update (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=97522333291430dd277f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6a86b5b5cd76d2734304a0173f5f01aa8aa2025e (bpf: Annotate bpf_long_memcpy with data_race)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=727dbda16b83600379061c4ca8270ef3e2f51922#n428 (include/linux/bpf.h:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=727dbda16b83600379061c4ca8270ef3e2f51922#n441 (include/linux/bpf.h:441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=727dbda16b83600379061c4ca8270ef3e2f51922#n464 (include/linux/bpf.h:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/arraymap.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n380 (kernel/bpf/arraymap.c:380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n175 (kernel/bpf/syscall.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n1749 (kernel/bpf/syscall.c:1749)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n4648 (kernel/bpf/syscall.c:4648)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n5241 (kernel/bpf/syscall.c:5241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n5239 (kernel/bpf/syscall.c:5239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n5239 (kernel/bpf/syscall.c:5239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=727dbda16b83600379061c4ca8270ef3e2f51922#n428 (include/linux/bpf.h:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=727dbda16b83600379061c4ca8270ef3e2f51922#n441 (include/linux/bpf.h:441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bpf.h?id=727dbda16b83600379061c4ca8270ef3e2f51922#n464 (include/linux/bpf.h:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/arraymap.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n380 (kernel/bpf/arraymap.c:380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n175 (kernel/bpf/syscall.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n1749 (kernel/bpf/syscall.c:1749)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n4648 (kernel/bpf/syscall.c:4648)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n5241 (kernel/bpf/syscall.c:5241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n5239 (kernel/bpf/syscall.c:5239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n5239 (kernel/bpf/syscall.c:5239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=727dbda16b83600379061c4ca8270ef3e2f51922#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=727dbda16b83600379061c4ca8270ef3e2f51922 (727dbda16b83)