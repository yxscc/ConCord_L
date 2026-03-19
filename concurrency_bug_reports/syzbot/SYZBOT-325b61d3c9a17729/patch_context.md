# Patch Context: SYZBOT-325b61d3c9a17729

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=be4edd1642ee205ed7bbf66edc0453b1be1fb8d7

### Commit Message
```
[PATCH] hfsplus: fix to avoid false alarm of circular locking
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Syzbot report potential ABBA deadlock as below:

loop0: detected capacity change from 0 to 1024
======================================================
WARNING: possible circular locking dependency detected
6.9.0-syzkaller-10323-g8f6a15f095a6 #0 Not tainted
------------------------------------------------------
syz-executor171/5344 is trying to acquire lock:
ffff88807cb980b0 (&tree->tree_lock){+.+.}-{3:3}, at: hfsplus_file_truncate+0x811/0xb50 fs/hfsplus/extents.c:595

but task is already holding lock:
ffff88807a930108 (&HFSPLUS_I(inode)->extents_lock){+.+.}-{3:3}, at: hfsplus_file_truncate+0x2da/0xb50 fs/hfsplus/extents.c:576

which lock already depends on the new lock.

the existing dependency chain (in reverse order) is:

-> #1 (&HFSPLUS_I(inode)->extents_lock){+.+.}-{3:3}:
       lock_acquire+0x1ed/0x550 kernel/locking/lockdep.c:5754
       __mutex_lock_common kernel/locking/mutex.c:608 [inline]
       __mutex_lock+0x136/0xd70 kernel/locking/mutex.c:752
       hfsplus_file_extend+0x21b/0x1b70 fs/hfsplus/extents.c:457
       hfsplus_bmap_reserve+0x105/0x4e0 fs/hfsplus/btree.c:358
       hfsplus_rename_cat+0x1d0/0x1050 fs/hfsplus/catalog.c:456
       hfsplus_rename+0x12e/0x1c0 fs/hfsplus/dir.c:552
       vfs_rename+0xbdb/0xf00 fs/namei.c:4887
       do_renameat2+0xd94/0x13f0 fs/namei.c:5044
       __do_sys_rename fs/namei.c:5091 [inline]
       __se_sys_rename fs/namei.c:5089 [inline]
       __x64_sys_rename+0x86/0xa0 fs/namei.c:5089
       do_syscall_x64 arch/x86/entry/common.c:52 [inline]
       do_syscall_64+0xf5/0x240 arch/x86/entry/common.c:83
       entry_SYSCALL_64_after_hwframe+0x77/0x7f

-> #0 (&tree->tree_lock){+.+.}-{3:3}:
       check_prev_add kernel/locking/lockdep.c:3134 [inline]
       check_prevs_add kernel/locking/lockdep.c:3253 [inline]
       validate_chain+0x18cb/0x58e0 kernel/locking/lockdep.c:
```

### File: `fs/hfsplus/bfind.c`

**Changed lines:**
```diff
-	switch (tree->cnid) {
-	case HFSPLUS_CAT_CNID:
-		mutex_lock_nested(&tree->tree_lock, CATALOG_BTREE_MUTEX);
-		break;
-	case HFSPLUS_EXT_CNID:
-		mutex_lock_nested(&tree->tree_lock, EXTENTS_BTREE_MUTEX);
-		break;
-	case HFSPLUS_ATTR_CNID:
-		mutex_lock_nested(&tree->tree_lock, ATTR_BTREE_MUTEX);
-		break;
-	default:
-		BUG();
-	}
+	mutex_lock_nested(&tree->tree_lock,
+			hfsplus_btree_lock_class(tree));
```

### File: `fs/hfsplus/extents.c`

**Changed lines:**
```diff
-		mutex_lock(&fd.tree->tree_lock);
+		mutex_lock_nested(&fd.tree->tree_lock,
+			hfsplus_btree_lock_class(fd.tree));
-			mutex_lock(&fd.tree->tree_lock);
+			mutex_lock_nested(&fd.tree->tree_lock,
+				hfsplus_btree_lock_class(fd.tree));
-		mutex_lock(&fd.tree->tree_lock);
+		mutex_lock_nested(&fd.tree->tree_lock,
+				hfsplus_btree_lock_class(fd.tree));
```

