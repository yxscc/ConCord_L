# SYZBOT-0789a72b46fd9143 - Syzbot Bug Report

## Title
KCSAN: data-race in tomoyo_domain_quota_is_ok / tomoyo_merge_path_acl (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0789a72b46fd91431bd8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5797e861e402fff2bedce4ec8b7c89f4248b6073 (tomoyo: ignore data race while checking quota)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n372 (security/tomoyo/file.c:372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/domain.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n131 (security/tomoyo/domain.c:131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n398 (security/tomoyo/file.c:398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1022 (security/tomoyo/file.c:1022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1152 (security/tomoyo/common.c:1152)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n2042 (security/tomoyo/common.c:2042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n2103 (security/tomoyo/common.c:2103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n168 (security/tomoyo/file.c:168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n587 (security/tomoyo/file.c:587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n780 (security/tomoyo/file.c:780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/tomoyo.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n313 (security/tomoyo/tomoyo.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1576 (security/security.c:1576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n804 (fs/open.c:804)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n931 (fs/open.c:931)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n3254 (fs/namei.c:3254)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n3371 (fs/namei.c:3371)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n3398 (fs/namei.c:3398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1172 (fs/open.c:1172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1188 (fs/open.c:1188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1204 (fs/open.c:1204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1199 (fs/open.c:1199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1199 (fs/open.c:1199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/util.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1064 (security/tomoyo/util.c:1064)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/common.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n2089 (security/tomoyo/common.c:2089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n235 (security/tomoyo/file.c:235)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/file.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n734 (security/tomoyo/file.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/tomoyo/tomoyo.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n342 (security/tomoyo/tomoyo.c:342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n1153 (security/security.c:1153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n578 (fs/open.c:578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n621 (fs/open.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n634 (fs/open.c:634)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n631 (fs/open.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n631 (fs/open.c:631)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=291009f656e8eaebbdfd3a8d99f6b190a9ce9deb (291009f656e8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd86e7fa07a3ec33c92c957ea7b642c4702516a0 (dd86e7fa07a3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e1ae4b0be15891faf46d390e9f3dc9bd71a8cae1 (e1ae4b0be158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e609571b5ffa3528bf85292de1ceaddac342bc1c (e609571b5ffa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7c53f6b671f4aba70ff15e1b05148b10d58c2837 (7c53f6b671f4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f6e1ea19649216156576aeafa784e3b4cee45549 (f6e1ea196492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=139711f033f636cc78b6aaf7363252241b9698ef (139711f033f6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8653b778e454a7708847aeafe689bce07aeeb94e (8653b778e454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d5beb3140f91b1c8a3d41b14d729aefa4dcc58bc (d5beb3140f91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=27bba9c532a8d21050b94224ffd310ad0058c353 (27bba9c532a8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c4d6fe7311762f2e03b3c27ad38df7c40c80cc93 (c4d6fe731176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6ad4bf6ea1609fb539a62f10fca87ddbd53a0315 (6ad4bf6ea160)