# SYZBOT-c45f79b4e5e940da - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tls_tx_records

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c45f79b4e5e940da28a9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d829e9c4112b52f4f00195900fd4c685f61365ab (tls: convert to generic sk_msg interface)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_sw.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n365 (net/tls/tls_sw.c:365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n433 (mm/kasan/report.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_sw.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n365 (net/tls/tls_sw.c:365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_sw.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n1552 (net/tls/tls_sw.c:1552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_main.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n278 (net/tls/tls_main.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/af_inet.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n428 (net/ipv4/af_inet.c:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/af_inet6.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n458 (net/ipv6/af_inet6.c:458)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n579 (net/socket.c:579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n1141 (net/socket.c:1141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n278 (fs/file_table.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n309 (fs/file_table.c:309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/task_work.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/tracehook.h?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n193 (include/linux/tracehook.h:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n166 (arch/x86/entry/common.c:166)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n197 (arch/x86/entry/common.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n268 (arch/x86/entry/common.c:268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n293 (arch/x86/entry/common.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n553 (mm/kasan/kasan.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n3718 (mm/slab.c:3718)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n3727 (mm/slab.c:3727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n518 (include/linux/slab.h:518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n707 (include/linux/slab.h:707)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_sw.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n653 (net/tls/tls_sw.c:653)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_sw.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n727 (net/tls/tls_sw.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/af_inet.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n798 (net/ipv4/af_inet.c:798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n621 (net/socket.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n631 (net/socket.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n1788 (net/socket.c:1788)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n1800 (net/socket.c:1800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n1796 (net/socket.c:1796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n1796 (net/socket.c:1796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n448 (mm/kasan/kasan.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n460 (mm/kasan/kasan.c:460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n521 (mm/kasan/kasan.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n528 (mm/kasan/kasan.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n3498 (mm/slab.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n3813 (mm/slab.c:3813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tls/tls_sw.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n417 (net/tls/tls_sw.c:417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/crypto/internal/aead.h?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n75 (include/crypto/internal/aead.h:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/pcrypt.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n123 (crypto/pcrypt.c:123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/padata.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n349 (kernel/padata.c:349)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n2153 (kernel/workqueue.c:2153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n2296 (kernel/workqueue.c:2296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n246 (kernel/kthread.c:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422#n413 (arch/x86/entry/entry_64.S:413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1042caa79e9351b81ed19dc8d2d7fd6ff51a4422 (1042caa79e93)