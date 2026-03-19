# Patch Context: SYZBOT-169de184e9defe7f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2a8061ee5e41034eb14170ec4517b5583dbeff9f

### Commit Message
```
[PATCH] better lockdep annotations for simple_recursive_removal()

We want a class that nests outside of I_MUTEX_NORMAL (for the sake of
callbacks that might want to lock the victim) and inside I_MUTEX_PARENT
(so that a variant of that could be used with parent of the victim
held locked by the caller).

In reality, simple_recursive_removal()
	* never holds two locks at once
	* holds the lock on parent of dentry passed to callback
	* is used only on the trees with fixed topology, so the depths
are not changing.

So the locking order is actually fine.

AFAICS, the best solution is to assign I_MUTEX_CHILD to the locks
grabbed by that thing.

Reported-by: syzbot+169de184e9defe7fe709@syzkaller.appspotmail.com
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 fs/libfs.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `fs/libfs.c`

**Changed lines:**
```diff
-		inode_lock(inode);
+		inode_lock_nested(inode, I_MUTEX_CHILD);
-			inode_lock(inode);
+			inode_lock_nested(inode, I_MUTEX_CHILD);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=8d6c58332c7a8ba025fcfa76888b6c37dbce9633

### Commit Message
```
[PATCH] Add linux-next specific files for 20250703

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   406 ++
 Next/Trees        |   408 ++
 Next/merge.log    | 10951 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11766 insertions(+)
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
+origin		b4911fb0b060899e4eebca0151eb56deb86921ec
+fixes		b3c623b9a94f7f798715c87e7a75ceeecf15292f
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	df43ee1b368c791b7042504d2aa90893569b9034
+fscrypt-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+fsverity-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+btrfs-fixes	43277b6e516f5661497ae49240fed55b70514091
+vfs-fixes	18e7dfc5e0f135c68986a23f593868900518261a
+erofs-fixes	86731a2a651e58953fc949573895f2fa6d456841
+nfsd-fixes	94d10a4dba0bc482f2b01e39f06d5513d0f75742
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	9e843e738da93a70223bad74c0d71ee863c18427
+fscrypt		01a0817f9ad958d346fbec73c186bd2e10966959
+btrfs		dcd5cdf8fa280aac8ccaf2375d7f6b5513c4ee1d
+ceph		b828b4bf29d10a3e505a76a39c4daea969e19dc9
+cifs		89fa862ca44a88bf70a03f82647f6ed1e09bd7ac
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6f8b4788266c7df3b7cfc6c665f663b4c3d09aad
+erofs		634351c1a39b791d70b4ec31b78bb5c81547692e
+exfat		309914e6602c9e17ff84b20db8c4f1da0d6a2a36
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		9acb79ac61d9f00014dfe366990af5b765bd8ef0
+ext4		7acd1b315cdcc03b11a3aa1f9c9c85d99ddb4f0e
+f2fs		39868685c2a94a70762bc6d77dc81d781d05bff5
+fsverity	9f92eeef95f5ec513703cc63779d988fca8aca79
+fuse		f0e84022479b4700609e874cf220b5d7d0363403
+gfs2		fe4281644c62ce9385d3b9165e27d6c86ae0a845
+jfs		5dff41a86377563f7a2b968aae00d25b4ceb37c9
+ksmbd		86731a2a651e58953fc949573895f2fa6d456841
+nfs		d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+nfs-anna	38074de35b015df5623f524d6f2b49a0cd395c40
+nfsd		84a25d9ff40d90750a461cbbe853676642aca674
+ntfs3		d99208b91933fd2a58ed9ed321af07dacd06ddc3
+orangefs	4dc784e92d4fcf22ae785ee5a7918458f11b06c0
+overlayfs	6f9ccdad0feaef58b05f07e0fc9d31004147177c
+ubifs		2b6d96503255a3ed676cd70f8368870c6d6a25c6
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		481e99aa72215d60b02ff575989df6c2b1e438db
+zonefs		6982100bb8297c46122cac4f684dcf44cb7d0d8c
+vfs-brauner	3551c4d5976cfa1f2e554f09a8265a6563aeba84
+vfs		0953a4f32a9417d8b0e6db18126cf42c8545082c
+mm-hotfixes	379609d17f3e812697dfe213f59faf32e80a2fd2
+fs-current	e264c4dae812f0bf78b1207d80c3201c53ba73e1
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
+Thu, 03 Jul 2025 09:06:14 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 66701750d556 Merge tag 'io_uring-6.16-20250630' of git://git.kernel.dk/linux
+Merging origin/master (b4911fb0b060 Merge tag 'mmc-v6.16-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/ulfh/mmc)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 66701750d556..b4911fb0b060
+Fast-forward (no commit created; -m option ignored)
+ arch/s390/pci/pci_event.c                     |  59 +++++++++----
+ drivers/infiniband/core/cache.c               |   4 +-
+ drivers/infiniband/core/umem_odp.c            |  11 +++
+ drivers/infiniband/hw/mlx5/counters.c         |   4 +-
+ drivers/infiniband/hw/mlx5/devx.c             |  10 ++-
+ drivers/infiniband/hw/mlx5/main.c             |  33 +++++++
+ drivers/infiniband/hw/mlx5/mr.c               |  61 ++++++++++---
+ drivers/infiniband/hw/mlx5/odp.c              |   8 +-
+ drivers/mfd/88pm860x-core.c                   |   3 +-
+ drivers/mfd/max8925-core.c                    |   6 +-
+ drivers/mfd/twl4030-irq.c                     |   3 +-
+ drivers/mmc/core/quirks.h                     |  12 +--
+ drivers/mmc/core/sd_uhs2.c                    |   4 +-
+ drivers/mmc/host/mtk-sd.c                     |  21 ++++-
+ drivers/mmc/host/sdhci-of-k1.c                |   3 +-
+ drivers/mmc/host/sdhci-uhs2.c                 |  20 ++---
+ drivers/mmc/host/sdhci.c                      |   9 +-
+ drivers/mmc/host/sdhci.h                      |  16 ++++
+ fs/nfs/flexfilelayout/flexfilelayout.c        | 118 ++++++++++++++++++--------
+ fs/nfs/inode.c                                |  17 +++-
+ fs/nfs/pnfs.c                                 |   4 +-
+ net/sunrpc/auth_gss/auth_gss.c                |   2 +-
+ tools/testing/selftests/iommu/iommufd.c       |  40 ++++++---
+ tools/testing/selftests/iommu/iommufd_utils.h |   9 +-
+ 24 files changed, 351 insertions(+), 126 deletions(-)
+Merging fixes/fixes (b3c623b9a94f Merge tag 'thermal-6.15-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (4bbf9020becb Linux 6.13-rc4)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (df43ee1b368c anon_inode: rework assertions)
+$ git merge -m Merge branch 'vfs.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Auto-merging fs/namei.c
+Auto-merging include/linux/fs.h
+Merge made by the 'ort' strategy.
+ fs/anon_inodes.c                                  |  23 +-
+ fs/eventpoll.c                                    | 458 +++++++---------------
+ fs/exec.c                                         |   9 +-
+ fs/fuse/file.c                                    |   5 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250703
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git/commit/?id=350db61fbeb940502a16e74153ee5954d03622e9

### Commit Message
```
[PATCH] rpc_create_client_dir(): return 0 or -E...

