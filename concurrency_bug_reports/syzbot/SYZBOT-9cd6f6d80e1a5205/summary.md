# SYZBOT-9cd6f6d80e1a5205 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in mon_bin_vma_fault

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9cd6f6d80e1a5205f2f6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=46eb14a6e1585d99c1b9f58d0e7389082a5f466b (USB: fix usbmon BUG trigger)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/usb/mon/mon_bin.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1238 (drivers/usb/mon/mon_bin.c:1238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/usb/mon/mon_bin.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1238 (drivers/usb/mon/mon_bin.c:1238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3196 (mm/memory.c:3196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3606 (mm/memory.c:3606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3706 (mm/memory.c:3706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3937 (mm/memory.c:3937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n4061 (mm/memory.c:4061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n4098 (mm/memory.c:4098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n502 (mm/gup.c:502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n699 (mm/gup.c:699)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1216 (mm/gup.c:1216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1266 (mm/gup.c:1266)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n2226 (include/linux/mm.h:2226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n338 (mm/util.c:338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1533 (mm/mmap.c:1533)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1491 (mm/mmap.c:1491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/sys_x86_64.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n100 (arch/x86/kernel/sys_x86_64.c:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/sys_x86_64.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n91 (arch/x86/kernel/sys_x86_64.c:91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3610 (mm/slab.c:3610)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n499 (include/linux/slab.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n688 (include/linux/slab.h:688)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/usb/mon/mon_bin.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n703 (drivers/usb/mon/mon_bin.c:703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/char_dev.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n417 (fs/char_dev.c:417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n752 (fs/open.c:752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n866 (fs/open.c:866)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3379 (fs/namei.c:3379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3519 (fs/namei.c:3519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3554 (fs/namei.c:3554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1059 (fs/open.c:1059)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1077 (fs/open.c:1077)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1072 (fs/open.c:1072)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3488 (mm/slab.c:3488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n3803 (mm/slab.c:3803)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/usb/mon/mon_bin.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n1040 (drivers/usb/mon/mon_bin.c:1040)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n46 (fs/ioctl.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n686 (fs/ioctl.c:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n701 (fs/ioctl.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=beacbc68ac3e23821a681adb30b45dc55b17488d#n692 (fs/ioctl.c:692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=beacbc68ac3e23821a681adb30b45dc55b17488d (beacbc68ac3e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=464e1d5f23cca236b930ef068c328a64cab78fb1 (464e1d5f23cc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=990b6a07d18cb30a66db3d18ab7d953806237e6a (990b6a07d18c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=0e08c463db387a2adcb0243b15ab868a73f87807 (0e08c463db38)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=0e08c463db387a2adcb0243b15ab868a73f87807 (0e08c463db38)