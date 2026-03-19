# Patch Context: SYZBOT-8e4be574cb8c4014

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=2c923c845768a0f0e34b8161d70bc96525385782

### Commit Message
```
[PATCH] Add linux-next specific files for 20250619

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  404 +++
 Next/Trees        |  406 +++
 Next/merge.log    | 6746 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 7557 insertions(+)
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
+origin		74b4cc9b8780bfe8a3992c9ac0033bf22ac01f19
+fixes		b3c623b9a94f7f798715c87e7a75ceeecf15292f
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	dd2d6b7f6f519d078a866a36a625b0297d81c5bc
+fscrypt-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+fsverity-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+btrfs-fixes	336f36773aec57d6bb6e33e46f6121bca13d33a0
+vfs-fixes	a9ea6b0629a5a91d11db9318fba45a2e058babb1
+erofs-fixes	30b58444807c93bffeaba7d776110f2a909d2f9a
+nfsd-fixes	3f55e4725b3bdfe1a05ba2794c8921067234f09d
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	30d47908f1a6a7b417220c027d377fa5d2ed6c2e
+fscrypt		f15a26b2ffbc9890e450a2112d24cb9890e10536
+btrfs		16c8acff754d0830594e5860eaf6f3a9293c08a6
+ceph		b828b4bf29d10a3e505a76a39c4daea969e19dc9
+cifs		efc311c1895dd5330a2814110acbd4e75a25ab57
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6f8b4788266c7df3b7cfc6c665f663b4c3d09aad
+erofs		b4a29efc51461edf1a02e9da656d4480cabd24b0
+exfat		46a557694b464881b3c2c4a0ba389a6436419a37
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		a099b09a3342a0b28ea330e405501b5b4d0424b4
+ext4		7acd1b315cdcc03b11a3aa1f9c9c85d99ddb4f0e
+f2fs		ba8dac350faf16afc129ce6303ca4feaf083ccb1
+fsverity	b59e04b8a1a0d76adb8335f8b46f049fd9af17c2
+fuse		dabb90391028799fb524680feb4eb96eb904ca6f
+gfs2		fe4281644c62ce9385d3b9165e27d6c86ae0a845
+jfs		5dff41a86377563f7a2b968aae00d25b4ceb37c9
+ksmbd		4ea0bb8aaedfad8e695429cda6bd1c8b0dad0844
+nfs		e04c78d86a9699d136910cfc0bdcf01087e3267e
+nfs-anna	f95925cc1ba990488b77f71eedccbe7b156ae22b
+nfsd		45afe5b47dacbba26ddf7d21807e403ed32d0564
+ntfs3		7fe02e107612b8322c4f30c3024b4e09e545e71f
+orangefs	4dc784e92d4fcf22ae785ee5a7918458f11b06c0
+overlayfs	6f9ccdad0feaef58b05f07e0fc9d31004147177c
+ubifs		2b6d96503255a3ed676cd70f8368870c6d6a25c6
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		db44d088a5ab030b741a3adf2e7b181a8a6dcfbe
+zonefs		6982100bb8297c46122cac4f684dcf44cb7d0d8c
+vfs-brauner	60663782d7bc5f90d1a0bc3c98810b04e4da0692
+vfs		a509e7cf622bc7ce3f45b1c7047fc2a5e9bea869
+mm-hotfixes	75856c59ae536a369ac79c1b8f5f5c002a9f5c70
+fs-current	fe7ba7e5419658b09920dcac5764e59f21a62751
+kbuild-current	e04c78d86a9699d136910cfc0bdcf01087e3267e
+arc-current	179e949719fe81219a3e23f1e716ac2d02eea845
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
+ext4-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#fixes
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
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/a.hindborg/linux.git#configfs-next
+ecryptfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/tyhicks/ecryptfs.git#next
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
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+fs-current	git	linux-next
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 19 Jun 2025 09:06:21 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 52da431bf03b Merge tag 'libnvdimm-fixes-6.16-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/nvdimm/nvdimm
+Merging origin/master (74b4cc9b8780 Merge tag 'cgroup-for-6.16-rc2-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tj/cgroup)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 52da431bf03b..74b4cc9b8780
+Fast-forward (no commit created; -m option ignored)
+ MAINTAINERS                           |  2 +-
+ arch/arm64/lib/crypto/poly1305-glue.c |  4 +--
+ drivers/ata/ahci.c                    | 39 ++++++++++++++++++++++++-----
+ drivers/ata/libata-acpi.c             | 24 ++++++++++++------
+ drivers/ata/pata_cs5536.c             |  2 +-
+ drivers/ata/pata_macio.c              |  2 +-
+ drivers/ata/pata_via.c                |  9 +++----
+ include/linux/libata.h                |  7 +++---
+ kernel/cgroup/legacy_freezer.c        |  3 +--
+ kernel/sched/core.c                   |  4 +--
+ kernel/sched/ext.c                    | 17 ++++++++-----
+ kernel/sched/ext.h                    |  2 ++
+ kernel/trace/trace_functions_graph.c  |  6 +++++
+ kernel/workqueue.c                    |  3 ++-
+ lib/crypto/Makefile                   |  4 +++
+ lib/crypto/aescfb.c                   |  8 +++---
+ lib/crypto/aesgcm.c                   | 46 +++++++++++++++++------------------
+ security/selinux/xfrm.c               |  2 +-
+ 18 files changed, 117 insertions(+), 67 deletions(-)
+Merging fixes/fixes (b3c623b9a94f Merge tag 'thermal-6.15-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (4bbf9020becb Linux 6.13-rc4)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (dd2d6b7f6f51 fs: drop assert in file_seek_cur_needs_f_lock)
+$ git merge -m Merge branch 'vfs.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Already up to date.
+Merging fscrypt-current/for-current (0af2f6be1b42 Linux 6.15-rc1)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (0af2f6be1b42 Linux 6.15-rc1)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
+Already up to date.
+Merging btrfs-fixes/next-fixes (336f36773aec Merge branch 'misc-6.16' into next-fixes)
+$ git merge -m Merge branch 'next-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git btrfs-fixes/next-fixes
+Merge made by the 'ort' strategy.
+Merging vfs-fixes/fixes (a9ea6b0629a5 replace collect_mounts()/drop_collected_mounts() with safer variant)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git vfs-fixes/fixes
+Merge made by the 'ort' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250619
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=5d4809e25903ab8e74034c1f23c787fd26d52934

### Commit Message
```
[PATCH] Add linux-next specific files for 20250620

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  404 +++
 Next/Trees        |  406 +++
 Next/merge.log    | 7234 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 8045 insertions(+)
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
+origin		5c8013ae2e86ec36b07500ba4cacb14ab4d6f728
+fixes		b3c623b9a94f7f798715c87e7a75ceeecf15292f
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	c696307648ead5dc425cd825f1aa33e5271794af
+fscrypt-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+fsverity-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+btrfs-fixes	3390d313884904f9f9020c33c0f07df44cc9d358
+vfs-fixes	a9ea6b0629a5a91d11db9318fba45a2e058babb1
+erofs-fixes	30b58444807c93bffeaba7d776110f2a909d2f9a
+nfsd-fixes	94d10a4dba0bc482f2b01e39f06d5513d0f75742
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	e0d7c8ba392ec002d401d11c2706c298182a814e
+fscrypt		652fbf527daf11ff6cdafb2cbeb838a6e035fefc
+btrfs		74de5e3d5a52a01e550c3f9d4432e3afb8e0ea7d
+ceph		b828b4bf29d10a3e505a76a39c4daea969e19dc9
+cifs		6d44533d33bbaf3b8b6af81132e6a01d24c0161b
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6f8b4788266c7df3b7cfc6c665f663b4c3d09aad
+erofs		b4a29efc51461edf1a02e9da656d4480cabd24b0
+exfat		46a557694b464881b3c2c4a0ba389a6436419a37
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		a099b09a3342a0b28ea330e405501b5b4d0424b4
+ext4		7acd1b315cdcc03b11a3aa1f9c9c85d99ddb4f0e
+f2fs		ba8dac350faf16afc129ce6303ca4feaf083ccb1
+fsverity	b59e04b8a1a0d76adb8335f8b46f049fd9af17c2
+fuse		dabb90391028799fb524680feb4eb96eb904ca6f
+gfs2		fe4281644c62ce9385d3b9165e27d6c86ae0a845
+jfs		5dff41a86377563f7a2b968aae00d25b4ceb37c9
+ksmbd		4ea0bb8aaedfad8e695429cda6bd1c8b0dad0844
+nfs		e04c78d86a9699d136910cfc0bdcf01087e3267e
+nfs-anna	f95925cc1ba990488b77f71eedccbe7b156ae22b
+nfsd		45afe5b47dacbba26ddf7d21807e403ed32d0564
+ntfs3		7fe02e107612b8322c4f30c3024b4e09e545e71f
+orangefs	4dc784e92d4fcf22ae785ee5a7918458f11b06c0
+overlayfs	6f9ccdad0feaef58b05f07e0fc9d31004147177c
+ubifs		2b6d96503255a3ed676cd70f8368870c6d6a25c6
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		db44d088a5ab030b741a3adf2e7b181a8a6dcfbe
+zonefs		6982100bb8297c46122cac4f684dcf44cb7d0d8c
+vfs-brauner	b71957b5e35d0a4ee25eabe37429c62afc6cf6b1
+vfs		c9a724094f4477fb2ac6e1e26170576861dd35df
+mm-hotfixes	1ead59b7b110edb7ae5ed80a200a6d4ab7340e4f
+fs-current	6a822ae54282624315718adc6eb9ce823353d34e
+kbuild-current	e04c78d86a9699d136910cfc0bdcf01087e3267e
+arc-current	179e949719fe81219a3e23f1e716ac2d02eea845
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
+ext4-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#fixes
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
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/a.hindborg/linux.git#configfs-next
+ecryptfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/tyhicks/ecryptfs.git#next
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
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+fs-current	git	linux-next
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 20 Jun 2025 08:21:49 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 74b4cc9b8780 Merge tag 'cgroup-for-6.16-rc2-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tj/cgroup
+Merging origin/master (5c8013ae2e86 Merge tag 'net-6.16-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 74b4cc9b8780..5c8013ae2e86
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   8 +-
+ Documentation/netlink/specs/ethtool.yaml           |   3 +
+ .../process/embargoed-hardware-issues.rst          |   1 +
+ MAINTAINERS                                        |   5 +-
+ drivers/atm/atmtcp.c                               |   4 +-
+ drivers/hwmon/ftsteutates.c                        |   9 +-
+ drivers/hwmon/ltc4282.c                            |   7 -
+ drivers/hwmon/occ/common.c                         | 238 +++---
+ drivers/net/can/m_can/tcan4x5x-core.c              |   9 +-
+ drivers/net/ethernet/airoha/airoha_eth.c           |  27 +-
+ drivers/net/ethernet/airoha/airoha_ppe.c           |   4 +-
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |  87 ++-
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ulp.c      |  24 +-
+ drivers/net/ethernet/faraday/Kconfig               |   1 +
+ drivers/net/ethernet/intel/e1000e/netdev.c         |  14 +-
+ drivers/net/ethernet/intel/e1000e/ptp.c            |   8 +-
+ drivers/net/ethernet/intel/ice/ice_arfs.c          |  48 ++
+ drivers/net/ethernet/intel/ice/ice_eswitch.c       |   6 +-
+ .../ethernet/marvell/octeontx2/nic/otx2_common.c   |   4 +-
+ .../ethernet/mellanox/mlxbf_gige/mlxbf_gige_main.c |   6 +-
+ drivers/net/ethernet/meta/fbnic/fbnic_fw.c         |   5 +-
+ drivers/net/ethernet/microchip/lan743x_ptp.h       |   4 +-
+ drivers/net/ethernet/pensando/ionic/ionic_main.c   |   3 +-
+ drivers/net/ethernet/ti/icssg/icssg_common.c       |  19 +-
+ drivers/net/wireless/ath/ath12k/core.c             |   4 +-
+ drivers/net/wireless/ath/ath12k/core.h             |  10 +-
+ drivers/net/wireless/ath/ath12k/debugfs.c          |  58 --
+ drivers/net/wireless/ath/ath12k/debugfs.h          |   7 -
+ drivers/net/wireless/ath/ath12k/mac.c              | 394 +++++++++-
+ drivers/net/wireless/ath/ath12k/mac.h              |   2 +
+ drivers/net/wireless/ath/ath12k/wmi.c              | 829 ++++++++++++++++++++-
+ drivers/net/wireless/ath/ath12k/wmi.h              | 180 ++++-
+ drivers/net/wireless/ath/ath6kl/bmi.c              |   4 +-
+ drivers/net/wireless/ath/carl9170/usb.c            |  19 +-
+ drivers/net/wireless/intel/iwlwifi/dvm/main.c      |   1 +
+ drivers/net/wireless/intel/iwlwifi/mld/mld.c       |   1 +
+ drivers/net/wireless/intel/iwlwifi/mvm/mld-mac.c   |   2 +-
+ .../net/wireless/intel/iwlwifi/pcie/ctxt-info.c    |  11 +-
+ drivers/ptp/ptp_clock.c                            |   3 +-
+ drivers/ptp/ptp_private.h                          |  22 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250620
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=6e5ab6fee68df8c40b338baeae6e269fa25a7e25

### Commit Message
```
[PATCH] Add linux-next specific files for 20250618

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  404 ++++
 Next/Trees        |  406 ++++
 Next/merge.log    | 5729 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 6540 insertions(+)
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
+origin		52da431bf03b5506203bca27fe14a97895c80faf
+fixes		b3c623b9a94f7f798715c87e7a75ceeecf15292f
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	dd2d6b7f6f519d078a866a36a625b0297d81c5bc
+fscrypt-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+fsverity-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+btrfs-fixes	336f36773aec57d6bb6e33e46f6121bca13d33a0
+vfs-fixes	12f147ddd6de7382dad54812e65f3f08d05809fc
+erofs-fixes	a2f118a18ce8299e6dbc1459d7d630676d31da68
+nfsd-fixes	3f55e4725b3bdfe1a05ba2794c8921067234f09d
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	f10bfc2f9f02239678dd2fa99c6ec72fd511c844
+fscrypt		f15a26b2ffbc9890e450a2112d24cb9890e10536
+btrfs		e281e86fc99fe987ab797dd40830cf3ec1685e70
+ceph		b828b4bf29d10a3e505a76a39c4daea969e19dc9
+cifs		1303dcffb81ddc06c56b60d5d355f5109b22237d
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6f8b4788266c7df3b7cfc6c665f663b4c3d09aad
+erofs		b4a29efc51461edf1a02e9da656d4480cabd24b0
+exfat		46a557694b464881b3c2c4a0ba389a6436419a37
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		a099b09a3342a0b28ea330e405501b5b4d0424b4
+ext4		7acd1b315cdcc03b11a3aa1f9c9c85d99ddb4f0e
+f2fs		19272b37aa4f83ca52bdf9c16d5d81bdd1354494
+fsverity	b59e04b8a1a0d76adb8335f8b46f049fd9af17c2
+fuse		dabb90391028799fb524680feb4eb96eb904ca6f
+gfs2		fe4281644c62ce9385d3b9165e27d6c86ae0a845
+jfs		5dff41a86377563f7a2b968aae00d25b4ceb37c9
+ksmbd		4ea0bb8aaedfad8e695429cda6bd1c8b0dad0844
+nfs		e04c78d86a9699d136910cfc0bdcf01087e3267e
+nfs-anna	f95925cc1ba990488b77f71eedccbe7b156ae22b
+nfsd		45afe5b47dacbba26ddf7d21807e403ed32d0564
+ntfs3		7fe02e107612b8322c4f30c3024b4e09e545e71f
+orangefs	4dc784e92d4fcf22ae785ee5a7918458f11b06c0
+overlayfs	6f9ccdad0feaef58b05f07e0fc9d31004147177c
+ubifs		2b6d96503255a3ed676cd70f8368870c6d6a25c6
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		db44d088a5ab030b741a3adf2e7b181a8a6dcfbe
+zonefs		6982100bb8297c46122cac4f684dcf44cb7d0d8c
+vfs-brauner	60663782d7bc5f90d1a0bc3c98810b04e4da0692
+vfs		a509e7cf622bc7ce3f45b1c7047fc2a5e9bea869
+mm-hotfixes	9207523a6161962c47c407e2484c9ca2bfe00568
+fs-current	2248d7651ddd6871c2a1cb5232ed2e069fe9d723
+kbuild-current	e04c78d86a9699d136910cfc0bdcf01087e3267e
+arc-current	179e949719fe81219a3e23f1e716ac2d02eea845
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
+ext4-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#fixes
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
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/a.hindborg/linux.git#configfs-next
+ecryptfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/tyhicks/ecryptfs.git#next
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
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+fs-current	git	linux-next
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 18 Jun 2025 08:17:40 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 9afe652958c3 Merge tag 'x86_urgent_for_6.16-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/tip/tip
+Merging origin/master (52da431bf03b Merge tag 'libnvdimm-fixes-6.16-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/nvdimm/nvdimm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 9afe652958c3..52da431bf03b
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   1 +
+ .../devicetree/bindings/pmem/pmem-region.txt       |  65 -------------
+ .../devicetree/bindings/pmem/pmem-region.yaml      |  48 +++++++++
+ MAINTAINERS                                        |  74 +++++++-------
+ drivers/platform/x86/amd/hsmp/hsmp.c               |  14 ++-
+ drivers/platform/x86/amd/pmc/pmc-quirks.c          |   9 ++
+ drivers/platform/x86/amd/pmc/pmc.c                 |   2 +
+ drivers/platform/x86/amd/pmf/core.c                |   3 +-
+ drivers/platform/x86/amd/pmf/tee-if.c              | 108 ++++++++-------------
+ drivers/platform/x86/dell/alienware-wmi-wmax.c     |   2 +-
+ drivers/platform/x86/dell/dell_rbu.c               |  10 +-
+ drivers/platform/x86/ideapad-laptop.c              |  19 +++-
+ drivers/platform/x86/intel/pmc/core.h              |   7 ++
+ drivers/platform/x86/intel/pmc/ssram_telemetry.c   |   3 +
+ drivers/platform/x86/intel/tpmi_power_domains.c    |   4 +-
+ .../uncore-frequency/uncore-frequency-common.c     |   2 +-
+ .../intel/uncore-frequency/uncore-frequency-tpmi.c |   9 +-
+ drivers/platform/x86/samsung-galaxybook.c          |   1 +
+ 18 files changed, 186 insertions(+), 195 deletions(-)
+ delete mode 100644 Documentation/devicetree/bindings/pmem/pmem-region.txt
+ create mode 100644 Documentation/devicetree/bindings/pmem/pmem-region.yaml
+Merging fixes/fixes (b3c623b9a94f Merge tag 'thermal-6.15-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (4bbf9020becb Linux 6.13-rc4)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (dd2d6b7f6f51 fs: drop assert in file_seek_cur_needs_f_lock)
+$ git merge -m Merge branch 'vfs.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Already up to date.
+Merging fscrypt-current/for-current (0af2f6be1b42 Linux 6.15-rc1)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (0af2f6be1b42 Linux 6.15-rc1)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
+Already up to date.
+Merging btrfs-fixes/next-fixes (336f36773aec Merge branch 'misc-6.16' into next-fixes)
+$ git merge -m Merge branch 'next-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git btrfs-fixes/next-fixes
+Merge made by the 'ort' strategy.
+Merging vfs-fixes/fixes (12f147ddd6de do_change_type(): refuse to operate on unmounted/not ours mounts)
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250618
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=3b61a3f08949297815b2c77ae2696f54cd339419

### Commit Message
```
[PATCH] mm/filemap: allow arch to request folio size for exec memory

Change the readahead config so that if it is being requested for an
executable mapping, do a synchronous read into a set of folios with an
arch-specified order and in a naturally aligned manner.  We no longer
center the read on the faulting page but simply align it down to the
previous natural boundary.  Additionally, we don't bother with an
asynchronous part.

On arm64 if memory is physically contiguous and naturally aligned to the
"contpte" size, we can use contpte mappings, which improves utilization of
the TLB.  When paired with the "multi-size THP" feature, this works well
to reduce dTLB pressure.  However iTLB pressure is still high due to
executable mappings having a low likelihood of being in the required folio
size and mapping alignment, even when the filesystem supports readahead
into large folios (e.g.  XFS).

The reason for the low likelihood is that the current readahead algorithm
starts with an order-0 folio and increases the folio order by 2 every time
the readahead mark is hit.  But most executable memory tends to be
accessed randomly and so the readahead mark is rarely hit and most
executable folios remain order-0.

So let's special-case the read(ahead) logic for executable mappings.  The
trade-off is performance improvement (due to more efficient storage of the
translations in iTLB) vs potential for making reclaim more difficult (due
to the folios being larger so if a part of the folio is hot the whole
thing is considered hot).  But executable memory is a small portion of the
overall system memory so I doubt this will even register from a reclaim
perspective.

I've chosen 64K folio size for arm64 which benefits both the 4K and 16K
base page size configs.  Crucially the same amount of data is still read
(usually 128K) so I'm not expecting any read amplification issues.  I
don't anticipate any write amplification because text is always RO.

Note that the text region of an ELF file 
```

### File: `arch/arm64/include/asm/pgtable.h`

**Changed lines:**
```diff
+/*
+ * Request exec memory is read into pagecache in at least 64K folios. This size
+ * can be contpte-mapped when 4K base pages are in use (16 pages into 1 iTLB
+ * entry), and HPA can coalesce it (4 pages into 1 TLB entry) when 16K base
+ * pages are in use.
+ */
+#define exec_folio_order() ilog2(SZ_64K >> PAGE_SHIFT)
+
```

### File: `include/linux/pgtable.h`

**Changed lines:**
```diff
+#ifndef exec_folio_order
+/*
+ * Returns preferred minimum folio order for executable file-backed memory. Must
+ * be in range [0, PMD_ORDER). Default to order-0.
+ */
+static inline unsigned int exec_folio_order(void)
+{
+	return 0;
+}
+#endif
+
```

### File: `mm/filemap.c`

**Changed lines:**
```diff
-	/* If we don't want any read-ahead, don't bother */
-	if (vm_flags & VM_RAND_READ)
+	/*
+	 * If we don't want any read-ahead, don't bother. VM_EXEC case below is
+	 * already intended for random access.
+	 */
+	if ((vm_flags & (VM_RAND_READ | VM_EXEC)) == VM_RAND_READ)
-	/*
-	 * mmap read-around
-	 */
-	ra->start = max_t(long, 0, vmf->pgoff - ra->ra_pages / 2);
-	ra->size = ra->ra_pages;
-	ra->async_size = ra->ra_pages / 4;
-	ra->order = 0;
+	if (vm_flags & VM_EXEC) {
+		/*
+		 * Allow arch to request a preferred minimum folio order for
+		 * executable memory. This can often be beneficial to
+		 * performance if (e.g.) arm64 can contpte-map the folio.
+		 * Executable memory rarely benefits from readahead, due to its
+		 * random access nature, so set async_size to 0.
+		 *
+		 * Limit to the boundaries of the VMA to avoid reading in any
+		 * pad that might exist between sections, which would be a waste
+		 * of memory.
+		 */
+		struct vm_area_struct *vma = vmf->vma;
+		unsigned long start = vma->vm_pgoff;
+		unsigned long end = start + ((vma->vm_end - vma->vm_start) >> PAGE_SHIFT);
+		unsigned long ra_end;
+
+		ra->order = exec_folio_order();
+		ra->start = round_down(vmf->pgoff, 1UL << ra->order);
+		ra->start = max(ra->start, start);
+		ra_end = round_up(ra->start + ra->ra_pages, 1UL << ra->order);
+		ra_end = min(ra_end, end);
+		ra->size = ra_end - ra->start;
+		ra->async_size = 0;
+	} else {
+		/*
+		 * mmap read-around
+		 */
+		ra->start = max_t(long, 0, vmf->pgoff - ra->ra_pages / 2);
+		ra->size = ra->ra_pages;
+		ra->async_size = ra->ra_pages / 4;
+		ra->order = 0;
+	}
```
