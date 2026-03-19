# SYZBOT-6a023cb2262c7930 - Syzbot Bug Report

## Title
possible deadlock in ovl_dir_real_file

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6a023cb2262c79301432
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b854cc659dcb80f172cb35dbedc15d39d49c383f (ovl: avoid deadlock on directory ioctl)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n773 (include/linux/fs.h:773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/readdir.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n886 (fs/overlayfs/readdir.c:886)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n773 (include/linux/fs.h:773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n530 (fs/overlayfs/file.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n569 (fs/overlayfs/file.c:569)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n412 (fs/namespace.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n773 (include/linux/fs.h:773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n530 (fs/overlayfs/file.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n569 (fs/overlayfs/file.c:569)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n4670 (kernel/locking/lockdep.c:4670)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n5442 (kernel/locking/lockdep.c:5442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1406 (kernel/locking/rwsem.c:1406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n773 (include/linux/fs.h:773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/readdir.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n886 (fs/overlayfs/readdir.c:886)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n136 (fs/overlayfs/file.c:136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n499 (fs/overlayfs/file.c:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n545 (fs/overlayfs/file.c:545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n569 (fs/overlayfs/file.c:569)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n48 (fs/ioctl.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n753 (fs/ioctl.c:753)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n739 (fs/ioctl.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6642d600b541b81931fb1ab0c041b0d68f77be7e (6642d600b541)