### File: `fs/hfsplus/hfsplus_fs.h`

**Changed lines:**
```diff
+static inline enum hfsplus_btree_mutex_classes
+hfsplus_btree_lock_class(struct hfs_btree *tree)
+{
+	enum hfsplus_btree_mutex_classes class;
+
+	switch (tree->cnid) {
+	case HFSPLUS_CAT_CNID:
+		class = CATALOG_BTREE_MUTEX;
+		break;
+	case HFSPLUS_EXT_CNID:
+		class = EXTENTS_BTREE_MUTEX;
+		break;
+	case HFSPLUS_ATTR_CNID:
+		class = ATTR_BTREE_MUTEX;
+		break;
+	default:
+		BUG();
+	}
+	return class;
+}
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8d8d276ba2fb5f9ac4984f5c10ae60858090babc

### Commit Message
```
[PATCH 1/2] tracing/osnoise: Fix build when timerlat is not enabled

To fix some critical section races, the interface_lock was added to a few
locations. One of those locations was above where the interface_lock was
declared, so the declaration was moved up before that usage.
Unfortunately, where it was placed was inside a CONFIG_TIMERLAT_TRACER
ifdef block. As the interface_lock is used outside that config, this broke
the build when CONFIG_OSNOISE_TRACER was enabled but
CONFIG_TIMERLAT_TRACER was not.

Cc: Masami Hiramatsu <mhiramat@kernel.org>
Cc: Mathieu Desnoyers <mathieu.desnoyers@efficios.com>
Cc: "Helena Anna" <helena.anna.dubel@intel.com>
Cc: "Luis Claudio R. Goncalves" <lgoncalv@redhat.com>
Cc: Tomas Glozar <tglozar@redhat.com>
Link: https://lore.kernel.org/20240909103231.23a289e2@gandalf.local.home
Fixes: e6a53481da29 ("tracing/timerlat: Only clear timer if a kthread exists")
Reported-by: "Bityutskiy, Artem" <artem.bityutskiy@intel.com>
Signed-off-by: Steven Rostedt (Google) <rostedt@goodmis.org>
---
 kernel/trace/trace_osnoise.c | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
```

### File: `kernel/trace/trace_osnoise.c`

**Changed lines:**
```diff
+/*
+ * Protect the interface.
+ */
+static struct mutex interface_lock;
+
-/*
- * Protect the interface.
- */
-static struct mutex interface_lock;
-
```

### File: `kernel/trace/trace.c`

**Changed lines:**
```diff
-static inline int run_tracer_selftest(struct tracer *type)
-{
-	return 0;
-}
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=57f962b956f1d116cd64d5c406776c4975de549d

