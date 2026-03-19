# Patch Context: SYZBOT-5e3f9b2a67b45f16

## Section 1
- **Source**: https://github.com/amir73il/linux/commit/a4170c0055a43f0b92941df9c18c7210d688d3bc

### Commit Message
```
[PATCH] fsnotify: do not handle events on a shutting down filesystem

Protect against use after free when filesystem calls fsnotify_sb_error()
after calling fsnotify_sb_delete().

Reported-by: syzbot+5e3f9b2a67b45f16d4e6@syzkaller.appspotmail.com
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
---
 include/linux/fsnotify.h | 6 ++++++
 1 file changed, 6 insertions(+)
```

### File: `include/linux/fsnotify.h`

**Changed lines:**
```diff
+	if (unlikely(!(sb->s_flags & SB_ACTIVE)))
+		return 0;
+
+	if (!fsnotify_sb_has_watchers(sb))
+		return 0;
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=6ebf211bb11dfc004a2ff73a9de5386fa309c430

### Commit Message
```
[PATCH] Add linux-next specific files for 20240410

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  371 +++
 Next/Trees        |  373 +++
 Next/merge.log    | 6893 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 7638 insertions(+)
 create mode 100644 Next/SHA1s
 create mode 100644 Next/Trees
 create mode 100644 Next/merge.log
 create mode 100644 localversion-next
