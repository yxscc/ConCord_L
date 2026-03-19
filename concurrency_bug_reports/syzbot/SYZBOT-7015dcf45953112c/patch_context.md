# Patch Context: SYZBOT-7015dcf45953112c

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=853d1f41ba73e78d22e7075d9a95670aab187eba

### Commit Message
```
[PATCH] Add linux-next specific files for 20250123

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   394 ++
 Next/Trees        |   396 ++
 Next/merge.log    | 12066 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12857 insertions(+)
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
+origin		7004a2e46d1693848370809aa3d9c340a209edbb
+fixes		fac04efc5c793dccbd07e2d59af9f90b7fc0dca4
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	1623bc27a85a93e82194c8d077eccc464efa67db
+fscrypt-current	8e929cb546ee42c9a61d24fae60605e9e3192354
+fsverity-current	8e929cb546ee42c9a61d24fae60605e9e3192354
+btrfs-fixes	d141653e23bccfaeeb91c6a32cbcf25fa2b06d19
+vfs-fixes	60a6002432448bb3f291d80768ae98d62efc9c77
+erofs-fixes	6422cde1b0d5a31b206b263417c1c2b3c80fe82c
+nfsd-fixes	7917f01a286ce01e9c085e24468421f596ee1a0c
+v9fs-fixes	ffd294d346d185b70e28b1a28abe367bbfe53c04
+overlayfs-fixes	228a1157fb9fec47eb135b51c0202b574e079ebf
+bcachefs	e130b1de4b855ac218585fcd4410953bdc26263f
+fscrypt		8e929cb546ee42c9a61d24fae60605e9e3192354
+afs		3c9ca856fd121f4a7dbe7f8e83e236c2a74a7032
+btrfs		dff28a5fdd05542c2abbd33a3dd27d4c2d4a8c5e
+ceph		3b7d93db450e9d8ead80d75e2a303248f1528c35
+cifs		2948f0d4db40d839db2c1d141121c2e4e12a6faa
+configfs	84147f4e84c4f4822006161c5ad43612ac906407
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6784ed98fde5b7538fff6b329b686b119ca23d8b
+erofs		6e2c2342e2b608264cf763a27410295b05995191
+exfat		d86099d63786386edf8f9826a1e76d7e0ed21831
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		94dfee45999cf05bddd5747dad2f028414dbc05d
+ext4		4bbf9020becbfd8fc2c3da790855b7042fad455b
+f2fs		edf3c0860060f8171d60dc5a6c28cb6702559f32
+fsverity	8e929cb546ee42c9a61d24fae60605e9e3192354
+fuse		a5ca7ba2e604b5d4eb54e1e2746851fdd5d9e98f
+gfs2		1851bccf608a28ac5ec9410764dda9a46828213b
+jfs		a174706ba4dad895c40b1d2277bade16dfacdcd9
+ksmbd		aab98e2dbd648510f8f51b83fbf4721206ccae45
+nfs		4bbf9020becbfd8fc2c3da790855b7042fad455b
+nfs-anna	79a70e9fdb19993155d912b0ea81446495d578f7
+nfsd		c92066e78600b058638785288274a1f1426fe268
+ntfs3		55ad333de0f80bc0caee10c6c27196cdcf8891bb
+orangefs	96319dacaf15f666bcba7275953d780e23fe9e75
+overlayfs	c8b359dddb418c60df1a69beea01d1b3322bfe83
+ubifs		69146a8c893f734cefaac0af6f917f894f29077e
+v9fs		a22a29655c42d0263a7a84d5d808bfd55f20c53a
+v9fs-ericvh	ffd294d346d185b70e28b1a28abe367bbfe53c04
+xfs		ee10f6fcdb961e810d7b16be1285319c15c78ef6
+zonefs		c4b3c1332f55c48785e6661cebeb7269a92a45fd
+file-locks	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+iversion	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+vfs-brauner	6554b3d213099e77c5539db9ecd14e662c6cc06a
+vfs		565801ddb68b6ef35ea3b9a93a4ddc8aed068413
+mm-hotfixes	3e3a1921bc37cd115aba507dbdb9a98c55cc6191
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
+afs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dhowells/linux-fs.git#afs-next
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.infradead.org/users/hch/configfs.git#for-next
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
+file-locks	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#locks-next
+iversion	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#iversion-next
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 23 Jan 2025 09:06:42 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  60% (5179/8503)
+HEAD is now at 62de6e168526 Merge tag 'sched-core-2025-01-21' of git://git.kernel.org/pub/scm/linux/kernel/git/tip/tip
+Merging origin/master (7004a2e46d16 Merge tag 'linux_kselftest-nolibc-6.14-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 62de6e168526..7004a2e46d16
+Fast-forward (no commit created; -m option ignored)
+ .clippy.toml                                       |    2 +
+ .gitignore                                         |    1 +
+ .mailmap                                           |   21 +
+ Documentation/ABI/testing/sysfs-kernel-livepatch   |    9 +
+ Documentation/Makefile                             |    2 +-
+ Documentation/accel/amdxdna/amdnpu.rst             |  281 ++
+ Documentation/accel/amdxdna/index.rst              |   11 +
+ Documentation/accel/index.rst                      |    1 +
+ Documentation/accounting/taskstats-struct.rst      |    2 +-
+ Documentation/admin-guide/README.rst               |    4 +-
+ Documentation/admin-guide/blockdev/zram.rst        |    6 +-
+ Documentation/admin-guide/braille-console.rst      |    4 +-
+ Documentation/admin-guide/bug-hunting.rst          |    9 -
+ Documentation/admin-guide/cgroup-v2.rst            |   58 +-
+ Documentation/admin-guide/index.rst                |  190 +-
+ Documentation/admin-guide/kernel-parameters.txt    |   92 +-
+ Documentation/admin-guide/nvme-multipath.rst       |   72 +
+ .../admin-guide/quickly-build-trimmed-linux.rst    |    2 +-
+ Documentation/admin-guide/sysctl/fs.rst            |    2 +-
+ Documentation/admin-guide/sysctl/kernel.rst        |    7 +
+ Documentation/admin-guide/sysrq.rst                |   20 +-
+ .../verify-bugs-and-bisect-regressions.rst         |    2 +-
+ Documentation/arch/arm64/asymmetric-32bit.rst      |    8 +
+ Documentation/arch/x86/boot.rst                    |  369 ++-
+ Documentation/arch/x86/x86_64/uefi.rst             |   37 +-
+ Documentation/core-api/cgroup.rst                  |    9 +
+ Documentation/core-api/index.rst                   |    2 +
+ Documentation/core-api/kref.rst                    |    7 +-
+ Documentation/core-api/packing.rst                 |  118 +-
+ Documentation/core-api/parser.rst                  |   17 +
+ Documentation/core-api/symbol-namespaces.rst       |   11 +-
+ Documentation/dev-tools/index.rst                  |    5 +-
+ .../chrome/google,cros-kbd-led-backlight.yaml      |   36 -
+ .../bindings/clock/atmel,at91rm9200-pmc.yaml       |    2 +
+ .../bindings/clock/atmel,at91sam9x5-sckc.yaml      |    1 +
+ .../bindings/clock/qcom,ipq9574-cmn-pll.yaml       |   77 +
+ .../devicetree/bindings/clock/qcom,mmcc.yaml       |    4 +
+ .../devicetree/bindings/clock/qcom,qcs615-gcc.yaml |   59 +
+ .../devicetree/bindings/clock/qcom,rpmcc.yaml      |    4 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250123
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git/commit/?id=970b9757cb44c315b5c3da6b1b35a1ffb07cca5a

### Commit Message
```
[PATCH] ntsync: Fix reference leaks in the remaining create ioctls.

