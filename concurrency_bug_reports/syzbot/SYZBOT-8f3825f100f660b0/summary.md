# SYZBOT-8f3825f100f660b0 - Syzbot Bug Report

## Title
general protection fault in __bch2_err_trace

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 2
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=8f3825f100f660b04204
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=f4d93013d06d30718c19708c8477bab9670fd889 (bcachefs: error_throw counter)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/bcachefs/bcachefs.h?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n1150 (fs/bcachefs/bcachefs.h:1150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/bcachefs/super.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n2546 (fs/bcachefs/super.c:2546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/bcachefs/fs.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n2430 (fs/bcachefs/fs.c:2430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/super.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n1815 (fs/super.c:1815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n3805 (fs/namespace.c:3805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n4133 (fs/namespace.c:4133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n4344 (fs/namespace.c:4344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/namespace.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n4321 (fs/namespace.c:4321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/syscall_64.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/syscall_64.c?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/bcachefs/bcachefs.h?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52#n1150 (fs/bcachefs/bcachefs.h:1150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52 (afec768a6a8f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52 (afec768a6a8f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=449c2b302c8e200558619821ced46cc13cdb9aa6 (449c2b302c8e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=51a24b7deaae5c3561965f5b4b27bb9d686add1c (51a24b7deaae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=51a24b7deaae5c3561965f5b4b27bb9d686add1c (51a24b7deaae)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe (cec1e6e5d1ab)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8b789f2b7602a818e7c7488c74414fae21392b63 (8b789f2b7602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5aca7966d2a7255ba92fd5e63268dd767b223aa5 (5aca7966d2a7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=46a51f4f5edade43ba66b3c151f0e25ec8b69cb6 (46a51f4f5eda)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cd64d4f92683afa691a6b83dcad5adfb2165ed0 (5cd64d4f9268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cd64d4f92683afa691a6b83dcad5adfb2165ed0 (5cd64d4f9268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c8ed9b5c02a5ceb3d8244f3862a7e64cf0b5648e (c8ed9b5c02a5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c8ed9b5c02a5ceb3d8244f3862a7e64cf0b5648e (c8ed9b5c02a5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=08b06c30a44555a8b1d14950e4462a52bfa0758b (08b06c30a445)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=08b06c30a44555a8b1d14950e4462a52bfa0758b (08b06c30a445)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e6b9dce0aeeb91dfc0974ab87f02454e24566182 (e6b9dce0aeeb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5c3b3264e5858813632031ba58bcd6e1eeb3b214 (5c3b3264e585)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=11e7861d680c3757eab18ec0a474ff680e007dc4 (11e7861d680c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=39f90c1967215375f7d87b81d14b0f3ed6b40c29 (39f90c196721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=39f90c1967215375f7d87b81d14b0f3ed6b40c29 (39f90c196721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=39f90c1967215375f7d87b81d14b0f3ed6b40c29 (39f90c196721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52 (afec768a6a8f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52 (afec768a6a8f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52 (afec768a6a8f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=afec768a6a8fe7fb02a08ffce5f2f556f51d4b52 (afec768a6a8f)