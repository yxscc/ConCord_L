# SYZBOT-625ce3bb7835b63f - Syzbot Bug Report

## Title
KASAN: use-after-free Write in io_submit_sqes

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=625ce3bb7835b63f7f3d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cb8a8ae310741d743fd02982307797f6a126f614 (io_uring: drop req/tctx io_identity separately)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/instrumented.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n101 (include/linux/instrumented.h:101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/asm-generic/atomic-instrumented.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n142 (include/asm-generic/atomic-instrumented.h:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/refcount.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n193 (include/linux/refcount.h:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/refcount.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n250 (include/linux/refcount.h:250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/refcount.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n267 (include/linux/refcount.h:267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6700 (fs/io_uring.c:6700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6774 (fs/io_uring.c:6774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n385 (mm/kasan/report.c:385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n545 (mm/kasan/report.c:545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n562 (mm/kasan/report.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n186 (mm/kasan/generic.c:186)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n192 (mm/kasan/generic.c:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/instrumented.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n101 (include/linux/instrumented.h:101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/asm-generic/atomic-instrumented.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n142 (include/asm-generic/atomic-instrumented.h:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/refcount.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n193 (include/linux/refcount.h:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/refcount.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n250 (include/linux/refcount.h:250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/refcount.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n267 (include/linux/refcount.h:267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6700 (fs/io_uring.c:6700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6774 (fs/io_uring.c:6774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n9159 (fs/io_uring.c:9159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n552 (include/linux/slab.h:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n9638 (fs/io_uring.c:9638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n9874 (fs/io_uring.c:9874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n9924 (fs/io_uring.c:9924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n1544 (mm/slub.c:1544)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n1577 (mm/slub.c:1577)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n3140 (mm/slub.c:3140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slub.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n4122 (mm/slub.c:4122)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n1380 (fs/io_uring.c:1380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n1492 (fs/io_uring.c:1492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n1505 (fs/io_uring.c:1505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n5999 (fs/io_uring.c:5999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6448 (fs/io_uring.c:6448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6542 (fs/io_uring.c:6542)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n6784 (fs/io_uring.c:6784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n9159 (fs/io_uring.c:9159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=b49976d8ef6448e86a7fda6a86f64867942b442d#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b49976d8ef6448e86a7fda6a86f64867942b442d (b49976d8ef64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b49976d8ef6448e86a7fda6a86f64867942b442d (b49976d8ef64)