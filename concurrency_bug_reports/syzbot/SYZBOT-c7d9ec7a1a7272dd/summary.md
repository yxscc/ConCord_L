# SYZBOT-c7d9ec7a1a7272dd - Syzbot Bug Report

## Title
KASAN: use-after-free Write in get_block

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: C
- **Crash Count**: inconclusive

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c7d9ec7a1a7272dd71b3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=270ef41094e9fa95273f288d7d785313ceab2ff3 (fs/minix: reject too-large maximum file size)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5d5103595e9e53048bb7e70ee2673c897ab38300 (x86/cpu: Reinitialize IA32_FEAT_CTL MSR on BSP during wakeup)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cc5277fe66cf3ad68f41f1c539b2ef0d5e432974 (x86/resctrl: Fix a NULL vs IS_ERR() static checker warning in rdt_cdp_peer_get())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8e742aa79780b13cd300a42198c1a4cea9c89905 (syscalls: Fix offset type of ksys_ftruncate())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a13b9d0b97211579ea63b96c606de79b963c0f47 (x86/cpu: Use pinning mask for CR4 bits needing to be 0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2c18bd525c47f882f033b0a813ecd09c93e1ecdf (x86/resctrl: Fix memory bandwidth counter width for AMD)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bb5570ad3b54e7930997aec76ab68256d5236d94 (x86/asm/64: Align start of __clear_user() loop to 16-bytes)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=098c7938217dfd5ef61720bb93d08cc836274b55 (Merge tag 'x86_urgent_for_5.8_rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/tip/tip)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n92 (fs/minix/itree_common.c:92)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n191 (fs/minix/itree_common.c:191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n382 (mm/kasan/report.c:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n511 (mm/kasan/report.c:511)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n625 (mm/kasan/common.c:625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n92 (fs/minix/itree_common.c:92)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/itree_common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n191 (fs/minix/itree_common.c:191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/inode.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n376 (fs/minix/inode.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n2013 (fs/buffer.c:2013)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n2063 (fs/buffer.c:2063)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n2122 (fs/buffer.c:2122)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/minix/inode.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n412 (fs/minix/inode.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n3302 (mm/filemap.c:3302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n3431 (mm/filemap.c:3431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n3463 (mm/filemap.c:3463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n1907 (include/linux/fs.h:1907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n484 (fs/read_write.c:484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n497 (fs/read_write.c:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n516 (fs/read_write.c:516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n522 (kernel/acct.c:522)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n174 (kernel/acct.c:174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_pin.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n44 (fs/fs_pin.c:44)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_pin.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n81 (fs/fs_pin.c:81)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n1095 (fs/namespace.c:1095)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n123 (kernel/task_work.c:123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/task_work.h?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n22 (include/linux/task_work.h:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n796 (kernel/exit.c:796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n894 (kernel/exit.c:894)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n2739 (kernel/signal.c:2739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n784 (arch/x86/kernel/signal.c:784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n161 (arch/x86/entry/common.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n196 (arch/x86/entry/common.c:196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n279 (arch/x86/entry/common.c:279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=12bf0b632ed090358cbf03e323e5342212d0b2e4#n305 (arch/x86/entry/common.c:305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=12bf0b632ed090358cbf03e323e5342212d0b2e4 (12bf0b632ed0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1ae7efb388540adc1653a51a3bc3b2c9cef5ec1a (1ae7efb38854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1ae7efb388540adc1653a51a3bc3b2c9cef5ec1a (1ae7efb38854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8c1684bb81f173543599f1848c29a2a3b1ee5907 (8c1684bb81f1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8c1684bb81f173543599f1848c29a2a3b1ee5907 (8c1684bb81f1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=12bf0b632ed090358cbf03e323e5342212d0b2e4 (12bf0b632ed0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4a21185cda0fbb860580eeeb4f1a70a9cda332a4 (4a21185cda0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ac935d22736659be734251247dcc6f444fb98972 (ac935d227366)