When ntsync_obj_get_fd() fails, we free the ntsync object but forget to drop the
"file" member.

This was fixed for semaphores in 0e7d523b5f7a23b1dc6ceceb04e31a60e9e3321d, but
that commit did not fix the similar leak for events and mutexes, since they were
part of patches not yet in the mainline kernel. Fix those cases.

Fixes: 5bc2479a3585b "ntsync: Introduce NTSYNC_IOC_CREATE_MUTEX."
Fixes: 4c7404b9c2b57 "ntsync: Introduce NTSYNC_IOC_CREATE_EVENT."
Signed-off-by: Elizabeth Figura <zfigura@codeweavers.com>
Link: https://lore.kernel.org/r/20250116190717.8923-1-zfigura@codeweavers.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/misc/ntsync.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `drivers/misc/ntsync.c`

**Changed lines:**
```diff
-		kfree(mutex);
+		ntsync_free_obj(mutex);
-		kfree(event);
+		ntsync_free_obj(event);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e77aff5528a183462714f750e45add6cc71e276a

### Commit Message
```
[PATCH] binderfs: fix use-after-free in binder_devices

Devices created through binderfs are added to the global binder_devices
list but are not removed before being destroyed. This leads to dangling
pointers in the list and subsequent use-after-free errors:

  ==================================================================
  BUG: KASAN: slab-use-after-free in binder_add_device+0x5c/0x9c
  Write of size 8 at addr ffff0000c258d708 by task mount/653

  CPU: 7 UID: 0 PID: 653 Comm: mount Not tainted 6.13.0-09030-g6d61a53dd6f5 #1
  Hardware name: linux,dummy-virt (DT)
  Call trace:
   binder_add_device+0x5c/0x9c
   binderfs_binder_device_create+0x690/0x84c
   [...]
   __arm64_sys_mount+0x324/0x3bc

  Allocated by task 632:
   binderfs_binder_device_create+0x168/0x84c
   binder_ctl_ioctl+0xfc/0x184
   [...]
   __arm64_sys_ioctl+0x110/0x150

  Freed by task 649:
   kfree+0xe0/0x338
   binderfs_evict_inode+0x138/0x1dc
   [...]
  ==================================================================

Remove devices from binder_devices before destroying them.

Cc: Li Li <dualli@google.com>
Reported-by: syzbot+7015dcf45953112c8b45@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=7015dcf45953112c8b45
Fixes: 12d909cac1e1 ("binderfs: add new binder devices to binder_devices")
Signed-off-by: Carlos Llamas <cmllamas@google.com>
Tested-by: syzbot+7015dcf45953112c8b45@syzkaller.appspotmail.com
Link: https://lore.kernel.org/r/20250130215823.1518990-1-cmllamas@google.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/android/binderfs.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `drivers/android/binderfs.c`

**Changed lines:**
```diff
+		hlist_del_init(&device->hlist);
```
