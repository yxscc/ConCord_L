# SYZBOT-25554ab865a12b51 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in bpf_cgroup_storage_release

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=25554ab865a12b51c66f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=82c018d734a7aa24a9ac8f33f610c55923fb6911 (Merge branch 'bpf-cgroup-local-storage')
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/spinlock_debug.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n83 (kernel/locking/spinlock_debug.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/spinlock_debug.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n112 (kernel/locking/spinlock_debug.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/spinlock_debug.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n83 (kernel/locking/spinlock_debug.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/spinlock_debug.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n112 (kernel/locking/spinlock_debug.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/spinlock_api_smp.h?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n136 (include/linux/spinlock_api_smp.h:136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/locking/spinlock.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n168 (kernel/locking/spinlock.c:168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/spinlock.h?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n315 (include/linux/spinlock.h:315)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/local_storage.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n276 (kernel/bpf/local_storage.c:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n961 (kernel/bpf/syscall.c:961)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n1414 (kernel/bpf/syscall.c:1414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2338 (kernel/bpf/syscall.c:2338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2300 (kernel/bpf/syscall.c:2300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2300 (kernel/bpf/syscall.c:2300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n3663 (mm/slab.c:3663)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/linux/slab.h?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n551 (include/linux/slab.h:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/local_storage.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n209 (kernel/bpf/local_storage.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n129 (kernel/bpf/syscall.c:129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n481 (kernel/bpf/syscall.c:481)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2323 (kernel/bpf/syscall.c:2323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2300 (kernel/bpf/syscall.c:2300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2300 (kernel/bpf/syscall.c:2300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/kasan.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/slab.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/local_storage.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n234 (kernel/bpf/local_storage.c:234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/bpf/syscall.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n290 (kernel/bpf/syscall.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/workqueue.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2153 (kernel/workqueue.c:2153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/workqueue.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n2296 (kernel/workqueue.c:2296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/kthread.c?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n246 (kernel/kthread.c:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/entry_64.S?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e (fc2a3b5dd618)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=fc2a3b5dd618c93bb8c9e6b61ea271de766ff53e (fc2a3b5dd618)