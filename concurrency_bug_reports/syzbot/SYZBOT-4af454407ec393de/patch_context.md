# Patch Context: SYZBOT-4af454407ec393de

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=12d909cac1e1c4147cc3417fee804ee12fc6b984

### Commit Message
```
[PATCH] binderfs: add new binder devices to binder_devices

When binderfs is not enabled, the binder driver parses the kernel
config to create all binder devices. All of the new binder devices
are stored in the list binder_devices.

When binderfs is enabled, the binder driver creates new binder devices
dynamically when userspace applications call BINDER_CTL_ADD ioctl. But
the devices created in this way are not stored in the same list.

This patch fixes that.

Signed-off-by: Li Li <dualli@google.com>
Acked-by: Carlos Llamas <cmllamas@google.com>
Link: https://lore.kernel.org/r/20241218212935.4162907-2-dualli@chromium.org
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/android/binder.c          |  5 +++++
 drivers/android/binder_internal.h | 11 +++++++++--
 drivers/android/binderfs.c        |  2 ++
 3 files changed, 16 insertions(+), 2 deletions(-)
```

### File: `drivers/android/binder.c`

**Changed lines:**
```diff
+void binder_add_device(struct binder_device *device)
+{
+	hlist_add_head(&device->hlist, &binder_devices);
+}
+
```

### File: `drivers/android/binder_internal.h`

**Changed lines:**
```diff
- * @hlist:          list of binder devices (only used for devices requested via
- *                  CONFIG_ANDROID_BINDER_DEVICES)
+ * @hlist:          list of binder devices
+/**
+ * Add a binder device to binder_devices
+ * @device: the new binder device to add to the global list
+ *
+ * Not reentrant as the list is not protected by any locks
+ */
+void binder_add_device(struct binder_device *device);
+
```

### File: `drivers/android/binderfs.c`