Callers couldn't care less which dentry did we get - anything
valid is treated as success.

Reviewed-by: Jeff Layton <jlayton@kernel.org>
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 include/linux/sunrpc/rpc_pipe_fs.h |  2 +-
 net/sunrpc/clnt.c                  | 36 ++++++++++++------------------
 net/sunrpc/rpc_pipe.c              | 12 +++++-----
 3 files changed, 21 insertions(+), 29 deletions(-)
```

### File: `include/linux/sunrpc/rpc_pipe_fs.h`

**Changed lines:**
```diff
-extern struct dentry *rpc_create_client_dir(struct dentry *, const char *, struct rpc_clnt *);
+extern int rpc_create_client_dir(struct dentry *, const char *, struct rpc_clnt *);
```

### File: `net/sunrpc/clnt.c`

**Changed lines:**
```diff
-static struct dentry *rpc_setup_pipedir_sb(struct super_block *sb,
+static int rpc_setup_pipedir_sb(struct super_block *sb,
-	struct dentry *dir, *dentry;
+	struct dentry *dir;
+	int err;
-		return dir;
+		return -ENOENT;
-		dentry = rpc_create_client_dir(dir, name, clnt);
-		if (!IS_ERR(dentry))
+		err = rpc_create_client_dir(dir, name, clnt);
+		if (!err)
-		if (dentry == ERR_PTR(-EEXIST))
+		if (err == -EEXIST)
-				" %s/%s, error %ld\n",
-				dir_name, name, PTR_ERR(dentry));
+				" %s/%s, error %d\n",
+				dir_name, name, err);
-	return dentry;
+	return err;
-	struct dentry *dentry;
-
-		dentry = rpc_setup_pipedir_sb(pipefs_sb, clnt);
-		if (IS_ERR(dentry))
-			return PTR_ERR(dentry);
+		int err = rpc_setup_pipedir_sb(pipefs_sb, clnt);
+		if (err && err != -ENOENT)
+			return err;
-	struct dentry *dentry;
-
-		dentry = rpc_setup_pipedir_sb(sb, clnt);
-		if (!dentry)
-			return -ENOENT;
-		if (IS_ERR(dentry))
-			return PTR_ERR(dentry);
-		break;
+		return rpc_setup_pipedir_sb(sb, clnt);
```

### File: `net/sunrpc/rpc_pipe.c`

**Changed lines:**
```diff
-struct dentry *rpc_create_client_dir(struct dentry *dentry,
-				   const char *name,
-				   struct rpc_clnt *rpc_client)
+int rpc_create_client_dir(struct dentry *dentry,
+			   const char *name,
+			   struct rpc_clnt *rpc_client)
-		return ret;
+		return PTR_ERR(ret);
-		return ERR_PTR(err);
+		return err;
-	return ret;
+	return 0;
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=50c8770a42faf8b1c7abe93e7c114337f580a97d

