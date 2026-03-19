# SYZBOT-ab0ad25088673470 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in ocfs2_listxattr

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=ab0ad25088673470d2d9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2a4f33430e96d0bebfa37b1d586098f61f030b06 (ocfs2: validate inline xattr size and entry count in ocfs2_xattr_ibody_list)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=3812f8fa7c830f95cb7daa0c9c9f27cc73c69469 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=3812f8fa7c830f95cb7daa0c9c9f27cc73c69469 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=3812f8fa7c830f95cb7daa0c9c9f27cc73c69469 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=3812f8fa7c830f95cb7daa0c9c9f27cc73c69469 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=db9030a787e327b80583582aa8114a37c4c35d38 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git for-kernelci)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/ocfs2_fs.h?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n1114 (fs/ocfs2/ocfs2_fs.h:1114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n934 (fs/ocfs2/xattr.c:934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n982 (fs/ocfs2/xattr.c:982)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n1044 (fs/ocfs2/xattr.c:1044)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/stacktrace.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n499 (arch/arm64/kernel/stacktrace.c:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/mm/kasan/report.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n378 (mm/kasan/report.c:378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/mm/kasan/report.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n482 (mm/kasan/report.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/mm/kasan/report.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n595 (mm/kasan/report.c:595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/mm/kasan/report_generic.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n378 (mm/kasan/report_generic.c:378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/ocfs2_fs.h?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n1114 (fs/ocfs2/ocfs2_fs.h:1114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n934 (fs/ocfs2/xattr.c:934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n982 (fs/ocfs2/xattr.c:982)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/ocfs2/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n1044 (fs/ocfs2/xattr.c:1044)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n493 (fs/xattr.c:493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/overlayfs/xattrs.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n123 (fs/overlayfs/xattrs.c:123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n493 (fs/xattr.c:493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n924 (fs/xattr.c:924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n958 (fs/xattr.c:958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n988 (fs/xattr.c:988)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n1001 (fs/xattr.c:1001)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n998 (fs/xattr.c:998)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/fs/xattr.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n998 (fs/xattr.c:998)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n35 (arch/arm64/kernel/syscall.c:35)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n49 (arch/arm64/kernel/syscall.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n132 (arch/arm64/kernel/syscall.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n151 (arch/arm64/kernel/syscall.c:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n746 (arch/arm64/kernel/entry-common.c:746)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n765 (arch/arm64/kernel/entry-common.c:765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry.S?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05#n596 (arch/arm64/kernel/entry.S:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (e424ed997df8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (e424ed997df8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (e424ed997df8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (e424ed997df8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=e424ed997df8fcdffe2b9dfa5c09ca9319830c05 (e424ed997df8)