# SYZBOT-8982e75c2878b9ff - Syzbot Bug Report

## Title
WARNING: bad unlock balance in bpf

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=8982e75c2878b9ffeac5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4266f41feaeee2521749ce2cfb52eafd4e2947c5 (bpf: Fix bad unlock balance on freeze_mutex)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (bpf: drop unnecessary bpf_capable() check in BPF_MAP_FREEZE command)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=4266f41feaeee2521749ce2cfb52eafd4e2947c5 (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n1951 (kernel/bpf/syscall.c:1951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5078 (kernel/bpf/syscall.c:5078)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=321a64b328156fd43d3be589c24905a641c7995b#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=321a64b328156fd43d3be589c24905a641c7995b#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/lockdep.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5368 (kernel/locking/lockdep.c:5368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/lockdep.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5711 (kernel/locking/lockdep.c:5711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/mutex.c?id=321a64b328156fd43d3be589c24905a641c7995b#n907 (kernel/locking/mutex.c:907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n1951 (kernel/bpf/syscall.c:1951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5078 (kernel/bpf/syscall.c:5078)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5185 (kernel/bpf/syscall.c:5185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5183 (kernel/bpf/syscall.c:5183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=321a64b328156fd43d3be589c24905a641c7995b#n5183 (kernel/bpf/syscall.c:5183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=321a64b328156fd43d3be589c24905a641c7995b#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=321a64b328156fd43d3be589c24905a641c7995b#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=321a64b328156fd43d3be589c24905a641c7995b (321a64b32815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (c4c84f6fb2c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=321a64b328156fd43d3be589c24905a641c7995b (321a64b32815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=321a64b328156fd43d3be589c24905a641c7995b (321a64b32815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=321a64b328156fd43d3be589c24905a641c7995b (321a64b32815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=321a64b328156fd43d3be589c24905a641c7995b (321a64b32815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=321a64b328156fd43d3be589c24905a641c7995b (321a64b32815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (c4c84f6fb2c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (c4c84f6fb2c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (c4c84f6fb2c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (c4c84f6fb2c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c4c84f6fb2c4dc4c0f5fd927b3c3d3fd28b7030e (c4c84f6fb2c4)