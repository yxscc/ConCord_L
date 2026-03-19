# SYZBOT-44b6763edfc17144 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in __ext4_expand_extra_isize (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=44b6763edfc17144296f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4ea99936a1630f51fc3a2d61a58ec4a1c4b7d55a (ext4: add more paranoia checking in ext4_expand_extra_isize handling)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/string.h?id=9d2345057538bb97b1e556508ad69983f446462f#n363 (include/linux/string.h:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=9d2345057538bb97b1e556508ad69983f446462f#n5924 (fs/ext4/inode.c:5924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=9d2345057538bb97b1e556508ad69983f446462f#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=9d2345057538bb97b1e556508ad69983f446462f#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=9d2345057538bb97b1e556508ad69983f446462f#n374 (mm/kasan/report.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=9d2345057538bb97b1e556508ad69983f446462f#n506 (mm/kasan/report.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=9d2345057538bb97b1e556508ad69983f446462f#n634 (mm/kasan/common.c:634)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=9d2345057538bb97b1e556508ad69983f446462f#n185 (mm/kasan/generic.c:185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=9d2345057538bb97b1e556508ad69983f446462f#n192 (mm/kasan/generic.c:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=9d2345057538bb97b1e556508ad69983f446462f#n105 (mm/kasan/common.c:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/string.h?id=9d2345057538bb97b1e556508ad69983f446462f#n363 (include/linux/string.h:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=9d2345057538bb97b1e556508ad69983f446462f#n5924 (fs/ext4/inode.c:5924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=9d2345057538bb97b1e556508ad69983f446462f#n5976 (fs/ext4/inode.c:5976)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=9d2345057538bb97b1e556508ad69983f446462f#n6052 (fs/ext4/inode.c:6052)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n3195 (fs/ext4/namei.c:3195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n3140 (fs/ext4/namei.c:3140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n3991 (fs/namei.c:3991)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n4055 (fs/namei.c:4055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n4102 (fs/namei.c:4102)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n4100 (fs/namei.c:4100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=9d2345057538bb97b1e556508ad69983f446462f#n4100 (fs/namei.c:4100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9d2345057538bb97b1e556508ad69983f446462f#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9d2345057538bb97b1e556508ad69983f446462f (9d2345057538)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8005803a2ca0af49f36f6e9329b5ecda3df27347 (8005803a2ca0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9e5eefba3d098d66defa1ce59a34a41a96f49771 (9e5eefba3d09)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b145b0eb2031a620ca010174240963e4d2c6ce26 (b145b0eb2031)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f41def397161053eb0d3ed6861ef65985efbf293 (f41def397161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=950b07c14e8c59444e2359f15fd70ed5112e11a0 (950b07c14e8c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a55aa89aab90fae7c815b0551b07be37db359d76 (a55aa89aab90)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a69e90512d9def6bd8064d84cff9ffd8b15eaa1b (a69e90512d9d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abf02e2964b3aaf1d5197c5d7c671e771b0e109e (abf02e2964b3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c68c5373c504078cc0e0edc7d5c88b47ca308144 (c68c5373c504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=311ef88adfa3b69c40234bf3000d1269e718919a (311ef88adfa3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b5b3bd898ba99fb0fb6aed3b23ec6353a1724d6f (b5b3bd898ba9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6d028043b55e54f48fbdf62ea8ce11a4ad830cac (6d028043b55e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f4788d37bc84e27ac9370be252afb451bf6ef718 (f4788d37bc84)