**Changed lines:**
```diff
+	binder_add_device(device);
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=176e917e010cb7dcc605f11d2bc33f304292482b

### Commit Message
```
[PATCH] Add linux-next specific files for 20250523

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   402 +
 Next/Trees        |   404 ++
 Next/merge.log    | 17326 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 18133 insertions(+)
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
+origin		a11a72229881d8ac1d52ea727101bc9c744189c1
+fixes		b3c623b9a94f7f798715c87e7a75ceeecf15292f
+ext4-fixes	4bbf9020becbfd8fc2c3da790855b7042fad455b
+vfs-brauner-fixes	7e69dd62bcda256709895e82e1bb77511e2f844b
+fscrypt-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+fsverity-current	0af2f6be1b4281385b618cb86ad946eded089ac8
+btrfs-fixes	fc4ed91fb0ec7e3f4c567af2eecf3bd3111826eb
+vfs-fixes	cfaefc95bfa7eb92dd837ea9fb38bc84e62d79b5
+erofs-fixes	35076d2223c731f7be75af61e67f90807384d030
+nfsd-fixes	831e3f545b0771f91fa94cdb8aa569a73b9ec580
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	2a6c0136ae9ac44f2b097e469d4cee95cd11e4f8
+fscrypt		c07d3aede2b26830ee63f64d8326f6a87dee3a6d
+btrfs		18e274f43253f71232cfcc7cd45b82c6058d4a4c
+ceph		f452a2204614fc10e2c3b85904c4bd300c2789dc
+cifs		e85dea591fbf900330c796579314bfb7cc399d31
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		6f8b4788266c7df3b7cfc6c665f663b4c3d09aad
+erofs		a1d9137e82cdec4c5c3d653bf6d29f7ed76de465
+exfat		602ac09f66e8742ad6f351c46602cbc13b7d3421
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		e56f3c6159f2be559defb8a28a224ebb5558ed0e
+ext4		7acd1b315cdcc03b11a3aa1f9c9c85d99ddb4f0e
+f2fs		2c19d65bab04cc27b6372e720732ed8813b04fac
+fsverity	0af2f6be1b4281385b618cb86ad946eded089ac8
+fuse		65107cbe9585f82a65857c35838905e12cd9f779
+gfs2		e320050eb75e914aa5e12de2a9ab830c9a2ce311
+jfs		5dff41a86377563f7a2b968aae00d25b4ceb37c9
+ksmbd		757bfc27109171440ce8591b8c424635c8e15324
+nfs		dcd21b609d4abc7303f8683bce4f35d78d7d6830
+nfs-anna	9084ed79ddaaaa1ec01cd304af9fb532c26252db
+nfsd		425364dc49f050b6008b43408aa96d42105a9c1d
+ntfs3		eeb0819318cc0c30161821d429ca022dfbedc6ac
+orangefs	4dc784e92d4fcf22ae785ee5a7918458f11b06c0
+overlayfs	b87e2318cdaa14024b62ab428b3471d81eafaf1a
+ubifs		2b6d96503255a3ed676cd70f8368870c6d6a25c6
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		6d444c8db0accf793b716c1305708b6f3c30a92a
+zonefs		c4b3c1332f55c48785e6661cebeb7269a92a45fd
+vfs-brauner	afafac0c3c99daa4c8ac3eba7370f744033425a7
+vfs		1b9892d82b6f31fd15da0e6c6f426cb9bbdc8fd8
+mm-hotfixes	d0618972687cbe16810b1caa65a9e478e470b638
+fs-current	c95df8dfc01f4bac857e29074fafb443d533d701
+kbuild-current	e0cd396d899805d56df91b989f8efad3a36df0da
+arc-current	6ab657d8d2a41ea40152cb7c2f34b6e4fc412ffd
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
+Fri, 23 May 2025 07:58:01 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  53% (6193/11609)
+HEAD is now at 4a95bc121ccd Merge tag 'rproc-v6.15-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/remoteproc/linux
+Merging origin/master (a11a72229881 Merge tag 'block-6.15-20250522' of git://git.kernel.dk/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 4a95bc121ccd..a11a72229881
+Fast-forward (no commit created; -m option ignored)
+ .../bindings/net/can/microchip,mcp2510.yaml        |   2 +-
+ MAINTAINERS                                        |   2 +-
+ drivers/block/loop.c                               |   3 -
+ drivers/bluetooth/btusb.c                          |  98 +++++------
+ drivers/clk/clk-s2mps11.c                          |   3 +-
+ drivers/clk/rockchip/clk-rk3576.c                  |   2 +
+ drivers/clk/sunxi-ng/ccu-sun20i-d1.c               |  42 +++--
+ drivers/clk/sunxi-ng/ccu_mp.h                      |  25 ++-
+ drivers/gpio/gpiolib.c                             |   6 +
+ drivers/net/can/kvaser_pciefd.c                    | 184 ++++++++++++---------
+ drivers/net/can/slcan/slcan-core.c                 |  26 ++-
+ drivers/net/ethernet/airoha/airoha_eth.c           |  22 +--
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ulp.c      |   9 +-
+ drivers/net/ethernet/hisilicon/hibmcge/hbg_err.c   |  16 +-
+ .../net/ethernet/hisilicon/hibmcge/hbg_ethtool.c   |   3 +
+ drivers/net/ethernet/intel/ice/ice_lag.c           |   6 +
+ drivers/net/ethernet/intel/ice/ice_virtchnl.c      |   1 -
+ drivers/net/ethernet/intel/idpf/idpf.h             |   2 +
+ drivers/net/ethernet/intel/idpf/idpf_lib.c         |  10 +-
+ drivers/net/ethernet/intel/idpf/idpf_txrx.c        |  18 +-
+ .../net/ethernet/marvell/octeontx2/af/rvu_cn10k.c  |  24 ++-
+ .../ethernet/marvell/octeontx2/af/rvu_debugfs.c    |  11 +-
+ .../net/ethernet/marvell/octeontx2/nic/otx2_vf.c   |   9 +-
+ drivers/net/ethernet/microchip/lan743x_main.c      |  19 ++-
+ drivers/net/ethernet/stmicro/stmmac/dwmac-sun8i.c  |   2 +-
+ drivers/net/ethernet/ti/am65-cpsw-nuss.c           |   2 +-
+ drivers/net/team/team_core.c                       |   6 +-
+ drivers/net/vmxnet3/vmxnet3_drv.c                  |   5 +-
+ drivers/nvme/host/sysfs.c                          |  28 ++++
+ drivers/pinctrl/qcom/pinctrl-msm.c                 |  23 +--
+ drivers/ptp/ptp_ocp.c                              |  24 ++-
+ fs/smb/client/readdir.c                            |   7 +-
+ include/linux/mroute_base.h                        |   5 +
+ include/net/netdev_lock.h                          |   3 +
+ include/net/xfrm.h                                 |   1 -
+ include/sound/pcm.h                                |   2 +
+ io_uring/io_uring.c                                |   1 +
+ io_uring/net.c                                     |  14 +-
+ io_uring/uring_cmd.h                               |   6 -
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250523
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9857af0fcff385c75433f2162c30c62eb912ef6d

### Commit Message
```
[PATCH] binder: fix yet another UAF in binder_devices

Commit e77aff5528a18 ("binderfs: fix use-after-free in binder_devices")
addressed a use-after-free where devices could be released without first
being removed from the binder_devices list. However, there is a similar
path in binder_free_proc() that was missed:

  ==================================================================
  BUG: KASAN: slab-use-after-free in binder_remove_device+0xd4/0x100
  Write of size 8 at addr ffff0000c773b900 by task umount/467
  CPU: 12 UID: 0 PID: 467 Comm: umount Not tainted 6.15.0-rc7-00138-g57483a362741 #9 PREEMPT
  Hardware name: linux,dummy-virt (DT)
  Call trace:
   binder_remove_device+0xd4/0x100
   binderfs_evict_inode+0x230/0x2f0
   evict+0x25c/0x5dc
   iput+0x304/0x480
   dentry_unlink_inode+0x208/0x46c
   __dentry_kill+0x154/0x530
   [...]

  Allocated by task 463:
   __kmalloc_cache_noprof+0x13c/0x324
   binderfs_binder_device_create.isra.0+0x138/0xa60
   binder_ctl_ioctl+0x1ac/0x230
  [...]

  Freed by task 215:
   kfree+0x184/0x31c
   binder_proc_dec_tmpref+0x33c/0x4ac
   binder_deferred_func+0xc10/0x1108
   process_one_work+0x520/0xba4
  [...]
  ==================================================================

Call binder_remove_device() within binder_free_proc() to ensure the
device is removed from the binder_devices list before being kfreed.

Cc: stable@vger.kernel.org
Fixes: 12d909cac1e1 ("binderfs: add new binder devices to binder_devices")
Reported-by: syzbot+4af454407ec393de51d6@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=4af454407ec393de51d6
Tested-by: syzbot+4af454407ec393de51d6@syzkaller.appspotmail.com
Signed-off-by: Carlos Llamas <cmllamas@google.com>
Link: https://lore.kernel.org/r/20250524220758.915028-1-cmllamas@google.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/android/binder.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `drivers/android/binder.c`

**Changed lines:**
```diff
+		binder_remove_device(device);
```
