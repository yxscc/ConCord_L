# SYZBOT-4090700a4f13fcca - Syzbot Bug Report

## Title
KASAN: use-after-free Read in snd_pcm_oss_get_formats

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=4090700a4f13fccaf648
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=01c0b4265cc16bc1f43f475c5944c55c10d5768f (ALSA: pcm: Fix UAF in snd_pcm_oss_get_formats())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/sound/pcm_params.h?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n141 (include/sound/pcm_params.h:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1770 (sound/core/oss/pcm_oss.c:1770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/sound/pcm_params.h?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n141 (include/sound/pcm_params.h:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1770 (sound/core/oss/pcm_oss.c:1770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1784 (sound/core/oss/pcm_oss.c:1784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n2515 (sound/core/oss/pcm_oss.c:2515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n552 (mm/kasan/kasan.c:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n3607 (mm/slab.c:3607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n512 (include/linux/slab.h:512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1760 (sound/core/oss/pcm_oss.c:1760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1784 (sound/core/oss/pcm_oss.c:1784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n2515 (sound/core/oss/pcm_oss.c:2515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n520 (mm/kasan/kasan.c:520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n527 (mm/kasan/kasan.c:527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n3485 (mm/slab.c:3485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n3800 (mm/slab.c:3800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1766 (sound/core/oss/pcm_oss.c:1766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n1784 (sound/core/oss/pcm_oss.c:1784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/oss/pcm_oss.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n2515 (sound/core/oss/pcm_oss.c:2515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1b88accf6a659c46d5c8e68912896f112bf882bb#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1b88accf6a659c46d5c8e68912896f112bf882bb (1b88accf6a65)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1b88accf6a659c46d5c8e68912896f112bf882bb (1b88accf6a65)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1b88accf6a659c46d5c8e68912896f112bf882bb (1b88accf6a65)