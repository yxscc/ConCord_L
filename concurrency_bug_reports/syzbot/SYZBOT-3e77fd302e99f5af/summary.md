# SYZBOT-3e77fd302e99f5af - Syzbot Bug Report

## Title
KCSAN: data-race in io_submit_sqes / io_uring_show_fdinfo

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3e77fd302e99f5af9394
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f024d3a8ded0d8d2129ae123d7a5305c29ca44ce (io_uring/fdinfo: annotate racy sq/cq head/tail reads)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n2286 (io_uring/io_uring.c:2286)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n2339 (io_uring/io_uring.c:2339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/sqpoll.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n189 (io_uring/sqpoll.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/sqpoll.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n312 (io_uring/sqpoll.c:312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n153 (arch/x86/kernel/process.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/fdinfo.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n126 (io_uring/fdinfo.c:126)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/fd.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n68 (fs/proc/fd.c:68)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/seq_file.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n111 (fs/seq_file.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/seq_file.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n323 (fs/seq_file.c:323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n387 (fs/read_write.c:387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n400 (fs/read_write.c:400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n410 (fs/read_write.c:410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n408 (fs/read_write.c:408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n408 (fs/read_write.c:408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n9 (arch/x86/include/generated/asm/syscalls_64.h:9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ca91b9500108d4cf083a635c2e11c884d5dd20ea (ca91b9500108)