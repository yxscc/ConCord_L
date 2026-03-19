# Patch Context: SYZBOT-56fbf4c7ddf65e95

## Section 1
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

## Section 2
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

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9517b82d8d422d426a988b213fdd45c6b417b86d

### Commit Message
```
[PATCH] nbd: defer config put in recv_work

There is one uaf issue in recv_work when running NBD_CLEAR_SOCK and
NBD_CMD_RECONFIGURE:
  nbd_genl_connect     // conf_ref=2 (connect and recv_work A)
  nbd_open	       // conf_ref=3
  recv_work A done     // conf_ref=2
  NBD_CLEAR_SOCK       // conf_ref=1
  nbd_genl_reconfigure // conf_ref=2 (trigger recv_work B)
  close nbd	       // conf_ref=1
  recv_work B
    config_put         // conf_ref=0
    atomic_dec(&config->recv_threads); -> UAF

Or only running NBD_CLEAR_SOCK:
  nbd_genl_connect   // conf_ref=2
  nbd_open 	     // conf_ref=3
  NBD_CLEAR_SOCK     // conf_ref=2
  close nbd
    nbd_release
      config_put     // conf_ref=1
  recv_work
    config_put 	     // conf_ref=0
    atomic_dec(&config->recv_threads); -> UAF

Commit 87aac3a80af5 ("nbd: call nbd_config_put() before notifying the
waiter") moved nbd_config_put() to run before waking up the waiter in
recv_work, in order to ensure that nbd_start_device_ioctl() would not
be woken up while nbd->task_recv was still uncleared.

However, in nbd_start_device_ioctl(), after being woken up it explicitly
calls flush_workqueue() to make sure all current works are finished.
Therefore, there is no need to move the config put ahead of the wakeup.

Move nbd_config_put() to the end of recv_work, so that the reference is
held for the whole lifetime of the worker thread. This makes sure the
config cannot be freed while recv_work is still running, even if clear
+ reconfigure interleave.

In addition, we don't need to worry about recv_work dropping the last
nbd_put (which causes deadlock):

path A (netlink with NBD_CFLAG_DESTROY_ON_DISCONNECT):
  connect  // nbd_refs=1 (trigger recv_work)
  open nbd // nbd_refs=2
  NBD_CLEAR_SOCK
  close nbd
    nbd_release
      nbd_disconnect_and_put
        flush_workqueue // recv_work done
      nbd_config_put
        nbd_put // nbd_refs=1
      nbd_put // nbd_refs=0
        queue_work

path B (netlink without NBD_CFLAG_DESTROY_ON_DISCONNEC
```

### File: `drivers/block/nbd.c`

