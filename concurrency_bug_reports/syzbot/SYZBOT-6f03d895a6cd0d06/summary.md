# SYZBOT-6f03d895a6cd0d06 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in io_uring_setup

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6f03d895a6cd0d06187f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=044c1ab399afbe9f2ebef49a3204ef1509826dc7 (io_uring: don't touch ctx in setup after ring fd install)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3842 (fs/io_uring.c:3842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3881 (fs/io_uring.c:3881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5a1e843c66fa6438f389045981c37e4073917641#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5a1e843c66fa6438f389045981c37e4073917641#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=5a1e843c66fa6438f389045981c37e4073917641#n374 (mm/kasan/report.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=5a1e843c66fa6438f389045981c37e4073917641#n506 (mm/kasan/report.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n634 (mm/kasan/common.c:634)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=5a1e843c66fa6438f389045981c37e4073917641#n132 (mm/kasan/generic_report.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3842 (fs/io_uring.c:3842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3881 (fs/io_uring.c:3881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3894 (fs/io_uring.c:3894)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3891 (fs/io_uring.c:3891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3891 (fs/io_uring.c:3891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n69 (mm/kasan/common.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n77 (mm/kasan/common.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n510 (mm/kasan/common.c:510)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n483 (mm/kasan/common.c:483)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n524 (mm/kasan/common.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3550 (mm/slab.c:3550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=5a1e843c66fa6438f389045981c37e4073917641#n556 (include/linux/slab.h:556)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=5a1e843c66fa6438f389045981c37e4073917641#n690 (include/linux/slab.h:690)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n393 (fs/io_uring.c:393)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3811 (fs/io_uring.c:3811)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3881 (fs/io_uring.c:3881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3894 (fs/io_uring.c:3894)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3891 (fs/io_uring.c:3891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3891 (fs/io_uring.c:3891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n69 (mm/kasan/common.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n77 (mm/kasan/common.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n332 (mm/kasan/common.c:332)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n471 (mm/kasan/common.c:471)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n480 (mm/kasan/common.c:480)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3425 (mm/slab.c:3425)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3552 (fs/io_uring.c:3552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3592 (fs/io_uring.c:3592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=5a1e843c66fa6438f389045981c37e4073917641#n3600 (fs/io_uring.c:3600)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=5a1e843c66fa6438f389045981c37e4073917641#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=5a1e843c66fa6438f389045981c37e4073917641#n313 (fs/file_table.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=5a1e843c66fa6438f389045981c37e4073917641#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=5a1e843c66fa6438f389045981c37e4073917641#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n163 (arch/x86/entry/common.c:163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n194 (arch/x86/entry/common.c:194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n274 (arch/x86/entry/common.c:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a1e843c66fa6438f389045981c37e4073917641#n300 (arch/x86/entry/common.c:300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5a1e843c66fa6438f389045981c37e4073917641 (5a1e843c66fa)