### Commit Message
```
[PATCH] Add linux-next specific files for 20250702

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   406 ++
 Next/Trees        |   408 ++
 Next/merge.log    | 10374 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11189 insertions(+)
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
+origin		66701750d5565c574af42bef0b789ce0203e3071
+fixes		b3c623b9a94f7f798715c87e7a75ceeecf15292f
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	d5cb81ba929c1b0d02dadd4be27fc1440dd2e014
+fscrypt-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+fsverity-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+btrfs-fixes	43277b6e516f5661497ae49240fed55b70514091
+vfs-fixes	18e7dfc5e0f135c68986a23f593868900518261a
+erofs-fixes	86731a2a651e58953fc949573895f2fa6d456841
+nfsd-fixes	94d10a4dba0bc482f2b01e39f06d5513d0f75742
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	c28c726036aa6001b3d466efe8f1e72fcbc0eb6f
+fscrypt		01a0817f9ad958d346fbec73c186bd2e10966959
+btrfs		dcd5cdf8fa280aac8ccaf2375d7f6b5513c4ee1d
+ceph		b828b4bf29d10a3e505a76a39c4daea969e19dc9
+cifs		89fa862ca44a88bf70a03f82647f6ed1e09bd7ac
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6f8b4788266c7df3b7cfc6c665f663b4c3d09aad
+erofs		634351c1a39b791d70b4ec31b78bb5c81547692e
+exfat		309914e6602c9e17ff84b20db8c4f1da0d6a2a36
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		9acb79ac61d9f00014dfe366990af5b765bd8ef0
+ext4		7acd1b315cdcc03b11a3aa1f9c9c85d99ddb4f0e
+f2fs		39868685c2a94a70762bc6d77dc81d781d05bff5
+fsverity	9f92eeef95f5ec513703cc63779d988fca8aca79
+fuse		dabb90391028799fb524680feb4eb96eb904ca6f
+gfs2		fe4281644c62ce9385d3b9165e27d6c86ae0a845
+jfs		5dff41a86377563f7a2b968aae00d25b4ceb37c9
+ksmbd		86731a2a651e58953fc949573895f2fa6d456841
+nfs		d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+nfs-anna	38074de35b015df5623f524d6f2b49a0cd395c40
+nfsd		84a25d9ff40d90750a461cbbe853676642aca674
+ntfs3		d99208b91933fd2a58ed9ed321af07dacd06ddc3
+orangefs	4dc784e92d4fcf22ae785ee5a7918458f11b06c0
+overlayfs	6f9ccdad0feaef58b05f07e0fc9d31004147177c
+ubifs		2b6d96503255a3ed676cd70f8368870c6d6a25c6
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		481e99aa72215d60b02ff575989df6c2b1e438db
+zonefs		6982100bb8297c46122cac4f684dcf44cb7d0d8c
+vfs-brauner	8ea6ae23a1ada39297719773c4afaafcb0ad4d2f
+vfs		7bddf0b4a9daa9cb9bdfa1ef0f895393fbdd730c
+mm-hotfixes	69d113c68c281d16221bbe9b0beed95031babb6d
+fs-current	874a1e3cdd5e1a23063ae5c6fc96e4517c654b12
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
+Wed, 02 Jul 2025 08:36:13 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  77% (5124/6634)
+HEAD is now at d0b3b7b22dfa Linux 6.16-rc4
+Merging origin/master (66701750d556 Merge tag 'io_uring-6.16-20250630' of git://git.kernel.dk/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating d0b3b7b22dfa..66701750d556
+Fast-forward (no commit created; -m option ignored)
+ drivers/rtc/rtc-cmos.c    |  10 ++-
+ drivers/rtc/rtc-pcf2127.c |   7 +-
+ drivers/rtc/rtc-s5m.c     | 197 ++++++++++++++++++++++++++++++----------------
+ io_uring/io_uring.c       |   3 +-
+ 4 files changed, 142 insertions(+), 75 deletions(-)
+Merging fixes/fixes (b3c623b9a94f Merge tag 'thermal-6.15-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (4bbf9020becb Linux 6.13-rc4)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Already up to date.
+Merging vfs-brauner-fixes/vfs.fixes (d5cb81ba929c Merge patch series "netfs, cifs: Fixes to retry-related code")
+$ git merge -m Merge branch 'vfs.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Auto-merging include/linux/fs.h
+Merge made by the 'ort' strategy.
+ fs/anon_inodes.c                                  |  23 +-
+ fs/eventpoll.c                                    | 458 +++++++---------------
+ fs/fuse/file.c                                    |   5 +-
+ fs/netfs/buffered_write.c                         |  38 +-
+ fs/netfs/direct_write.c                           |  16 -
+ fs/netfs/internal.h                               |  26 +-
+ fs/netfs/main.c                                   |   6 +-
+ fs/netfs/misc.c                                   |  50 ++-
+ fs/netfs/read_collect.c                           |  16 +-
+ fs/netfs/write_collect.c                          |  14 +-
+ fs/netfs/write_retry.c                            |   3 +-
+ fs/smb/client/cifssmb.c                           |  26 +-
+ fs/smb/client/smb2pdu.c                           |  29 +-
+ include/linux/fs.h                                |   2 +
+ include/linux/netfs.h                             |  21 +-
+ include/trace/events/netfs.h                      |  29 +-
+ mm/secretmem.c                                    |   9 +-
+ tools/testing/selftests/coredump/stackdump_test.c |   5 +
+ 18 files changed, 343 insertions(+), 433 deletions(-)
+Merging fscrypt-current/for-current (0af2f6be1b42 Linux 6.15-rc1)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fscrypt/linux.git fscrypt-current/for-current
+Already up to date.
+Merging fsverity-current/for-current (0af2f6be1b42 Linux 6.15-rc1)
+$ git merge -m Merge branch 'for-current' of git://git.kernel.org/pub/scm/fs/fsverity/linux.git fsverity-current/for-current
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250702
```