**Changed lines:**
```diff
-	nbd_config_put(nbd);
+	nbd_config_put(nbd);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=df5d79720b152e7ff058f11ed7e88d5b5c8d2a0c

### Commit Message
```
[PATCH] Add linux-next specific files for 20251106

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   410 ++
 Next/Trees        |   410 ++
 Next/merge.log    | 10901 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11722 insertions(+)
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
+origin		dc77806cf3b4788d328fddf245e86c5b529f31a2
+fixes		3a8660878839faadb4f1a6dd72c3179c1df56787
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	75fdd57499a392e97fc0cff8df64e44472c07f2f
+fscrypt-current	1e39da974ce621ed874c6d3aaf65ad14848c9f0d
+fsverity-current	211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs-fixes	4f0e317ac310e27d3e4f20d9a8d479c49bc30396
+vfs-fixes	00e782110428366d553c94401c2e46bbb2a1b2ac
+erofs-fixes	bb163a3997477c84c3e0cde42de7dba62bce3be8
+nfsd-fixes	4d3dbc2386fe051e44efad663e0ec828b98ab53f
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	e8bd877fb76bb9f35253e8f41ce0c772269934dd
+fscrypt		211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs		6a58f7761975350f3efda1a13733729aca87a151
+ceph		87ab14795a8935f19df304378f6acd9ec0a2f43a
+cifs		1145e2a0f75b90d5d78ad5a141818fe6190044c3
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
+vfs-brauner	e90fbb585e649de5a3d9834fc3f9089fa2b087e6
+vfs		15f5e46385aa4804ef717bc4a37287fcfae7f9a2
+mm-hotfixes	223ce0845db78684f61b51d5c255882af8281983
+fs-current	bcaaa3daabdd706f211ad99ee51b424da2643a20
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
+Thu, 06 Nov 2025 08:45:22 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 17d85f33a83b Merge tag 'for-linus' of git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma
+Merging origin/master (dc77806cf3b4 Merge tag 'rust-fixes-6.18' of git://git.kernel.org/pub/scm/linux/kernel/git/ojeda/linux)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 17d85f33a83b..dc77806cf3b4
+Fast-forward (no commit created; -m option ignored)
+ MAINTAINERS                                        |  3 ++-
+ arch/loongarch/Makefile                            |  2 +-
+ arch/x86/Makefile                                  |  2 +-
+ arch/x86/include/asm/runtime-const.h               |  4 +++
+ arch/x86/include/asm/uaccess_64.h                  | 10 ++++----
+ arch/x86/kernel/cpu/common.c                       |  6 ++++-
+ drivers/media/common/videobuf2/videobuf2-v4l2.c    |  5 ++++
+ drivers/media/pci/cx18/cx18-driver.c               |  9 +++----
+ drivers/media/pci/cx18/cx18-ioctl.c                | 30 ++++++++++++++--------
+ drivers/media/pci/cx18/cx18-ioctl.h                |  8 +++---
+ drivers/media/pci/ivtv/ivtv-driver.c               | 11 +++-----
+ drivers/media/pci/ivtv/ivtv-ioctl.c                | 22 ++++++++++++----
+ drivers/media/pci/ivtv/ivtv-ioctl.h                |  6 +++--
+ drivers/media/usb/uvc/uvc_driver.c                 | 15 ++++++++++-
+ drivers/media/v4l2-core/v4l2-subdev.c              |  2 +-
+ drivers/platform/x86/Kconfig                       |  2 +-
+ drivers/platform/x86/dell/dell-wmi-base.c          | 12 +++++++++
+ .../platform/x86/intel/int3472/clk_and_regulator.c |  5 +---
+ drivers/platform/x86/intel/int3472/led.c           |  2 +-
+ include/linux/platform_data/x86/int3472.h          |  1 -
+ include/uapi/linux/input-event-codes.h             | 12 +++++++++
+ rust/Makefile                                      | 15 ++++++++++-
+ rust/kernel/devres.rs                              |  2 +-
+ rust/kernel/sync/condvar.rs                        |  2 +-
+ 24 files changed, 133 insertions(+), 55 deletions(-)
+Merging fixes/fixes (3a8660878839 Linux 6.18-rc1)
+$ git merge -m Merge branch 'fixes' of ../next-fixes fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (d0b3b7b22dfa Linux 6.16-rc4)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (75fdd57499a3 Merge patch series "sb_min_blocksize() fixes")
+$ git merge -m Merge branch 'vfs.fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Auto-merging fs/xfs/xfs_super.c
+Merge made by the 'ort' strategy.
+ block/bdev.c            |  2 +-
+ fs/afs/cell.c           | 78 +++++++++++++++++++++++++++++++++++++++++--------
+ fs/afs/dynroot.c        |  3 +-
+ fs/afs/internal.h       | 12 +++++++-
+ fs/afs/mntpt.c          |  3 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20251106
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9823120909776bbca58a3c55ef1f27d49283c1f3

### Commit Message
```
[PATCH] Add linux-next specific files for 20251103

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  408 ++
 Next/Trees        |  408 ++
 Next/merge.log    | 9540 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10357 insertions(+)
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
+origin		6146a0f1dfae5d37442a9ddcba012add260bceb0
+fixes		3a8660878839faadb4f1a6dd72c3179c1df56787
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	a20432b6571ddc02e86c549f582d61ac5a89ca40
+fscrypt-current	211ddde0823f1442e4ad052a2f30f050145ccada
+fsverity-current	211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs-fixes	1892dd18856efcef1942d4089060f877e294ee9f
+vfs-fixes	00e782110428366d553c94401c2e46bbb2a1b2ac
+erofs-fixes	3bf692888f2707392872a69cd125c800778e72e2
+nfsd-fixes	3e7f011c255582d7c914133785bbba1990441713
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	e8bd877fb76bb9f35253e8f41ce0c772269934dd
+fscrypt		211ddde0823f1442e4ad052a2f30f050145ccada
+btrfs		8b39dcc552df10be6b5e08f11c4d49b094d8c496
+ceph		d74d6c0e98958aa0bdb6f0a93258a856bda58b97
+cifs		c24059424a07c07333a8160f6a78a672cf6fd7b3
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
+gfs2		9f336dedd209c55df2b978757c32ba8d8d879125
+jfs		cafc6679824a026998d93e7435f6005f64e515d2
+ksmbd		e53642b87a4f4b03a8d7e5f8507fc3cd0c595ea6
+nfs		dcb6fa37fd7bc9c3d2b066329b0d27dedf8becaa
+nfs-anna	9bb3baa9d1604cd20f49ae7dac9306b4037a0e7a
+nfsd		493b808398e4c5d61d2ce0180e97acd49af63020
+ntfs3		58bcc175c4c4fdec91da47bb60d78f6baa6f7af4
+orangefs	11f6bce77e27e82015a0d044e6c1eec8b139831a
+overlayfs	ad1423922781e6552f18d055a5742b1cff018cdc
+ubifs		99dbb2a1bd661418be33b1ff1462c09b7d2221cf
+v9fs		a7ebee82ce9c7d6063b7ed3c0efd627496986b8d
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		0db22d7ee462c42c1284e98d47840932792c1adb
+zonefs		a42938e80357a13f8b8592111e63f2e33a919863
+vfs-brauner	08479c4ebca2fdfc10eedd90bd81b58ed6cd4c21
+vfs		15f5e46385aa4804ef717bc4a37287fcfae7f9a2
+mm-hotfixes	968964975445fcaabffb5f656e47b5930d0e5e8f
+fs-current	a0aef97bd387ade6a46a162cc3bebb951d24fdc6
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
+Mon, 03 Nov 2025 08:22:44 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at e53642b87a4f Merge tag 'v6.18-rc3-smb-server-fixes' of git://git.samba.org/ksmbd
+Merging origin/master (6146a0f1dfae Linux 6.18-rc4)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating e53642b87a4f..6146a0f1dfae
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   1 +
+ CREDITS                                            |   4 +
+ .../bindings/net/microchip,sparx5-switch.yaml      |   4 +-
+ .../devicetree/bindings/sound/qcom,pm4125-sdw.yaml |   4 +-
+ Documentation/netlink/specs/dpll.yaml              |   2 +
+ Documentation/networking/netconsole.rst            |   3 -
+ MAINTAINERS                                        |  16 +-
+ Makefile                                           |   2 +-
+ arch/arm64/net/bpf_jit_comp.c                      |   5 +-
+ arch/s390/Kconfig                                  |   1 -
+ arch/s390/configs/debug_defconfig                  |  14 +-
+ arch/s390/configs/defconfig                        |  14 +-
+ arch/s390/configs/zfcpdump_defconfig               |   1 -
+ arch/s390/crypto/phmac_s390.c                      |  52 ++++---
+ arch/s390/include/asm/pci.h                        |   1 -
+ arch/s390/mm/dump_pagetables.c                     |  19 +--
+ arch/s390/pci/pci_event.c                          |   4 +-
+ arch/s390/pci/pci_irq.c                            |   9 +-
+ arch/x86/Makefile                                  |   2 +-
+ arch/x86/events/intel/core.c                       |   1 +
+ arch/x86/events/intel/ds.c                         |   3 +-
+ arch/x86/events/intel/uncore.c                     |   1 +
+ arch/x86/include/asm/intel-family.h                |   6 +-
+ arch/x86/include/asm/page_64.h                     |   3 +
+ arch/x86/kernel/cpu/amd.c                          |  12 +-
+ arch/x86/kernel/cpu/microcode/amd.c                |  20 ++-
+ arch/x86/kernel/fpu/core.c                         |   3 +
+ arch/x86/net/bpf_jit_comp.c                        |   2 +-
+ block/blk-crypto.c                                 |   2 +-
+ drivers/acpi/acpi_mrrm.c                           |   3 +
+ drivers/acpi/acpi_video.c                          |   4 +-
+ drivers/acpi/button.c                              |   4 +-
+ drivers/acpi/fan.h                                 |   7 +-
+ drivers/acpi/fan_attr.c                            |   2 +-
+ drivers/acpi/fan_core.c                            |  36 +++--
+ drivers/acpi/fan_hwmon.c                           |  11 +-
+ drivers/acpi/spcr.c                                |   2 +-
+ drivers/base/regmap/regmap-slimbus.c               |   6 +-
+ drivers/bcma/main.c                                |   6 +
+ drivers/block/null_blk/main.c                      |   1 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20251103
```
