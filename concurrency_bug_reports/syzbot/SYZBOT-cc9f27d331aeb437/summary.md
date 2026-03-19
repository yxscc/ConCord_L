# SYZBOT-cc9f27d331aeb437 - Syzbot Bug Report

## Title
KCSAN: data-race in unix_dgram_sendmsg / unix_release_sock

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=cc9f27d331aeb4378a7aa6bc5777f9cbb99ce228
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a494bd642d9120648b06bb7d28ce6d05f55a7819 (net/af_unix: fix a data-race in unix_dgram_sendmsg / unix_release_sock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n558 (net/unix/af_unix.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n859 (net/unix/af_unix.c:859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n599 (net/socket.c:599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n1258 (net/socket.c:1258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n313 (fs/file_table.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n164 (kernel/task_work.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n189 (include/linux/tracehook.h:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n175 (kernel/entry/common.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n209 (kernel/entry/common.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n291 (kernel/entry/common.c:291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n302 (kernel/entry/common.c:302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n189 (net/unix/af_unix.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n1712 (net/unix/af_unix.c:1712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2490 (net/socket.c:2490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2519 (net/socket.c:2519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2 (8ecfa36cd4db)