### Commit Message
```
[PATCH] Add linux-next specific files for 20240912

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   377 ++
 Next/Trees        |   379 ++
 Next/merge.log    | 15668 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16425 insertions(+)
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
+origin		77f587896757708780a7e8792efe62939f25a5ab
+vfs-brauner-fixes	72a6e22c604c95ddb3b10b5d3bb85b6ff4dbc34f
+fscrypt-current	256abd8e550ce977b728be79a74e1729438b4948
+fsverity-current	256abd8e550ce977b728be79a74e1729438b4948
+btrfs-fixes	da3ea35007d0af457a0afc87e84fddaebc4e0b63
+vfs-fixes	8c86f1a45749d6185244fe56a182c2b9a23c3a7f
+erofs-fixes	5be63fc19fcaa4c236b307420483578a56986a37
+nfsd-fixes	40927f3d0972bf86357a32a5749be71a551241b6
+v9fs-fixes	0c3836482481200ead7b416ca80c68a29cfdaabd
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+bcachefs	b72bcc914244522e06871cad395f78c5c565526a
+fscrypt		256abd8e550ce977b728be79a74e1729438b4948
+afs		abcbd3bfbbfe97a8912d0c929d4aa18f50d9bc52
+btrfs		d434adf7d94e09ca64ee3b7fd5085ade3cadb754
+ceph		ede0b1d30b82829d6bc7924be18c7ae09cb1eb33
+cifs		13b68d44990d9738b173aa216584e00690c8c52d
+configfs	4425c1d9b44ded655d2668e1ce95a62bccf7b21b
+dlm		652b0ae675fede81420758e3af7c5174cdaa8404
+erofs		a71f78705a875400b47ebf28131c7ac85192a751
+exfat		dbbd9a77c3defc390fb2751ed92468ada78ebf3f
+exportfs	0c3836482481200ead7b416ca80c68a29cfdaabd
+ext3		802e492f2fda38547f11e3b2d9d2f12bdb3e38b2
+ext4		ff2beee206d23f49d022650122f81285849033e4
+f2fs		5697e94daab9e40cbf1fb368781d110f22fb6760
+fsverity	256abd8e550ce977b728be79a74e1729438b4948
+fuse		9dc504f244895def513a0f2982c909103d4ab345
+gfs2		6888c1e85f5db129e6ddcff879bb127bbfdb5c64
+jfs		2b59ffad47db1c46af25ccad157bb3b25147c35c
+ksmbd		da3ea35007d0af457a0afc87e84fddaebc4e0b63
+nfs		67784a74e258a467225f0e68335df77acd67b7ab
+nfs-anna	9d905b15aefcfc2fda3d7c9c8f97f99f44f0b109
+nfsd		127b5a02dfd56d350fc40534a42aa4bb0ba4197c
+ntfs3		689ecd06ef8dcd894a41c9787cf9da940bb6f24e
+orangefs	96319dacaf15f666bcba7275953d780e23fe9e75
+overlayfs	6c4a5f96450415735c31ed70ff354f0ee5cbf67b
+ubifs		92a286e90203ce3e6c3a6d945fa36da419c3671f
+v9fs		2211561723a66e37596b1fc401c792ef36e3dea0
+v9fs-ericvh	0c3836482481200ead7b416ca80c68a29cfdaabd
+xfs		90fa22da6d6b41dc17435aff7b800f9ca3c00401
+zonefs		c4b3c1332f55c48785e6661cebeb7269a92a45fd
+file-locks	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+iversion	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+vfs-brauner	e2376b68cb7c0d79ff2cc72c9973c6952dab0a5d
+vfs		a38297e3fb012ddfa7ce0321a7e5a8daeb1872b6
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	4dcf20c99340b79fb4ebb6c48534df623bf3c5cc
+fs-current	c72a58320cf5304f4948e786458d30b46dcdaf61
+kbuild-current	431c1646e1f86b949fa3685efc50b660a364c2b6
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
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+bcachefs	git	git://evilpiepirate.org/bcachefs.git#for-next
+fscrypt		git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-next
+afs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dhowells/linux-fs.git#afs-next
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.infradead.org/users/hch/configfs.git#for-next
+dlm		git	git://git.kernel.org/pub/scm/linux/kernel/git/teigland/linux-dlm.git#next
+erofs		git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#dev
+exfat		git	git://git.kernel.org/pub/scm/linux/kernel/git/linkinjeon/exfat.git#dev
+exportfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#exportfs-next
+ext3		git	git://git.kernel.org/pub/scm/linux/kernel/git/jack/linux-fs.git#for_next
+ext4		git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#dev
+f2fs		git	git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs.git#dev
+fsverity	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-next
+fuse		git	git://git.kernel.org/pub/scm/linux/kernel/git/mszeredi/fuse.git#for-next
+gfs2		git	git://git.kernel.org/pub/scm/linux/kernel/git/gfs2/linux-gfs2.git#for-next
+jfs		git	git://github.com/kleikamp/linux-shaggy.git#jfs-next
+ksmbd		git	https://github.com/smfrench/smb3-kernel.git#ksmbd-for-next
+nfs		git	git://git.linux-nfs.org/projects/trondmy/nfs-2.6.git#linux-next
+nfs-anna	git	git://git.linux-nfs.org/projects/anna/linux-nfs.git#linux-next
+nfsd		git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-next
+ntfs3		git	https://github.com/Paragon-Software-Group/linux-ntfs3.git#master
+orangefs	git	git://git.kernel.org/pub/scm/linux/kernel/git/hubcap/linux#for-next
+overlayfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#overlayfs-next
+ubifs		git	git://git.kernel.org/pub/scm/linux/kernel/git/rw/ubifs.git#next
+v9fs		git	git://github.com/martinetd/linux#9p-next
+v9fs-ericvh	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#ericvh/for-next
+xfs		git	git://git.kernel.org/pub/scm/fs/xfs/xfs-linux.git#for-next
+zonefs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dlemoal/zonefs.git#for-next
+file-locks	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#locks-next
+iversion	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#iversion-next
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 12 Sep 2024 08:43:53 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  50% (5191/10280)
+HEAD is now at 8d8d276ba2fb Merge tag 'trace-v6.11-rc6' of git://git.kernel.org/pub/scm/linux/kernel/git/trace/linux-trace
+Merging origin/master (77f587896757 Merge tag 'arm-fixes-6.11-3' of git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 8d8d276ba2fb..77f587896757
+Fast-forward (no commit created; -m option ignored)
+ .../devicetree/bindings/soc/rockchip/grf.yaml      | 10 +++++-
+ arch/arm64/boot/dts/rockchip/rk3328-rock-pi-e.dts  |  2 +-
+ arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi      | 36 ++++++++++++++++++++--
+ arch/arm64/boot/dts/rockchip/rk356x.dtsi           |  7 ++---
+ arch/arm64/boot/dts/rockchip/rk3588-base.dtsi      |  6 ++--
+ arch/riscv/boot/dts/starfive/jh7110-common.dtsi    |  6 ++++
+ drivers/firmware/qcom/qcom_qseecom_uefisecapp.c    |  4 +++
+ drivers/md/dm-integrity.c                          |  4 ++-
+ drivers/platform/cznic/Kconfig                     |  2 +-
+ drivers/staging/media/atomisp/pci/sh_css_frac.h    | 26 +++++++++++-----
+ kernel/printk/printk.c                             |  1 +
+ 11 files changed, 83 insertions(+), 21 deletions(-)
+Merging vfs-brauner-fixes/vfs.fixes (72a6e22c604c fscache: delete fscache_cookie_lru_timer when fscache exits to avoid UAF)
+$ git merge -m Merge branch 'vfs.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Already up to date.
+Merging fscrypt-current/for-current (256abd8e550c Linux 6.10-rc7)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (256abd8e550c Linux 6.10-rc7)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
+Already up to date.
+Merging btrfs-fixes/next-fixes (da3ea35007d0 Linux 6.11-rc7)
+$ git merge -m Merge branch 'next-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git btrfs-fixes/next-fixes
+Already up to date.
+Merging vfs-fixes/fixes (8c86f1a45749 close_range(): fix the logics in descriptor table trimming)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git vfs-fixes/fixes
+Merge made by the 'ort' strategy.
+ fs/file.c               | 93 ++++++++++++++++++-------------------------------
+ include/linux/fdtable.h |  8 ++---
+ kernel/fork.c           | 32 ++++++++---------
+ 3 files changed, 51 insertions(+), 82 deletions(-)
+Merging erofs-fixes/fixes (5be63fc19fca Linux 6.11-rc5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git erofs-fixes/fixes
+Already up to date.
+Merging nfsd-fixes/nfsd-fixes (40927f3d0972 nfsd: fix nfsd4_deleg_getattr_conflict in presence of third party lease)
+$ git merge -m Merge branch 'nfsd-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux nfsd-fixes/nfsd-fixes
+Already up to date.
+Merging v9fs-fixes/fixes/next (0c3836482481 Linux 6.10)
+$ git merge -m Merge branch 'fixes/next' of git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git v9fs-fixes/fixes/next
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240912
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ffcd06b6d13b72823aba0d7c871f7e4876e7916b

### Commit Message
```
[PATCH] hfs: convert hfs to use the new mount api

