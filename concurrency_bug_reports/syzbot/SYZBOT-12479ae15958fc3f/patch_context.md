# Patch Context: SYZBOT-12479ae15958fc3f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=2ef435a872abc347dc0a92f1c213bb0af3cbf195

### Commit Message
```
[PATCH] fs: add might_sleep() annotation to iput() and more

When iput() drops the reference counter to zero, it may sleep via
inode_wait_for_writeback().  This happens rarely because it's usually
the dcache which evicts inodes, but really iput() should only ever be
called in contexts where sleeping is allowed.  This annotation allows
finding buggy callers.

Additionally, this patch annotates a few low-level functions that can
call iput() conditionally.

Cc: Mateusz Guzik <mjguzik@gmail.com>
Signed-off-by: Max Kellermann <max.kellermann@ionos.com>
Link: https://lore.kernel.org/20250917153632.2228828-1-max.kellermann@ionos.com
Reviewed-by: Jan Kara <jack@suse.cz>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 fs/inode.c | 18 ++++++++++++++++++
 1 file changed, 18 insertions(+)
```

### File: `fs/inode.c`

**Changed lines:**
```diff
+	might_sleep();
+
+	might_sleep();
+
+
+	might_sleep();
+
+
+	might_sleep();
+
+
+	might_sleep();
+
+	might_sleep();
+
+	might_sleep();
+
+	might_sleep();
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=84d39fb9d529f27d2f3d295430d1be0abdae7a6d

### Commit Message
```
[PATCH] Add linux-next specific files for 20251105

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   410 ++
 Next/Trees        |   410 ++
 Next/merge.log    | 10345 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11166 insertions(+)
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
+origin		17d85f33a83b84e7d36bc3356614ae06c90e7a08
+fixes		3a8660878839faadb4f1a6dd72c3179c1df56787
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	a20432b6571ddc02e86c549f582d61ac5a89ca40
+fscrypt-current	4eb587830a12e298004a427376975fdc6b745b1c
+fsverity-current	211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs-fixes	1892dd18856efcef1942d4089060f877e294ee9f
+vfs-fixes	00e782110428366d553c94401c2e46bbb2a1b2ac
+erofs-fixes	bb163a3997477c84c3e0cde42de7dba62bce3be8
+nfsd-fixes	4d3dbc2386fe051e44efad663e0ec828b98ab53f
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	e8bd877fb76bb9f35253e8f41ce0c772269934dd
+fscrypt		211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs		0be02ad4a47b4d2a9bc2eb569f499df3e7304f1c
+ceph		87ab14795a8935f19df304378f6acd9ec0a2f43a
+cifs		b540de9e3b4fab3b9e10f30714a6f5c1b2a50ec3
+configfs	462272dd734b568f0190d01e24f5257c1a763fae
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		8e40210788636619404871df07445fa4590138b4
+erofs		e2d3af0d64e5fe2ee269e8f082642f82bcca3903
+exfat		772a65ec60d57b5213094cdaffdac6546083a427
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		25554ea0b42b65dd1156430c711fc502292f4a5e
+ext4		c065b6046b3493a878c2ceb810aed845431badb4
+f2fs		e4384545e22024d39edc13c63433f37e31960671
+fsverity	211ddde0823f1442e4ad052a2f30f050145ccada
+fuse		cb403594701cd36f7f3f868258655d56f9afaf8e
+gfs2		9f336dedd209c55df2b978757c32ba8d8d879125
+jfs		cafc6679824a026998d93e7435f6005f64e515d2
+ksmbd		e6187655acfa2dd566ea2aed4522083f0bb940c3
+nfs		6146a0f1dfae5d37442a9ddcba012add260bceb0
+nfs-anna	9bb3baa9d1604cd20f49ae7dac9306b4037a0e7a
+nfsd		738ac6af2c3db51d4222aab56cbc675f10b7d343
+ntfs3		58bcc175c4c4fdec91da47bb60d78f6baa6f7af4
+orangefs	11f6bce77e27e82015a0d044e6c1eec8b139831a
+overlayfs	ad1423922781e6552f18d055a5742b1cff018cdc
+ubifs		99dbb2a1bd661418be33b1ff1462c09b7d2221cf
+v9fs		1f3e4142c0eb178089ea0cbc97506a061470ad27
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		0db22d7ee462c42c1284e98d47840932792c1adb
+zonefs		a42938e80357a13f8b8592111e63f2e33a919863
+vfs-brauner	c84cf85c7f3844ac431f7f88c2528f7cfe735636
+vfs		15f5e46385aa4804ef717bc4a37287fcfae7f9a2
+mm-hotfixes	41b16f0df30e5dfccaf4ad800dd7d6df82414aa6
+fs-current	0324f97bd9cef1e97eb8ab1500c86a508a2f3f54
+kbuild-current	43c2931a95e6b295bfe9e3b90dbe0f7596933e91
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
+Wed, 05 Nov 2025 09:20:59 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 6146a0f1dfae Linux 6.18-rc4
+Merging origin/master (17d85f33a83b Merge tag 'for-linus' of git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 6146a0f1dfae..17d85f33a83b
+Fast-forward (no commit created; -m option ignored)
+ MAINTAINERS                                   |  1 +
+ drivers/edac/versalnet_edac.c                 |  2 +-
+ drivers/infiniband/core/uverbs_std_types_cq.c |  1 +
+ drivers/infiniband/hw/bnxt_re/ib_verbs.c      | 11 ++---
+ drivers/infiniband/hw/efa/efa_verbs.c         | 16 ++++----
+ drivers/infiniband/hw/hns/hns_roce_cq.c       | 58 +++++++++++++++++++++++++--
+ drivers/infiniband/hw/hns/hns_roce_device.h   |  4 ++
+ drivers/infiniband/hw/hns/hns_roce_hw_v2.c    | 12 ++++--
+ drivers/infiniband/hw/hns/hns_roce_main.c     |  4 ++
+ drivers/infiniband/hw/hns/hns_roce_qp.c       |  2 -
+ drivers/infiniband/hw/irdma/pble.c            |  2 +-
+ drivers/infiniband/hw/irdma/type.h            |  2 +-
+ drivers/infiniband/hw/irdma/verbs.c           |  1 +
+ drivers/infiniband/hw/irdma/verbs.h           |  2 +-
+ fs/btrfs/extent_io.c                          |  8 ++++
+ fs/btrfs/file.c                               | 10 +++++
+ fs/btrfs/inode.c                              |  1 -
+ fs/btrfs/qgroup.c                             |  4 +-
+ fs/btrfs/tree-log.c                           |  3 ++
+ 19 files changed, 112 insertions(+), 32 deletions(-)
+Merging fixes/fixes (3a8660878839 Linux 6.18-rc1)
+$ git merge -m Merge branch 'fixes' of ../next-fixes fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (d0b3b7b22dfa Linux 6.16-rc4)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (a20432b6571d virtio-fs: fix incorrect check for fsvq->kobj)
+$ git merge -m Merge branch 'vfs.fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Merge made by the 'ort' strategy.
+ fs/afs/cell.c           | 78 +++++++++++++++++++++++++++++++++++++++++--------
+ fs/afs/dynroot.c        |  3 +-
+ fs/afs/internal.h       | 12 +++++++-
+ fs/afs/mntpt.c          |  3 +-
+ fs/afs/proc.c           |  3 +-
+ fs/afs/super.c          |  2 +-
+ fs/afs/vl_alias.c       |  3 +-
+ fs/bfs/inode.c          | 19 +++++++++++-
+ fs/fuse/virtio_fs.c     |  2 +-
+ fs/hostfs/hostfs_kern.c | 29 +++++++++++-------
+ fs/namespace.c          | 14 ++-------
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20251105
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=56325e8c68c0724d626f665773a5005dcf44e329

### Commit Message
```
[PATCH] landlock: fix splats from iput() after it started calling
 might_sleep()
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

At this point it is guaranteed this is not the last reference.

However, a recent addition of might_sleep() at top of iput() started
generating false-positives as it was executing for all values.

Remedy the problem by using the newly introduced iput_not_last().

Reported-by: syzbot+12479ae15958fc3f54ec@syzkaller.appspotmail.com
Closes: https://lore.kernel.org/all/68d32659.a70a0220.4f78.0012.GAE@google.com/
Fixes: 2ef435a872ab ("fs: add might_sleep() annotation to iput() and more")
Signed-off-by: Mateusz Guzik <mjguzik@gmail.com>
Link: https://patch.msgid.link/20251105212025.807549-2-mjguzik@gmail.com
Reviewed-by: Mickaël Salaün <mic@digikod.net>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 security/landlock/fs.c | 7 +++----
 1 file changed, 3 insertions(+), 4 deletions(-)
```

### File: `security/landlock/fs.c`

**Changed lines:**
```diff
-			 * walk.  Therefore the following call to iput() will
-			 * not sleep nor drop the inode because there is now at
-			 * least two references to it.
+			 * walk.  Therefore there are at least two references
+			 * on the inode.
-			iput(inode);
+			iput_not_last(inode);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=98bd8b16ae57e8f25c95d496fcde3dfdd8223d41

### Commit Message
```
[PATCH] Add linux-next specific files for 20251031

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  408 ++
 Next/Trees        |  408 ++
 Next/merge.log    | 9043 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9860 insertions(+)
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
+origin		e53642b87a4f4b03a8d7e5f8507fc3cd0c595ea6
+fixes		3a8660878839faadb4f1a6dd72c3179c1df56787
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	a20432b6571ddc02e86c549f582d61ac5a89ca40
+fscrypt-current	211ddde0823f1442e4ad052a2f30f050145ccada
+fsverity-current	211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs-fixes	1892dd18856efcef1942d4089060f877e294ee9f
+vfs-fixes	00e782110428366d553c94401c2e46bbb2a1b2ac
+erofs-fixes	2a13fc417f493e28bdd368785320dd4c2b3d732e
+nfsd-fixes	3e7f011c255582d7c914133785bbba1990441713
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	e8bd877fb76bb9f35253e8f41ce0c772269934dd
+fscrypt		211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs		8b39dcc552df10be6b5e08f11c4d49b094d8c496
+ceph		d74d6c0e98958aa0bdb6f0a93258a856bda58b97
+cifs		97dd975d1f78513c60c7b1dabcf4a10ba1cb3d9b
+configfs	462272dd734b568f0190d01e24f5257c1a763fae
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		8e40210788636619404871df07445fa4590138b4
+erofs		e2d3af0d64e5fe2ee269e8f082642f82bcca3903
+exfat		cf77a65e954d0fbdc0e62e97a09e3648fca66ef6
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		25554ea0b42b65dd1156430c711fc502292f4a5e
+ext4		c065b6046b3493a878c2ceb810aed845431badb4
+f2fs		e4384545e22024d39edc13c63433f37e31960671
+fsverity	211ddde0823f1442e4ad052a2f30f050145ccada
+fuse		cb403594701cd36f7f3f868258655d56f9afaf8e
+gfs2		e7c2e046c96bbfc1de779bcb236d718f37fb9f45
+jfs		cafc6679824a026998d93e7435f6005f64e515d2
+ksmbd		e53642b87a4f4b03a8d7e5f8507fc3cd0c595ea6
+nfs		dcb6fa37fd7bc9c3d2b066329b0d27dedf8becaa
+nfs-anna	9bb3baa9d1604cd20f49ae7dac9306b4037a0e7a
+nfsd		a2b7f44d33e9b2df17bb5f15bd0bb258ea2b6115
+ntfs3		9948dcb2f7b5a1bf8e8710eafaf6016e00be3ad6
+orangefs	11f6bce77e27e82015a0d044e6c1eec8b139831a
+overlayfs	ad1423922781e6552f18d055a5742b1cff018cdc
+ubifs		99dbb2a1bd661418be33b1ff1462c09b7d2221cf
+v9fs		a7ebee82ce9c7d6063b7ed3c0efd627496986b8d
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		f477af0cfa0487eddec66ffe10fd9df628ba6f52
+zonefs		a42938e80357a13f8b8592111e63f2e33a919863
+vfs-brauner	34a91b9c3a7013fa06d9738a9c22d94e5a322154
+vfs		15f5e46385aa4804ef717bc4a37287fcfae7f9a2
+mm-hotfixes	19b71f3b1d2d73dae8a98586b01583f95a692204
+fs-current	24815ce5f39319977d5a19aa7f94930e9f72d400
+kbuild-current	cf20852500d2895d1db22b69d87281aca2e7b5d0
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
+Fri, 31 Oct 2025 08:19:08 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at e53642b87a4f Merge tag 'v6.18-rc3-smb-server-fixes' of git://git.samba.org/ksmbd
+Merging origin/master (e53642b87a4f Merge tag 'v6.18-rc3-smb-server-fixes' of git://git.samba.org/ksmbd)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Already up to date.
+Merging fixes/fixes (3a8660878839 Linux 6.18-rc1)
+$ git merge -m Merge branch 'fixes' of ../next-fixes fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (d0b3b7b22dfa Linux 6.16-rc4)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (a20432b6571d virtio-fs: fix incorrect check for fsvq->kobj)
+$ git merge -m Merge branch 'vfs.fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Merge made by the 'ort' strategy.
+ fs/afs/cell.c           | 78 +++++++++++++++++++++++++++++++++++++++++--------
+ fs/afs/dynroot.c        |  3 +-
+ fs/afs/internal.h       | 12 +++++++-
+ fs/afs/mntpt.c          |  3 +-
+ fs/afs/proc.c           |  3 +-
+ fs/afs/super.c          |  2 +-
+ fs/afs/vl_alias.c       |  3 +-
+ fs/bfs/inode.c          | 19 +++++++++++-
+ fs/fuse/virtio_fs.c     |  2 +-
+ fs/hostfs/hostfs_kern.c | 29 +++++++++++-------
+ fs/namespace.c          | 14 ++-------
+ fs/proc/generic.c       | 12 ++++++--
+ 12 files changed, 134 insertions(+), 46 deletions(-)
+Merging fscrypt-current/for-current (211ddde0823f Linux 6.18-rc2)
+$ git merge -m Merge branch 'for-current' of https://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (211ddde0823f Linux 6.18-rc2)
+$ git merge -m Merge branch 'for-current' of https://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
+Already up to date.
+Merging btrfs-fixes/next-fixes (1892dd18856e Merge branch 'misc-6.18' into next-fixes)
+$ git merge -m Merge branch 'next-fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git btrfs-fixes/next-fixes
+Merge made by the 'ort' strategy.
+ fs/btrfs/extent_io.c |  8 ++++++++
+ fs/btrfs/file.c      | 10 ++++++++++
+ fs/btrfs/inode.c     |  1 -
+ fs/btrfs/qgroup.c    |  4 +++-
+ fs/btrfs/tree-log.c  |  3 +++
+ 5 files changed, 24 insertions(+), 2 deletions(-)
+Merging vfs-fixes/fixes (00e782110428 nfs4_setup_readdir(): insufficient locking for ->d_parent->d_inode dereferencing)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git vfs-fixes/fixes
+Auto-merging fs/nfs/nfs4proc.c
+Merge made by the 'ort' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20251031
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ce7f1a983b074f6cf8609068088ca3182c569ee4

### Commit Message
```
[PATCH] Add linux-next specific files for 20250923

Signed-off-by: Mark Brown <broonie@kernel.org>
---
 Next/SHA1s        |   409 ++
 Next/Trees        |   409 ++
 Next/merge.log    | 15436 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16255 insertions(+)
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
+origin		07e27ad16399afcd693be20211b0dfae63e0615f
+fixes		89be9a83ccf1f88522317ce02f854f30d6115c41
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	66d938e89e940e512f4c3deac938ecef399c13f9
+fscrypt-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+fsverity-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+btrfs-fixes	c0c2101816fa74835999423f4ed7653c6b1bf998
+vfs-fixes	00e782110428366d553c94401c2e46bbb2a1b2ac
+erofs-fixes	f83ec76bf285bea5727f478a68b894f5543ca76e
+nfsd-fixes	bee47cb026e762841f3faece47b51f985e215edb
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	e8bd877fb76bb9f35253e8f41ce0c772269934dd
+fscrypt		19591f7e781fd1e68228f5b3bee60be6425af886
+btrfs		46c0b589c14b2b2731d65a44f1ba2dff470333a7
+ceph		c22ec9a59b43cf4a274c44f445348905c3f10fd0
+cifs		f44737af02da3065251e69ef997e3cf79d02290f
+configfs	462272dd734b568f0190d01e24f5257c1a763fae
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		8e40210788636619404871df07445fa4590138b4
+erofs		7d5edf02769702ea33851030a156e98315a460e8
+exfat		a87a82f87c8101fe5124ec7fa19c5e9ab44a1b0a
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		ccb5d3bf81a36a57bc03a0596e221fddbeb215f5
+ext4		9d98cf4632258720f18265a058e62fde120c0151
+f2fs		c872b6279cd26762339ff02513e2a3f16149a6f1
+fsverity	a1f692fd69ccdbe1e492d366788b63227d429753
+fuse		ebbe7d7bb1eae4db32554562f0e228824ab1f135
+gfs2		28c4d9bc0708956c1a736a9e49fee71b65deee81
+jfs		cafc6679824a026998d93e7435f6005f64e515d2
+ksmbd		f7f89250175e0a82e99ed66da7012e869c36497d
+nfs		07e27ad16399afcd693be20211b0dfae63e0615f
+nfs-anna	38074de35b015df5623f524d6f2b49a0cd395c40
+nfsd		6c15463c4511d26f2a820f63f5b76624a71afc44
+ntfs3		7d460636b6402343ca150682f7bae896c4ff2a76
+orangefs	7f1118832206c889daffb32a84dcee59e395878d
+overlayfs	e98d6b6b9e258a6a4d6e8d9f7295a65c74cc8a73
+ubifs		99dbb2a1bd661418be33b1ff1462c09b7d2221cf
+v9fs		e8fe3f07a357c39d429e02ca34f740692d88967a
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		fc0d192303bd385ac24dc52eb31ceb6ca7e027d0
+zonefs		a42938e80357a13f8b8592111e63f2e33a919863
+vfs-brauner	8a606bb102db807db37ab66add049e7f6c99dbc0
+vfs		733fd00f8224b09856134d279beff9aebc07214a
+mm-hotfixes	9f61aca16662ca0fc7b3ce93d2afbaa677b6698a
+fs-current	2c0a77ce0db51fbd1a9b7a0810ef8f9a1c432132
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
+Mon, 22 Sep 2025 14:48:17 +0200
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  39% (4211/10636)
+HEAD is now at 07e27ad16399a Linux 6.17-rc7
+Merging origin/master (07e27ad16399a Linux 6.17-rc7)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Already up to date.
+Merging fixes/fixes (89be9a83ccf1f Linux 6.16-rc7)
+$ git merge -m Merge branch 'fixes' of ../next-fixes fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (d0b3b7b22dfa1 Linux 6.16-rc4)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (66d938e89e940 netfs: Prevent duplicate unlocking)
+$ git merge -m Merge branch 'vfs.fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Merge made by the 'ort' strategy.
+ fs/netfs/buffered_write.c | 2 +-
+ 1 file changed, 1 insertion(+), 1 deletion(-)
+Merging fscrypt-current/for-current (8f5ae30d69d75 Linux 6.17-rc1)
+$ git merge -m Merge branch 'for-current' of https://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (8f5ae30d69d75 Linux 6.17-rc1)
+$ git merge -m Merge branch 'for-current' of https://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
+Already up to date.
+Merging btrfs-fixes/next-fixes (c0c2101816fa7 Merge branch 'misc-6.17' into next-fixes)
+$ git merge -m Merge branch 'next-fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git btrfs-fixes/next-fixes
+Merge made by the 'ort' strategy.
+Merging vfs-fixes/fixes (00e7821104283 nfs4_setup_readdir(): insufficient locking for ->d_parent->d_inode dereferencing)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git vfs-fixes/fixes
+Merge made by the 'ort' strategy.
+ fs/nfs/nfs4proc.c | 2 ++
+ 1 file changed, 2 insertions(+)
+Merging erofs-fixes/fixes (f83ec76bf285b Linux 6.17-rc6)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git erofs-fixes/fixes
+Already up to date.
+Merging nfsd-fixes/nfsd-fixes (bee47cb026e76 sunrpc: fix handling of server side tls alerts)
+$ git merge -m Merge branch 'nfsd-fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux nfsd-fixes/nfsd-fixes
+Already up to date.
+Merging v9fs-fixes/fixes/next (2014c95afecee Linux 6.14-rc1)
+$ git merge -m Merge branch 'fixes/next' of https://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git v9fs-fixes/fixes/next
+Already up to date.
+Merging overlayfs-fixes/ovl-fixes (e8bd877fb76bb ovl: fix possible double unlink)
+$ git merge -m Merge branch 'ovl-fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git overlayfs-fixes/ovl-fixes
+Already up to date.
+Merging fscrypt/for-next (19591f7e781fd fscrypt: use HMAC-SHA512 library for HKDF)
+$ git merge -m Merge branch 'for-next' of https://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt/for-next
+Merge made by the 'ort' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250923
```
