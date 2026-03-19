# SYZBOT-701037856c25b143 - Syzbot Bug Report

## Title
KCSAN: data-race in __fsnotify_parent / __fsnotify_recalc_mask (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=701037856c25b143f1ad
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=35ceae44742e1101f9d20adadbbbd92c05d7d659 (fsnotify: Avoid data race between fsnotify_recalc_mask() and fsnotify_object_watched())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/mark.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n248 (fs/notify/mark.c:248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/mark.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n286 (fs/notify/mark.c:286)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/mark.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n807 (fs/notify/mark.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fsnotify_backend.h?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n814 (include/linux/fsnotify_backend.h:814)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/inotify/inotify_user.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n620 (fs/notify/inotify/inotify_user.c:620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/inotify/inotify_user.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n647 (fs/notify/inotify/inotify_user.c:647)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/inotify/inotify_user.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n786 (fs/notify/inotify/inotify_user.c:786)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/inotify/inotify_user.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n729 (fs/notify/inotify/inotify_user.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/inotify/inotify_user.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n729 (fs/notify/inotify/inotify_user.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n255 (arch/x86/include/generated/asm/syscalls_64.h:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/fsnotify.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n198 (fs/notify/fsnotify.c:198)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/notify/fsnotify.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n228 (fs/notify/fsnotify.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fsnotify.h?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n96 (include/linux/fsnotify.h:96)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fsnotify.h?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n131 (include/linux/fsnotify.h:131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fsnotify.h?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n401 (include/linux/fsnotify.h:401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n1095 (fs/open.c:1095)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n3774 (fs/namei.c:3774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n3933 (fs/namei.c:3933)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n3960 (fs/namei.c:3960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n1415 (fs/open.c:1415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n1430 (fs/open.c:1430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n1446 (fs/open.c:1446)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n1441 (fs/open.c:1441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n1441 (fs/open.c:1441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n258 (arch/x86/include/generated/asm/syscalls_64.h:258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9 (3efc57369a0c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=11a299a7933e03c83818b431e6a1c53ad387423d (11a299a7933e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=adfc3ded5c33d67e822525f95404ef0becb099b8 (adfc3ded5c33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fdf042df04634248b65dc88dc4913026a9d1776f (fdf042df0463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=88fac17500f4ea49c7bac136cf1b27e7b9980075 (88fac17500f4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1fb918967b56df3262ee984175816f0acb310501 (1fb918967b56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6b0f8db921abf0520081d779876d3a41069dab95 (6b0f8db921ab)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a5dbd76a89423eca9f8de338350f2666aacfb432 (a5dbd76a8942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8400291e289ee6b2bf9779ff1c83a291501f017b (8400291e289e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5437f30d3458ad36e83ab96088d490ebfee844d8 (5437f30d3458)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=66ebbdfdeb093e097399b1883390079cd4c3022b (66ebbdfdeb09)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=720261cfc7329406a50c2a8536e0039b9dd9a4e5 (720261cfc732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5e0497553643b6c6acd16c389afb9cec210f4ea9 (5e0497553643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4376e966ecb78c520b0faf239d118ecfab42a119 (4376e966ecb7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=795c58e4c7fc6163d8fb9f2baa86cfe898fa4b19 (795c58e4c7fc)