Convert the hfs filesystem to use the new mount API.
Tested by comparing random mount & remount options before and after
the change.

Signed-off-by: Eric Sandeen <sandeen@redhat.com>
Link: https://lore.kernel.org/r/20240916172735.866916-5-sandeen@redhat.com
Reviewed-by: Jan Kara <jack@suse.cz>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 fs/hfs/super.c | 342 ++++++++++++++++++++++---------------------------
 1 file changed, 155 insertions(+), 187 deletions(-)
```

### File: `fs/hfs/super.c`

**Changed lines:**
```diff
+#include <linux/fs_context.h>
+#include <linux/fs_parser.h>
-#include <linux/parser.h>
-static int hfs_remount(struct super_block *sb, int *flags, char *data)
+static int hfs_reconfigure(struct fs_context *fc)
+	struct super_block *sb = fc->root->d_sb;
+
-	*flags |= SB_NODIRATIME;
-	if ((bool)(*flags & SB_RDONLY) == sb_rdonly(sb))
+	fc->sb_flags |= SB_NODIRATIME;
+	if ((bool)(fc->sb_flags & SB_RDONLY) == sb_rdonly(sb))
-	if (!(*flags & SB_RDONLY)) {
+
+	if (!(fc->sb_flags & SB_RDONLY)) {
-			*flags |= SB_RDONLY;
+			fc->sb_flags |= SB_RDONLY;
-			*flags |= SB_RDONLY;
+			fc->sb_flags |= SB_RDONLY;
-	.remount_fs     = hfs_remount,
-	opt_err
-static const match_table_t tokens = {
-	{ opt_uid, "uid=%u" },
-	{ opt_gid, "gid=%u" },
-	{ opt_umask, "umask=%o" },
-	{ opt_file_umask, "file_umask=%o" },
-	{ opt_dir_umask, "dir_umask=%o" },
-	{ opt_part, "part=%u" },
-	{ opt_session, "session=%u" },
-	{ opt_type, "type=%s" },
-	{ opt_creator, "creator=%s" },
-	{ opt_quiet, "quiet" },
-	{ opt_codepage, "codepage=%s" },
-	{ opt_iocharset, "iocharset=%s" },
-	{ opt_err, NULL }
+static const struct fs_parameter_spec hfs_param_spec[] = {
+	fsparam_u32	("uid",		opt_uid),
+	fsparam_u32	("gid",		opt_gid),
+	fsparam_u32oct	("umask",	opt_umask),
+	fsparam_u32oct	("file_umask",	opt_file_umask),
+	fsparam_u32oct	("dir_umask",	opt_dir_umask),
+	fsparam_u32	("part",	opt_part),
+	fsparam_u32	("session",	opt_session),
+	fsparam_string	("type",	opt_type),
+	fsparam_string	("creator",	opt_creator),
+	fsparam_flag	("quiet",	opt_quiet),
+	fsparam_string	("codepage",	opt_codepage),
+	fsparam_string	("iocharset",	opt_iocharset),
+	{}
-static inline int match_fourchar(substring_t *arg, u32 *result)
-{
... (truncated)
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git//commit/?id=e88c4cfcb7b888ac374916806f86c17d8ecaeb67

### Commit Message
```
[PATCH 1/5] btrfs: remove colon from messages with state

The message format in syslog is usually made of two parts:

  prefix ":" message

Various tools parse the prefix up to the first ":". When there's
an additional status of a btrfs filesystem like

  [5.199782] BTRFS info (device nvme1n1p1: state M): use zstd compression, level 9

where 'M' is for remount, there's one more ":" that does not conform to
the format. Remove it.

Reviewed-by: Anand Jain <anand.jain@oracle.com>
Signed-off-by: David Sterba <dsterba@suse.com>
---
 fs/btrfs/messages.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/btrfs/messages.c`

**Changed lines:**
```diff
-#define STATE_STRING_PREFACE	": state "
+#define STATE_STRING_PREFACE	" state "
```

### File: `fs/btrfs/scrub.c`

**Changed lines:**
```diff
+	unsigned long repaired;
-	if (btrfs_is_zoned(fs_info)) {
-		if (!bitmap_empty(&stripe->error_bitmap, stripe->nr_sectors))
+	bitmap_andnot(&repaired, &stripe->init_error_bitmap, &stripe->error_bitmap,
+		      stripe->nr_sectors);
+	if (!sctx->readonly && !bitmap_empty(&repaired, stripe->nr_sectors)) {
+		if (btrfs_is_zoned(fs_info)) {
-	} else if (!sctx->readonly) {
-		unsigned long repaired;
-
-		bitmap_andnot(&repaired, &stripe->init_error_bitmap,
-			      &stripe->error_bitmap, stripe->nr_sectors);
-		scrub_write_sectors(sctx, stripe, repaired, false);
-		wait_scrub_stripe_io(stripe);
+		} else {
+			scrub_write_sectors(sctx, stripe, repaired, false);
+			wait_scrub_stripe_io(stripe);
+		}
```

### File: `fs/btrfs/inode.c`

**Changed lines:**
```diff
-		 * Here we used to try again by going back to non-compressed
-		 * path for ENOSPC.  But we can't reserve space even for
-		 * compressed size, how could it work for uncompressed size
-		 * which requires larger size?  So here we directly go error
-		 * path.
+		 * We can't reserve contiguous space for the compressed size.
+		 * Unlikely, but it's possible that we could have enough
+		 * non-contiguous space for the uncompressed size instead.  So
+		 * fall back to uncompressed.
-		goto out_free;
+		submit_uncompressed_range(inode, async_extent, locked_page);
+		goto done;
-out_free:
```

### File: `fs/btrfs/backref.c`

**Changed lines:**
```diff
-	data = kvmalloc(alloc_bytes, GFP_KERNEL);
+	data = kvzalloc(alloc_bytes, GFP_KERNEL);
-	if (total_bytes >= sizeof(*data)) {
+	if (total_bytes >= sizeof(*data))
-		data->bytes_missing = 0;
-	} else {
+	else
-		data->bytes_left = 0;
-	}
-
-	data->elem_cnt = 0;
-	data->elem_missed = 0;
```

### File: `fs/btrfs/extent_map.c`

**Changed lines:**
```diff
-					const u64 diff = start + len - em->start;
+					const u64 diff = end - em->start;
```

### File: `fs/btrfs/tests/extent-map-tests.c`

**Changed lines:**
```diff
+	if (em->block_start != SZ_32K + SZ_4K) {
+		test_err("em->block_start is %llu, expected 36K", em->block_start);
+		goto out;
+	}
+
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=5acd9952f95fb4b7da6d09a3be39195a80845eb6

### Commit Message
```
[PATCH] Add linux-next specific files for 20240913

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   377 ++
 Next/Trees        |   379 ++
 Next/merge.log    | 16189 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16946 insertions(+)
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
+origin		fdf042df04634248b65dc88dc4913026a9d1776f
+vfs-brauner-fixes	72a6e22c604c95ddb3b10b5d3bb85b6ff4dbc34f
+fscrypt-current	256abd8e550ce977b728be79a74e1729438b4948
+fsverity-current	256abd8e550ce977b728be79a74e1729438b4948
+btrfs-fixes	da3ea35007d0af457a0afc87e84fddaebc4e0b63
+vfs-fixes	8c86f1a45749d6185244fe56a182c2b9a23c3a7f
+erofs-fixes	5be63fc19fcaa4c236b307420483578a56986a37
+nfsd-fixes	40927f3d0972bf86357a32a5749be71a551241b6
+v9fs-fixes	0c3836482481200ead7b416ca80c68a29cfdaabd
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+bcachefs	b72bcc914244522e06871cad395f78c5c565526a
+fscrypt		256abd8e550ce977b728be79a74e1729438b4948
+afs		abcbd3bfbbfe97a8912d0c929d4aa18f50d9bc52
+btrfs		d434adf7d94e09ca64ee3b7fd5085ade3cadb754
+ceph		ede0b1d30b82829d6bc7924be18c7ae09cb1eb33
+cifs		0d8e0a5d118c7655cda7a2dd61b0a82650747275
+configfs	4425c1d9b44ded655d2668e1ce95a62bccf7b21b
+dlm		652b0ae675fede81420758e3af7c5174cdaa8404
+erofs		025497e1d176a9e063d1e60699527e2f3a871935
+exfat		dbbd9a77c3defc390fb2751ed92468ada78ebf3f
+exportfs	0c3836482481200ead7b416ca80c68a29cfdaabd
+ext3		802e492f2fda38547f11e3b2d9d2f12bdb3e38b2
+ext4		ff2beee206d23f49d022650122f81285849033e4
+f2fs		5697e94daab9e40cbf1fb368781d110f22fb6760
+fsverity	256abd8e550ce977b728be79a74e1729438b4948
+fuse		9dc504f244895def513a0f2982c909103d4ab345
+gfs2		6888c1e85f5db129e6ddcff879bb127bbfdb5c64
+jfs		2b59ffad47db1c46af25ccad157bb3b25147c35c
+ksmbd		da3ea35007d0af457a0afc87e84fddaebc4e0b63
+nfs		67784a74e258a467225f0e68335df77acd67b7ab
+nfs-anna	9d905b15aefcfc2fda3d7c9c8f97f99f44f0b109
+nfsd		127b5a02dfd56d350fc40534a42aa4bb0ba4197c
+ntfs3		689ecd06ef8dcd894a41c9787cf9da940bb6f24e
+orangefs	96319dacaf15f666bcba7275953d780e23fe9e75
+overlayfs	6c4a5f96450415735c31ed70ff354f0ee5cbf67b
+ubifs		92a286e90203ce3e6c3a6d945fa36da419c3671f
+v9fs		2211561723a66e37596b1fc401c792ef36e3dea0
+v9fs-ericvh	0c3836482481200ead7b416ca80c68a29cfdaabd
+xfs		90fa22da6d6b41dc17435aff7b800f9ca3c00401
+zonefs		c4b3c1332f55c48785e6661cebeb7269a92a45fd
+file-locks	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+iversion	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+vfs-brauner	047b74d00949bd45ad32d29bf0b7ff6679c4109f
+vfs		a38297e3fb012ddfa7ce0321a7e5a8daeb1872b6
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	4dcf20c99340b79fb4ebb6c48534df623bf3c5cc
+fs-current	790c8492e25c5601d6930ae57e2e9980670e593b
+kbuild-current	431c1646e1f86b949fa3685efc50b660a364c2b6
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
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+bcachefs	git	git://evilpiepirate.org/bcachefs.git#for-next
+fscrypt		git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-next
+afs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dhowells/linux-fs.git#afs-next
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.infradead.org/users/hch/configfs.git#for-next
+dlm		git	git://git.kernel.org/pub/scm/linux/kernel/git/teigland/linux-dlm.git#next
+erofs		git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#dev
+exfat		git	git://git.kernel.org/pub/scm/linux/kernel/git/linkinjeon/exfat.git#dev
+exportfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#exportfs-next
+ext3		git	git://git.kernel.org/pub/scm/linux/kernel/git/jack/linux-fs.git#for_next
+ext4		git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#dev
+f2fs		git	git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs.git#dev
+fsverity	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-next
+fuse		git	git://git.kernel.org/pub/scm/linux/kernel/git/mszeredi/fuse.git#for-next
+gfs2		git	git://git.kernel.org/pub/scm/linux/kernel/git/gfs2/linux-gfs2.git#for-next
+jfs		git	git://github.com/kleikamp/linux-shaggy.git#jfs-next
+ksmbd		git	https://github.com/smfrench/smb3-kernel.git#ksmbd-for-next
+nfs		git	git://git.linux-nfs.org/projects/trondmy/nfs-2.6.git#linux-next
+nfs-anna	git	git://git.linux-nfs.org/projects/anna/linux-nfs.git#linux-next
+nfsd		git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-next
+ntfs3		git	https://github.com/Paragon-Software-Group/linux-ntfs3.git#master
+orangefs	git	git://git.kernel.org/pub/scm/linux/kernel/git/hubcap/linux#for-next
+overlayfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#overlayfs-next
+ubifs		git	git://git.kernel.org/pub/scm/linux/kernel/git/rw/ubifs.git#next
+v9fs		git	git://github.com/martinetd/linux#9p-next
+v9fs-ericvh	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#ericvh/for-next
+xfs		git	git://git.kernel.org/pub/scm/fs/xfs/xfs-linux.git#for-next
+zonefs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dlemoal/zonefs.git#for-next
+file-locks	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#locks-next
+iversion	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#iversion-next
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 13 Sep 2024 08:47:22 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  51% (5468/10596)
+HEAD is now at 77f587896757 Merge tag 'arm-fixes-6.11-3' of git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc
+Merging origin/master (fdf042df0463 Merge tag 'hwmon-for-v6.11-rc8' of git://git.kernel.org/pub/scm/linux/kernel/git/groeck/linux-staging)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 77f587896757..fdf042df0463
+Fast-forward (no commit created; -m option ignored)
+ .../devicetree/bindings/net/nxp,tja11xx.yaml       | 62 ++++++++++----
+ Documentation/netlink/specs/mptcp_pm.yaml          |  1 -
+ MAINTAINERS                                        |  1 +
+ arch/riscv/mm/cacheflush.c                         | 12 +--
+ drivers/hwmon/pmbus/pmbus.h                        |  6 ++
+ drivers/hwmon/pmbus/pmbus_core.c                   | 17 +++-
+ drivers/net/dsa/ocelot/felix_vsc9959.c             | 11 ++-
+ drivers/net/ethernet/faraday/ftgmac100.h           |  2 +-
+ drivers/net/ethernet/freescale/dpaa/dpaa_eth.c     |  9 +-
+ drivers/net/ethernet/intel/ice/ice_lib.c           | 15 ++--
+ drivers/net/ethernet/intel/ice/ice_main.c          |  2 -
+ drivers/net/ethernet/intel/ice/ice_switch.c        |  4 +-
+ drivers/net/ethernet/intel/igb/igb_main.c          | 17 +++-
+ drivers/net/ethernet/marvell/octeontx2/af/rvu.h    |  3 +-
+ .../net/ethernet/marvell/octeontx2/af/rvu_nix.c    | 59 ++++++++++---
+ .../net/ethernet/mellanox/mlx5/core/en_ethtool.c   | 10 +++
+ .../net/ethernet/mellanox/mlx5/core/esw/legacy.c   |  4 +-
+ drivers/net/ethernet/mellanox/mlx5/core/esw/qos.c  | 51 ++++++-----
+ drivers/net/ethernet/mellanox/mlx5/core/main.c     |  1 +
+ drivers/net/ethernet/mellanox/mlx5/core/qos.c      |  7 ++
+ drivers/net/ethernet/wangxun/libwx/wx_type.h       |  6 +-
+ drivers/net/phy/dp83822.c                          | 35 +++++---
+ drivers/net/virtio_net.c                           | 99 +++++++++++-----------
+ drivers/perf/riscv_pmu_sbi.c                       |  7 +-
+ drivers/platform/x86/asus-wmi.c                    | 10 +++
+ drivers/platform/x86/panasonic-laptop.c            | 58 ++++++++++---
+ include/linux/mlx5/mlx5_ifc.h                      | 10 ++-
+ include/linux/platform_data/x86/asus-wmi.h         |  1 +
+ include/linux/virtio_net.h                         |  3 +-
+ kernel/workqueue.c                                 |  8 +-
+ mm/memory.c                                        | 27 ++++--
+ net/hsr/hsr_device.c                               | 39 +++------
+ net/hsr/hsr_forward.c                              |  4 +-
+ net/hsr/hsr_main.h                                 |  6 +-
+ net/hsr/hsr_netlink.c                              |  2 +-
+ net/ipv4/fou_core.c                                |  4 +-
+ net/mptcp/pm_netlink.c                             | 13 ++-
+ net/netfilter/nf_flow_table_core.c                 |  6 ++
+ net/netfilter/nf_flow_table_inet.c                 |  2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240913
```
