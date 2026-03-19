# SYZBOT-39b64425f91b5aab - Syzbot Bug Report

## Title
KASAN: use-after-free Write in bpf_link_put

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=39b64425f91b5aab714d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=138c67677ff5ac0bce7131033c39d52a81e87a60 (bpf: Fix use-after-free of bpf_link when priming half-fails)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/asm-generic/atomic-instrumented.h?id=3dbb5b5040c396274a253b607289748f39a680a0#n1557 (include/asm-generic/atomic-instrumented.h:1557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n2255 (kernel/bpf/syscall.c:2255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n382 (mm/kasan/report.c:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n511 (mm/kasan/report.c:511)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n625 (mm/kasan/common.c:625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/generic.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n187 (mm/kasan/generic.c:187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/generic.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n193 (mm/kasan/generic.c:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/asm-generic/atomic-instrumented.h?id=3dbb5b5040c396274a253b607289748f39a680a0#n1557 (include/asm-generic/atomic-instrumented.h:1557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n2255 (kernel/bpf/syscall.c:2255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n2270 (kernel/bpf/syscall.c:2270)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/fs/file_table.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/task_work.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n123 (kernel/task_work.c:123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/tracehook.h?id=3dbb5b5040c396274a253b607289748f39a680a0#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n165 (arch/x86/entry/common.c:165)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n196 (arch/x86/entry/common.c:196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n279 (arch/x86/entry/common.c:279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n305 (arch/x86/entry/common.c:305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n49 (mm/kasan/common.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n57 (mm/kasan/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n495 (mm/kasan/common.c:495)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n468 (mm/kasan/common.c:468)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n3551 (mm/slab.c:3551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=3dbb5b5040c396274a253b607289748f39a680a0#n555 (include/linux/slab.h:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=3dbb5b5040c396274a253b607289748f39a680a0#n669 (include/linux/slab.h:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/cgroup.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n894 (kernel/bpf/cgroup.c:894)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n3765 (kernel/bpf/syscall.c:3765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n4041 (kernel/bpf/syscall.c:4041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n49 (mm/kasan/common.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n57 (mm/kasan/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n317 (mm/kasan/common.c:317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n456 (mm/kasan/common.c:456)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n3426 (mm/slab.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n3757 (mm/slab.c:3757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/cgroup.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n906 (kernel/bpf/cgroup.c:906)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n3765 (kernel/bpf/syscall.c:3765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n4041 (kernel/bpf/syscall.c:4041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=3dbb5b5040c396274a253b607289748f39a680a0#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=3dbb5b5040c396274a253b607289748f39a680a0 (3dbb5b5040c3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=449e14bfdb83bf772200840a7ac4dcc1d7cacf54 (449e14bfdb83)