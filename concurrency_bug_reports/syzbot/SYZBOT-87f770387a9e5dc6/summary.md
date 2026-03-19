# SYZBOT-87f770387a9e5dc6 - Syzbot Bug Report

## Title
KCSAN: data-race in sk_psock_drop / unix_stream_sendmsg

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=87f770387a9e5dc6b79b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1311 (net/core/skmsg.c:1311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skmsg.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n896 (net/core/skmsg.c:896)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skmsg.h?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n506 (include/linux/skmsg.h:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n185 (net/core/sock_map.c:185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n426 (net/core/sock_map.c:426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n439 (net/core/sock_map.c:439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1608 (net/core/sock_map.c:1608)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1623 (net/core/sock_map.c:1623)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock_map.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1684 (net/core/sock_map.c:1684)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1183 (net/unix/af_unix.c:1183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n662 (net/socket.c:662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1455 (net/socket.c:1455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n469 (fs/file_table.c:469)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n574 (fs/file_table.c:574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1509 (fs/open.c:1509)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1494 (fs/open.c:1494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n1494 (fs/open.c:1494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n4 (arch/x86/include/generated/asm/syscalls_64.h:4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/unix/af_unix.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2480 (net/unix/af_unix.c:2480)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n727 (net/socket.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n742 (net/socket.c:742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2592 (net/socket.c:2592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2646 (net/socket.c:2646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2678 (net/socket.c:2678)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2683 (net/socket.c:2683)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2681 (net/socket.c:2681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n2681 (net/socket.c:2681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n47 (arch/x86/include/generated/asm/syscalls_64.h:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=23b0f90ba871f096474e1c27c3d14f455189d2d9#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=23b0f90ba871f096474e1c27c3d14f455189d2d9 (23b0f90ba871)