# SYZBOT-5a486fef3de40e0d - Syzbot Bug Report

## Title
KCSAN: data-race in __se_sys_io_uring_register / io_sqe_files_register (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=5a486fef3de40e0d8c76
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e358e09a894dbcd51fdbbcf62bec1df249915834 (io_uring: protect register tracing)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rsrc.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n713 (io_uring/rsrc.c:713)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n403 (io_uring/register.c:403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n611 (io_uring/register.c:611)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n591 (io_uring/register.c:591)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n591 (io_uring/register.c:591)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n428 (arch/x86/include/generated/asm/syscalls_64.h:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n613 (io_uring/register.c:613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n591 (io_uring/register.c:591)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/register.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n591 (io_uring/register.c:591)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n428 (arch/x86/include/generated/asm/syscalls_64.h:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2d5404caa8c7bb5c4e0435f94b28834ae5456623 (2d5404caa8c7)