# SYZBOT-12a3fcd1493ec658 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in snd_pcm_oss_release

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=12a3fcd1493ec6585007
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=77f4689de17c0887775bb77896f4cc11a39bf848 (fix regression in "epoll: Keep a reference on files added to the check list")
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2367 (sound/core/oss/pcm_oss.c:2367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2361 (sound/core/oss/pcm_oss.c:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2548 (sound/core/oss/pcm_oss.c:2548)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2367 (sound/core/oss/pcm_oss.c:2367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2361 (sound/core/oss/pcm_oss.c:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2548 (sound/core/oss/pcm_oss.c:2548)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/file_table.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/task_work.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n141 (kernel/task_work.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/tracehook.h?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n140 (kernel/entry/common.c:140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n167 (kernel/entry/common.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n242 (kernel/entry/common.c:242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n3550 (mm/slab.c:3550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n554 (include/linux/slab.h:554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n666 (include/linux/slab.h:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2389 (sound/core/oss/pcm_oss.c:2389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2491 (sound/core/oss/pcm_oss.c:2491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2455 (sound/core/oss/pcm_oss.c:2455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/sound_core.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n593 (sound/sound_core.c:593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/char_dev.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n414 (fs/char_dev.c:414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n817 (fs/open.c:817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n3251 (fs/namei.c:3251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n3368 (fs/namei.c:3368)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namei.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n3395 (fs/namei.c:3395)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n1168 (fs/open.c:1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n1184 (fs/open.c:1184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n1200 (fs/open.c:1200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n1195 (fs/open.c:1195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/open.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n1195 (fs/open.c:1195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n3418 (mm/slab.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2371 (sound/core/oss/pcm_oss.c:2371)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2361 (sound/core/oss/pcm_oss.c:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/sound/core/oss/pcm_oss.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n2548 (sound/core/oss/pcm_oss.c:2548)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/file_table.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/task_work.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n141 (kernel/task_work.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/tracehook.h?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n140 (kernel/entry/common.c:140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n167 (kernel/entry/common.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95#n242 (kernel/entry/common.c:242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f37be72473a007d5d66c52f6cdf43fc8c0961f95 (f37be72473a0)