# SYZBOT-e5f3c9783e7048a7 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in snd_timer_user_info_compat

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e5f3c9783e7048a74233054febbe9f1bdf54b6da
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=79fb0518fec8c8b4ea7f1729f54f293724b3dbb0 (ALSA: timer: Add missing mutex lock for compat ioctls)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer_compat.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n71 (sound/core/timer_compat.c:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer_compat.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n71 (sound/core/timer_compat.c:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer_compat.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n160 (sound/core/timer_compat.c:160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/compat_ioctl.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1593 (fs/compat_ioctl.c:1593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/compat_ioctl.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1540 (fs/compat_ioctl.c:1540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n329 (arch/x86/entry/common.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n391 (arch/x86/entry/common.c:391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64_compat.S?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n124 (arch/x86/entry/entry_64_compat.S:124)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/stacktrace.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n59 (arch/x86/kernel/stacktrace.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n3627 (mm/slab.c:3627)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n493 (include/linux/slab.h:493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n666 (include/linux/slab.h:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n108 (sound/core/timer.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n253 (sound/core/timer.c:253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1655 (sound/core/timer.c:1655)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1918 (sound/core/timer.c:1918)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1948 (sound/core/timer.c:1948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer_compat.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n156 (sound/core/timer_compat.c:156)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/compat_ioctl.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1593 (fs/compat_ioctl.c:1593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/compat_ioctl.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1540 (fs/compat_ioctl.c:1540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n329 (arch/x86/entry/common.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n391 (arch/x86/entry/common.c:391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64_compat.S?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n124 (arch/x86/entry/entry_64_compat.S:124)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/stacktrace.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n59 (arch/x86/kernel/stacktrace.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n3503 (mm/slab.c:3503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n3820 (mm/slab.c:3820)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n374 (sound/core/timer.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1645 (sound/core/timer.c:1645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1918 (sound/core/timer.c:1918)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1948 (sound/core/timer.c:1948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/timer_compat.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n156 (sound/core/timer_compat.c:156)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/compat_ioctl.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1593 (fs/compat_ioctl.c:1593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/compat_ioctl.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n1540 (fs/compat_ioctl.c:1540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n329 (arch/x86/entry/common.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n391 (arch/x86/entry/common.c:391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64_compat.S?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9#n124 (arch/x86/entry/entry_64_compat.S:124)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9 (33d930e59a98)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=33d930e59a98fa10a0db9f56c7fa2f21a4aef9b9 (33d930e59a98)