# Patch Context: SYZBOT-031d0cfd7c362817

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8cfc8cec1b4da88a47c243a11f384baefd092a50

### Commit Message
```
[PATCH] media: mc: Clear minor number before put device

The device minor should not be cleared after the device is released.

Fixes: 9e14868dc952 ("media: mc: Clear minor number reservation at unregistration time")
Cc: stable@vger.kernel.org
Reported-by: syzbot+031d0cfd7c362817963f@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=031d0cfd7c362817963f
Tested-by: syzbot+031d0cfd7c362817963f@syzkaller.appspotmail.com
Signed-off-by: Edward Adam Davis <eadavis@qq.com>
Signed-off-by: Sakari Ailus <sakari.ailus@linux.intel.com>
Signed-off-by: Hans Verkuil <hverkuil+cisco@kernel.org>
---
 drivers/media/mc/mc-devnode.c | 5 +----
 1 file changed, 1 insertion(+), 4 deletions(-)
```

### File: `drivers/media/mc/mc-devnode.c`

**Changed lines:**
```diff
+	clear_bit(devnode->minor, media_devnode_nums);
-
-	mutex_lock(&media_devnode_lock);
-	clear_bit(devnode->minor, media_devnode_nums);
-	mutex_unlock(&media_devnode_lock);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=65dd046ef55861190ecde44c6d9fcde54b9fb77d

### Commit Message
```
[PATCH] Add linux-next specific files for 20250909

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   409 ++
 Next/Trees        |   409 ++
 Next/merge.log    | 10932 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11751 insertions(+)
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
+origin		f777d1112ee597d7f7dd3ca232220873a34ad0c8
+fixes		89be9a83ccf1f88522317ce02f854f30d6115c41
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	e1bf212d0604d2cbb5514e47ccec252b656071fb
+fscrypt-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+fsverity-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+btrfs-fixes	5fdd2d91176a8bd54d7f96213f8e15db65656ad6
+vfs-fixes	fb924b7b8669503582e003dd7b7340ee49029801
+erofs-fixes	131897c65e2b86cf14bec7379f44aa8fbb407526
+nfsd-fixes	bee47cb026e762841f3faece47b51f985e215edb
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	e8bd877fb76bb9f35253e8f41ce0c772269934dd
+fscrypt		0e6608d4938eb209616e8673c95364bb2a7d55bd
+btrfs		dc92556ef591b044555574d65630059005d6c44c
+ceph		c6d08336aaddd78ba60dbc1325f93b28beb0cf1b
+cifs		dfe2d8354d122b941eb39e852ea43d7a420e2b67
+configfs	462272dd734b568f0190d01e24f5257c1a763fae
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		8e40210788636619404871df07445fa4590138b4
+erofs		df0ce6cefa453d2236381645e529a27ef2f0a573
+exfat		a7d23a1767308a944a1b02f8f312b69921a11bb4
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		57484755b4ba7224bc6b20d48ad2264e52030a6c
+ext4		9d98cf4632258720f18265a058e62fde120c0151
+f2fs		c872b6279cd26762339ff02513e2a3f16149a6f1
+fsverity	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+fuse		bdf75dcbef0f4ccbf68b944bb9bcaef24da4fcc0
+gfs2		2557f2e2c0e45b54f7001bc5e7474ae4d16da7f1
+jfs		856db37592021e9155384094e331e2d4589f28b1
+ksmbd		9cb258650ad350e136be4cc8dea626f86b5e5670
+nfs		dd2fa82473453661d12723c46c9f43d9876a7efd
+nfs-anna	38074de35b015df5623f524d6f2b49a0cd395c40
+nfsd		b240a498e32a7c91e7ca4456b5fd0390894c9101
+ntfs3		8f5ae30d69d7543eee0d70083daf4de8fe15d585
+orangefs	2138e89cb066b40386b1d9ddd61253347d356474
+overlayfs	e98d6b6b9e258a6a4d6e8d9f7295a65c74cc8a73
+ubifs		99dbb2a1bd661418be33b1ff1462c09b7d2221cf
+v9fs		674b56aa57f9379854cb6798c3bbcef7e7b51ab7
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		e90dcba0a350836a5e1a1ac0f65f9e74644d7d3b
+zonefs		a42938e80357a13f8b8592111e63f2e33a919863
+vfs-brauner	f86ade9ec2f515acfa4990bfe7416cdf955d0b54
+vfs		b388ff0454fb0bc8261a6c777e49fb8f5b9fe599
+mm-hotfixes	b556a6a9f1846278cef8a90721e37e4cc246d4ef
+fs-current	5c9e747dc3795ef019ba941ce9770d4fb0a61b61
+kbuild-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+arc-current	d7b8f8e20813f0179d8ef519541a3527e7661d3a
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Url
+----		---
+origin		https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		../next-fixes#fixes
+ext4-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#fixes
+vfs-brauner-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	https://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	https://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+fscrypt		https://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-next
+btrfs		https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		https://github.com/ceph/ceph-client.git#master
+cifs		git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	https://git.kernel.org/pub/scm/linux/kernel/git/a.hindborg/linux.git#configfs-next
+ecryptfs	https://git.kernel.org/pub/scm/linux/kernel/git/tyhicks/ecryptfs.git#next
+dlm		https://git.kernel.org/pub/scm/linux/kernel/git/teigland/linux-dlm.git#next
+erofs		https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#dev
+exfat		https://git.kernel.org/pub/scm/linux/kernel/git/linkinjeon/exfat.git#dev
+exportfs	https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux.git#exportfs-next
+ext3		https://git.kernel.org/pub/scm/linux/kernel/git/jack/linux-fs.git#for_next
+ext4		https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#dev
+f2fs		https://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs.git#dev
+fsverity	https://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-next
+fuse		https://git.kernel.org/pub/scm/linux/kernel/git/mszeredi/fuse.git#for-next
+gfs2		https://git.kernel.org/pub/scm/linux/kernel/git/gfs2/linux-gfs2.git#for-next
+jfs		https://github.com/kleikamp/linux-shaggy.git#jfs-next
+ksmbd		https://github.com/smfrench/smb3-kernel.git#ksmbd-for-next
+nfs		git://git.linux-nfs.org/projects/trondmy/nfs-2.6.git#linux-next
+nfs-anna	git://git.linux-nfs.org/projects/anna/linux-nfs.git#linux-next
+nfsd		https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-next
+ntfs3		https://github.com/Paragon-Software-Group/linux-ntfs3.git#master
+orangefs	https://git.kernel.org/pub/scm/linux/kernel/git/hubcap/linux.git#for-next
+overlayfs	https://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#overlayfs-next
+ubifs		https://git.kernel.org/pub/scm/linux/kernel/git/rw/ubifs.git#next
+v9fs		https://github.com/martinetd/linux#9p-next
+v9fs-ericvh	https://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#ericvh/for-next
+xfs		https://git.kernel.org/pub/scm/fs/xfs/xfs-linux.git#for-next
+zonefs		https://git.kernel.org/pub/scm/linux/kernel/git/dlemoal/zonefs.git#for-next
+vfs-brauner	https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+mm-hotfixes	https://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+kbuild-current	https://git.kernel.org/pub/scm/linux/kernel/git/kbuild/linux.git#kbuild-fixes
+arc-current	https://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Tue, 09 Sep 2025 08:26:28 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 76eeb9b8de98 Linux 6.17-rc5
+Merging origin/master (f777d1112ee5 Merge tag 'vfs-6.17-rc6.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 76eeb9b8de98..f777d1112ee5
+Fast-forward (no commit created; -m option ignored)
+ block/fops.c                                           | 13 ++++++++-----
+ fs/coredump.c                                          |  4 ++++
+ fs/exec.c                                              |  2 +-
+ fs/fhandle.c                                           |  8 ++++++++
+ fs/fuse/dev.c                                          |  2 +-
+ fs/fuse/dir.c                                          |  3 ++-
+ fs/fuse/file.c                                         |  5 ++++-
+ fs/fuse/fuse_i.h                                       | 14 ++++++++++++++
+ fs/fuse/inode.c                                        | 16 ++++++++++++++++
+ fs/fuse/passthrough.c                                  |  5 +++++
+ fs/fuse/virtio_fs.c                                    |  2 +-
+ fs/namespace.c                                         |  2 +-
+ include/linux/fs.h                                     |  3 ++-
+ io_uring/rw.c                                          |  3 +++
+ .../filesystems/mount-notify/mount-notify_test.c       | 17 ++++++++---------
+ .../filesystems/mount-notify/mount-notify_test_ns.c    | 18 ++++++++----------
+ 16 files changed, 86 insertions(+), 31 deletions(-)
+Merging fixes/fixes (89be9a83ccf1 Linux 6.16-rc7)
+$ git merge -m Merge branch 'fixes' of ../next-fixes fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (d0b3b7b22dfa Linux 6.16-rc4)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (e1bf212d0604 fuse: virtio_fs: fix page fault for DAX page address)
+$ git merge -m Merge branch 'vfs.fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Already up to date.
+Merging fscrypt-current/for-current (8f5ae30d69d7 Linux 6.17-rc1)
+$ git merge -m Merge branch 'for-current' of https://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (8f5ae30d69d7 Linux 6.17-rc1)
+$ git merge -m Merge branch 'for-current' of https://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
+Already up to date.
+Merging btrfs-fixes/next-fixes (5fdd2d91176a Merge branch 'misc-6.17' into next-fixes)
+$ git merge -m Merge branch 'next-fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git btrfs-fixes/next-fixes
+Auto-merging MAINTAINERS
+Merge made by the 'ort' strategy.
+ MAINTAINERS          |  1 -
+ fs/btrfs/extent_io.c | 40 ++++++++++++++++++++++++++++++----------
+ fs/btrfs/inode.c     | 12 +++++++++++-
+ fs/btrfs/qgroup.c    |  6 ++++--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250909
```