```

### File: `Next/SHA1s`

**Changed lines:**
```diff
+Name		SHA1
+----		----
+origin		2c71fdf02a95b3dd425b42f28fd47fb2b1d22702
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	12ee0bb78565ded16774592f9866a2b5d18dc898
+kbuild-current	89e5462bb5aee1e634a3d5bd41125809a929a486
+arc-current	ebfc2fd8873b4feb86f01835ad97282aede1e956
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	b017a0cea627fcbe158fc2c214fe893e18c4d0c4
+arm-soc-fixes	011d79ef1cfad701c2d8e7e80d8c77523af9c771
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	4cece764965020c22cff7665b18a012006359095
+sophgo-fixes	4cece764965020c22cff7665b18a012006359095
+m68k-current	e8a7824856def1c8608401b0d7d05566d6e81c95
+powerpc-fixes	36ba64b4cbc6145103a0e3586ae7ef595bdef132
+s390-fixes	378ca2d2ad410a1cd5690d06b46c5e2297f4c8c0
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+net		cf1b7201df59fb936f40f4a807433fe3f2ce310a
+bpf		6648e613226e18897231ab5e42ffc29e63fa3365
+ipsec		bccb798e07f8bb8b91212fe8ed1e421685449076
+netfilter	1bc83a019bbe268be3526406245ec28c2458a518
+ipvs		7eaf837a4eb5f74561e2486972e7f5184b613f6e
+wireless	9ef369973cd2c97cce3388d2c0c7e3c056656e8a
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	b68e1acb5834ed1a2ad42d9d002815a8bae7c0b6
+sound-current	0b6f0ff01a4a8c1b66c600263465976d57dcc1a3
+sound-asoc-fixes	140e0762ca055d1aa84b17847cde5d9e47f56f76
+regmap-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+regulator-fixes	d3cf8a17498dd9104c04ad28eeac3ef3339f9f9f
+spi-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+pci-current	302b84e84d108b878efc56ebfea09474159be56b
+driver-core.current	4cece764965020c22cff7665b18a012006359095
+tty.current	9cf7ea2eeb745213dc2a04103e426b960e807940
+usb.current	eed04fa96c48790c1cce73c8a248e9d460b088f8
+usb-serial-fixes	d206a76d7d2726f3b096037f2079ce0bd3ba329b
+phy		47b3e2f3914ae5e8d9025d65ae5cffcbb54bc9c3
+staging.current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+iio-fixes	74a72baf204fd509bbe8b53eec35e39869d94341
+counter-current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+char-misc.current	fec50db7033ea478773b159e0e2efb135270e3b7
+soundwire-fixes	63dc588e7af1392576071a1841298198c9cddee3
+thunderbolt-fixes	c032cdd48b29549e8283c2fea99e7d91ddefebf7
+input-current	57ed9567e63b59350c21ae026635ae051e247abb
+crypto-current	5a7e89d3315d1be86aff8a8bf849023cda6547f7
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	72d7cb5c190befbb095bae7737e71560ec0fcaa6
+dmaengine-fixes	f221033f5c24659dc6ad7e5cf18fb1b075f4a8be
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+mtd-fixes	21c9fb611c25d5cd038f6fe485232e7884bb0b3d
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	Url
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/rmk/linux.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#main
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/netfilter/nf.git#main
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#main
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+wpan		git	git://git.kernel.org/pub/scm/linux/kernel/git/wpan/wpan.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/pci/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 10 Apr 2024 08:36:55 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  94% (4080/4324)
+HEAD is now at fec50db7033e Linux 6.9-rc3
+Merging origin/master (2c71fdf02a95 Merge tag 'drm-fixes-2024-04-09' of https://gitlab.freedesktop.org/drm/kernel)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating fec50db7033e..2c71fdf02a95
+Fast-forward (no commit created; -m option ignored)
+ Documentation/admin-guide/hw-vuln/spectre.rst      |  48 +++++++-
+ Documentation/admin-guide/kernel-parameters.txt    |  12 ++
+ arch/x86/Kconfig                                   |  26 +++++
+ arch/x86/entry/common.c                            |  10 +-
+ arch/x86/entry/entry_64.S                          |  61 +++++++++++
+ arch/x86/entry/entry_64_compat.S                   |  16 +++
+ arch/x86/entry/syscall_32.c                        |  21 +++-
+ arch/x86/entry/syscall_64.c                        |  19 +++-
+ arch/x86/entry/syscall_x32.c                       |  10 +-
+ arch/x86/include/asm/cpufeatures.h                 |   7 +-
+ arch/x86/include/asm/msr-index.h                   |   9 +-
+ arch/x86/include/asm/nospec-branch.h               |  17 +++
+ arch/x86/include/asm/syscall.h                     |  11 +-
+ arch/x86/kernel/cpu/bugs.c                         | 121 ++++++++++++++++++---
+ arch/x86/kernel/cpu/common.c                       |  24 ++--
+ arch/x86/kernel/cpu/scattered.c                    |   1 +
+ arch/x86/kvm/reverse_cpuid.h                       |   3 +-
+ arch/x86/kvm/vmx/vmenter.S                         |   2 +
+ arch/x86/kvm/x86.c                                 |   2 +-
+ .../gpu/drm/nouveau/nvkm/subdev/devinit/gm107.c    |  12 +-
+ drivers/gpu/drm/nouveau/nvkm/subdev/devinit/r535.c |   1 +
+ fs/btrfs/delayed-inode.c                           |   3 +
+ fs/btrfs/inode.c                                   |  15 ++-
+ fs/btrfs/ioctl.c                                   |  37 +++++--
+ fs/btrfs/qgroup.c                                  |   2 +
+ fs/btrfs/root-tree.c                               |  10 --
+ fs/btrfs/root-tree.h                               |   2 -
+ fs/btrfs/transaction.c                             |  19 ++--
+ include/linux/compiler.h                           |   2 +-
+ include/linux/gfp_types.h                          |   2 +
+ tools/include/linux/kernel.h                       |   1 +
+ tools/include/linux/mm.h                           |   5 +
+ tools/include/linux/panic.h                        |  19 ++++
+ 33 files changed, 463 insertions(+), 87 deletions(-)
+ create mode 100644 tools/include/linux/panic.h
+Merging fixes/fixes (2dde18cd1d8f Linux 6.5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (12ee0bb78565 mm,swapops: update check in is_pfn_swap_entry for hwpoison entries)
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240410
```

## Section 3
- **Source**: https://github.com/amir73il/linux/commit/eb06a4b6cca548c69c8517b9b748e45a485c532d

### Commit Message
```
[PATCH] fsnotify: do not handle events on a shutting down filesystem

Protect against use after free when filesystem calls fsnotify_sb_error()
after calling fsnotify_sb_delete().

Reported-by: syzbot+5e3f9b2a67b45f16d4e6@syzkaller.appspotmail.com
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
---
 include/linux/fsnotify.h | 6 ++++++
 1 file changed, 6 insertions(+)
```

### File: `include/linux/fsnotify.h`

**Changed lines:**
```diff
+	if (unlikely(!(sb->s_flags & SB_ACTIVE)))
+	    return 0;
+
+	if (!fsnotify_sb_has_watchers(sb))
+		return 0;
+
```

## Section 4
- **Source**: https://github.com/amir73il/linux/commit/9e5897865c4ba8296a81f451d2463dbd6b49fb3c

### Commit Message
```
[PATCH] fsnotify: do not handle events on a shutting down filesystem

Protect against use after free when filesystem calls fsnotify_sb_error()
during fs shutdown.

Reported-by: syzbot+5e3f9b2a67b45f16d4e6@syzkaller.appspotmail.com
Fixes: 07a3b8d0bf72 ("fsnotify: lazy attach fsnotify_sb_info state to sb")
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
---
 include/linux/fsnotify.h | 4 ++++
 1 file changed, 4 insertions(+)
```

### File: `include/linux/fsnotify.h`

**Changed lines:**
```diff
+	/* fs may be calling this hook from without shutdown */
+	if (unlikely(!(sb->s_flags & SB_ACTIVE)))
+		return 0;
+
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=795bb82d12a16a4cee42845b0e4c7e3276574e5d

### Commit Message
```
[PATCH] fsnotify: fix UAF from FS_ERROR event on a shutting down
 filesystem

Protect against use after free when filesystem calls fsnotify_sb_error()
during fs shutdown.

Move freeing of sb->s_fsnotify_info to destroy_super_work(), because it
may be accessed from fs shutdown context.

Reported-by: syzbot+5e3f9b2a67b45f16d4e6@syzkaller.appspotmail.com
Suggested-by: Jan Kara <jack@suse.cz>
Link: https://lore.kernel.org/linux-fsdevel/20240416173211.4lnmgctyo4jn5fha@quack3/
Fixes: 07a3b8d0bf72 ("fsnotify: lazy attach fsnotify_sb_info state to sb")
Reviewed-by: Christian Brauner <brauner@kernel.org>
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
Message-Id: <20240416181452.567070-1-amir73il@gmail.com>
---
 fs/notify/fsnotify.c             | 6 +++++-
 fs/super.c                       | 1 +
 include/linux/fsnotify_backend.h | 4 ++++
 3 files changed, 10 insertions(+), 1 deletion(-)
```

### File: `fs/notify/fsnotify.c`

**Changed lines:**
```diff
-	kfree(sbinfo);
+}
+
+void fsnotify_sb_free(struct super_block *sb)
+{
+	kfree(sb->s_fsnotify_info);
```

### File: `fs/super.c`

**Changed lines:**
```diff
+	fsnotify_sb_free(s);
```

### File: `include/linux/fsnotify_backend.h`

**Changed lines:**
```diff
+extern void fsnotify_sb_free(struct super_block *sb);
+static inline void fsnotify_sb_free(struct super_block *sb)
+{}
+
```

## Section 6
- **Source**: https://github.com/amir73il/linux/commit/2f012b2272d77d2b29fc906dd899650d24fcdec0

### Commit Message
```
[PATCH] fsnotify: fix UAF from FS_ERROR event on a shutting down
 filesystem

Protect against use after free when filesystem calls fsnotify_sb_error()
during fs shutdown.

Move freeing of sb->s_fsnotify_info to destroy_super_work(), because it
may be accessed from fs shutdown context.

Reported-by: syzbot+5e3f9b2a67b45f16d4e6@syzkaller.appspotmail.com
Suggested-by: Jan Kara <jack@suse.cz>
Link: https://lore.kernel.org/linux-fsdevel/20240416173211.4lnmgctyo4jn5fha@quack3/
Fixes: 07a3b8d0bf72 ("fsnotify: lazy attach fsnotify_sb_info state to sb")
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
---
 fs/notify/fsnotify.c             | 6 +++++-
 fs/super.c                       | 1 +
 include/linux/fsnotify_backend.h | 4 ++++
 3 files changed, 10 insertions(+), 1 deletion(-)
```

### File: `fs/notify/fsnotify.c`

**Changed lines:**
```diff
-	kfree(sbinfo);
+}
+
+void fsnotify_sb_free(struct super_block *sb)
+{
+	kfree(sb->s_fsnotify_info);
```

### File: `fs/super.c`

**Changed lines:**
```diff
+	fsnotify_sb_free(s);
```

### File: `include/linux/fsnotify_backend.h`

**Changed lines:**
```diff
+extern void fsnotify_sb_free(struct super_block *sb);
+static inline void fsnotify_sb_free(struct super_block *sb)
+{}
+
```
