# Patch Context: SYZBOT-2faac0423fdc9692

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1dbd9ceb390c4c61d28cf2c9251dd2015946ce51

### Commit Message
```
[PATCH] fs: open block device after superblock creation

Currently get_tree_bdev and mount_bdev open the block device before
committing to allocating a super block. That creates problems for
restricting the number of writers to a device, and also leads to a
unusual and not very helpful holder (the fs_type).

Reorganize the super block code to first look whether the superblock for
a particular device does already exist and open the block device only if
it doesn't.

[hch: port to before the bdev_handle changes,
      duplicate the bdev read-only check from blkdev_get_by_path,
      extend the fsfree_mutex coverage to protect against freezes,
      fix an open bdev leak when the bdev is frozen,
      use the bdev local variable more,
      rename the s variable to sb to be more descriptive]
[brauner: remove references to mounts as they're mostly irrelevant]

Signed-off-by: Jan Kara <jack@suse.cz>
Signed-off-by: Christoph Hellwig <hch@lst.de>
Message-Id: <20230724175145.201318-1-hch@lst.de>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 fs/super.c | 194 +++++++++++++++++++++++++++--------------------------
 1 file changed, 98 insertions(+), 96 deletions(-)
```

### File: `fs/super.c`

**Changed lines:**
```diff
-	s->s_bdev = data;
-	s->s_dev = s->s_bdev->bd_dev;
-	s->s_bdi = bdi_get(s->s_bdev->bd_disk->bdi);
-
-	if (bdev_stable_writes(s->s_bdev))
-		s->s_iflags |= SB_I_STABLE_WRITES;
+	s->s_dev = *(dev_t *)data;
-	return !(s->s_iflags & SB_I_RETIRED) && s->s_bdev == fc->sget_key;
+	return !(s->s_iflags & SB_I_RETIRED) &&
+		s->s_dev == *(dev_t *)fc->sget_key;
+}
+
+static int setup_bdev_super(struct super_block *sb, int sb_flags,
+		struct fs_context *fc)
+{
+	blk_mode_t mode = sb_open_mode(sb_flags);
+	struct block_device *bdev;
+
+	bdev = blkdev_get_by_dev(sb->s_dev, mode, sb->s_type, &fs_holder_ops);
+	if (IS_ERR(bdev)) {
+		if (fc)
+			errorf(fc, "%s: Can't open blockdev", fc->source);
+		return PTR_ERR(bdev);
+	}
+
+	/*
+	 * This really should be in blkdev_get_by_dev, but right now can't due
+	 * to legacy issues that require us to allow opening a block device node
+	 * writable from userspace even for a read-only block device.
+	 */
+	if ((mode & BLK_OPEN_WRITE) && bdev_read_only(bdev)) {
+		blkdev_put(bdev, sb->s_type);
+		return -EACCES;
+	}
+
+	/*
+	 * Until SB_BORN flag is set, there can be no active superblock
+	 * references and thus no filesystem freezing. get_active_super() will
+	 * just loop waiting for SB_BORN so even freeze_bdev() cannot proceed.
+	 *
+	 * It is enough to check bdev was not frozen before we set s_bdev.
+	 */
+	mutex_lock(&bdev->bd_fsfreeze_mutex);
+	if (bdev->bd_fsfreeze_count > 0) {
+		mutex_unlock(&bdev->bd_fsfreeze_mutex);
+		if (fc)
+			warnf(fc, "%pg: Can't mount, blockdev is frozen", bdev);
+		blkdev_put(bdev, sb->s_type);
+		return -EBUSY;
+	}
... (truncated)
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aca740cecbe57b12bd9c1fc632092af5ebacda0c

### Commit Message
```
[PATCH] fs: open block device after superblock creation

Currently get_tree_bdev and mount_bdev open the block device before
committing to allocating a super block. That creates problems for
restricting the number of writers to a device, and also leads to a
unusual and not very helpful holder (the fs_type).

Reorganize the super block code to first look whether the superblock for
a particular device does already exist and open the block device only if
it doesn't.

[hch: port to before the bdev_handle changes,
      duplicate the bdev read-only check from blkdev_get_by_path,
      extend the fsfree_mutex coverage to protect against freezes,
      fix an open bdev leak when the bdev is frozen,
      use the bdev local variable more,
      rename the s variable to sb to be more descriptive]
[brauner: remove references to mounts as they're mostly irrelevant]
[brauner & hch: fold fixes for romfs and cramfs for
                syzbot+2faac0423fdc9692822b@syzkaller.appspotmail.com]

Signed-off-by: Jan Kara <jack@suse.cz>
Signed-off-by: Christoph Hellwig <hch@lst.de>
Message-Id: <20230724175145.201318-1-hch@lst.de>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 fs/cramfs/inode.c |   8 +-
 fs/romfs/super.c  |  10 ++-
 fs/super.c        | 188 +++++++++++++++++++++++-----------------------
 3 files changed, 107 insertions(+), 99 deletions(-)
```

### File: `fs/cramfs/inode.c`

**Changed lines:**
```diff
+	generic_shutdown_super(sb);
+
-		kill_mtd_super(sb);
+		put_mtd_device(sb->s_mtd);
+		sb->s_mtd = NULL;
-		kill_block_super(sb);
+		sync_blockdev(sb->s_bdev);
+		blkdev_put(sb->s_bdev, sb->s_type);
```

### File: `fs/romfs/super.c`

**Changed lines:**
```diff
+	generic_shutdown_super(sb);
+
-		kill_mtd_super(sb);
-		return;
+		put_mtd_device(sb->s_mtd);
+		sb->s_mtd = NULL;
-		kill_block_super(sb);
-		return;
+		sync_blockdev(sb->s_bdev);
+		blkdev_put(sb->s_bdev, sb->s_type);
```

### File: `fs/super.c`

**Changed lines:**
```diff
-	s->s_bdev = data;
-	s->s_dev = s->s_bdev->bd_dev;
-	s->s_bdi = bdi_get(s->s_bdev->bd_disk->bdi);
-
-	if (bdev_stable_writes(s->s_bdev))
-		s->s_iflags |= SB_I_STABLE_WRITES;
+	s->s_dev = *(dev_t *)data;
-	return !(s->s_iflags & SB_I_RETIRED) && s->s_bdev == fc->sget_key;
+	return !(s->s_iflags & SB_I_RETIRED) &&
+		s->s_dev == *(dev_t *)fc->sget_key;
+}
+
+static int setup_bdev_super(struct super_block *sb, int sb_flags,
+		struct fs_context *fc)
+{
+	blk_mode_t mode = sb_open_mode(sb_flags);
+	struct block_device *bdev;
+
+	bdev = blkdev_get_by_dev(sb->s_dev, mode, sb->s_type, &fs_holder_ops);
+	if (IS_ERR(bdev)) {
+		if (fc)
+			errorf(fc, "%s: Can't open blockdev", fc->source);
+		return PTR_ERR(bdev);
+	}
+
+	/*
+	 * This really should be in blkdev_get_by_dev, but right now can't due
+	 * to legacy issues that require us to allow opening a block device node
+	 * writable from userspace even for a read-only block device.
+	 */
+	if ((mode & BLK_OPEN_WRITE) && bdev_read_only(bdev)) {
+		blkdev_put(bdev, sb->s_type);
+		return -EACCES;
+	}
+
+	/*
+	 * Until SB_BORN flag is set, there can be no active superblock
+	 * references and thus no filesystem freezing. get_active_super() will
+	 * just loop waiting for SB_BORN so even freeze_bdev() cannot proceed.
+	 *
+	 * It is enough to check bdev was not frozen before we set s_bdev.
+	 */
+	mutex_lock(&bdev->bd_fsfreeze_mutex);
+	if (bdev->bd_fsfreeze_count > 0) {
+		mutex_unlock(&bdev->bd_fsfreeze_mutex);
+		if (fc)
+			warnf(fc, "%pg: Can't mount, blockdev is frozen", bdev);
+		blkdev_put(bdev, sb->s_type);
+		return -EBUSY;
+	}
... (truncated)
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=d7b3af5a77e8d8da28f435f313e069aea5bcf172

### Commit Message
```
[PATCH] Add linux-next specific files for 20230728

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  366 ++
 Next/Trees        |  368 ++
 Next/merge.log    | 8500 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9235 insertions(+)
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
+origin		57012c57536f8814dec92e74197ee96c3498d24e
+fixes		d528014517f2b0531862c02865b9d4c908019dc4
+mm-hotfixes	22f4dbb11d195d6b3044a6af87f7875b9f4511ec
+kbuild-current	df01b7cfcef08bf3fdcac2909d0e1910781d6bfd
+arc-current	30a0b95b1335e12efef89dd78518ed3e4a71a763
+arm-current	2b951b0efbaa6c805854b60c11f08811054d50cd
+arm64-fixes	05d881b85b48c7ac6a7c92ce00aa916c4a84d052
+arm-soc-fixes	92d39d018347ead1078dcba3cb1d8aeb9de79e04
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	faafd6ca7e6e7100d21d3f43ec17674f36c9f843
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	4055eabe04a26f5d113b5a02588b20b5e166a753
+powerpc-fixes	106ea7ffd56b0f9454cd4f625474967f12ac4dbd
+s390-fixes	2608766756578629b42b54c8307c56269ca07a33
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		57012c57536f8814dec92e74197ee96c3498d24e
+bpf		bcc29b7f5af6797702c2306a7aacb831fc5ce9cb
+ipsec		6018a266279b1a75143c7c0804dd08a5fc4c3e0b
+netfilter	d4a7ce642100765119a872d4aba1bf63e3a22c8a
+ipvs		d4a7ce642100765119a872d4aba1bf63e3a22c8a
+wireless	456b5e85d8a56e5563573b10e0840c7ae59373da
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	ae463563b7a1b7d4a3d0b065b09d37a76b693937
+sound-current	3b9adfbba5af9e1e83897e832fbe6f5778bfc5d3
+sound-asoc-fixes	2821cfc936af7bef93711fb328fb790f442197f0
+regmap-fixes	6eaae198076080886b9e7d57f4ae06fa782f90ef
+regulator-fixes	cf9baae9e4f2f11ccad314d6e0ba879c6cd9ebd7
+spi-fixes	7c12f186bfdd11a65f35f7762bf9cb691db3e81b
+pci-current	b607aa1edc9ca2ff16ae29c48e3e4090fae8aeab
+driver-core.current	6eaae198076080886b9e7d57f4ae06fa782f90ef
+tty.current	748c5ea8b8796ae8ee80b8d3a3d940570b588d59
+usb.current	7f2327666a9080e428166964e37548b0168cd5e9
+usb-serial-fixes	d245aedc00775c4d7265a9f4522cc4e1fd34d102
+phy		13c088cf3657d70893d75cf116be937f1509cc0f
+staging.current	5f1c7031e044cb2fba82836d55cc235e2ad619dc
+iio-fixes	6811694eb2f6b7a4e97be2029edc7dd6a39460f8
+counter-current	aead78125a987f48944bff2001f61df72b95afc4
+char-misc.current	f8ea95021022826a010f56cf19451c21f4c9c155
+soundwire-fixes	7891d0a5ce6f627132d3068ba925cf86f29008b1
+thunderbolt-fixes	6995e2de6891c724bfeb2db33d7b87775f913ad1
+input-current	eb09074bdb05ffd6bfe77f8b4a41b76ef78c997b
+crypto-current	0b7ec177b589842c0abf9e91459c83ba28d32452
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	569f8b501b177f21121d483a96491716ab8905f4
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	d2a257684758b7253ed37c4642b68e0fc1e9bfac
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
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 28 Jul 2023 08:44:29 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  81% (4813/5937)
+HEAD is now at 0a8db05b571a Merge tag 'platform-drivers-x86-v6.5-3' of git://git.kernel.org/pub/scm/linux/kernel/git/pdx86/platform-drivers-x86
+Merging origin/master (57012c57536f Merge tag 'net-6.5-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 0a8db05b571a..57012c57536f
+Fast-forward (no commit created; -m option ignored)
+ Documentation/networking/napi.rst                  |  13 +-
+ drivers/net/bonding/bond_main.c                    |   5 +
+ drivers/net/can/usb/gs_usb.c                       |   2 +
+ drivers/net/dsa/qca/qca8k-8xxx.c                   |   7 +-
+ drivers/net/dsa/qca/qca8k-common.c                 |  19 ++-
+ drivers/net/ethernet/atheros/atl1c/atl1c_main.c    |   7 +-
+ drivers/net/ethernet/atheros/atl1e/atl1e_main.c    |   7 +-
+ drivers/net/ethernet/atheros/atlx/atl1.c           |   7 +-
+ drivers/net/ethernet/emulex/benet/be_main.c        |   3 +-
+ drivers/net/ethernet/freescale/fec_main.c          |  18 ++-
+ drivers/net/ethernet/hisilicon/hns3/hnae3.h        |   7 +-
+ .../hisilicon/hns3/hns3_common/hclge_comm_cmd.c    |  22 ++-
+ .../hisilicon/hns3/hns3_common/hclge_comm_cmd.h    |   2 +
+ drivers/net/ethernet/hisilicon/hns3/hns3_debugfs.c |   3 +
+ .../net/ethernet/hisilicon/hns3/hns3pf/hclge_dcb.c |  51 ++++++-
+ .../ethernet/hisilicon/hns3/hns3pf/hclge_debugfs.c |   3 +-
+ .../net/ethernet/hisilicon/hns3/hns3pf/hclge_tm.c  |  34 ++++-
+ .../net/ethernet/hisilicon/hns3/hns3pf/hclge_tm.h  |   4 +
+ drivers/net/ethernet/intel/i40e/i40e_debugfs.c     |   2 +-
+ drivers/net/ethernet/intel/iavf/iavf_main.c        |  11 +-
+ drivers/net/ethernet/intel/ice/ice_ethtool_fdir.c  |  26 ++--
+ drivers/net/ethernet/intel/igc/igc_main.c          |  40 +++--
+ drivers/net/ethernet/intel/ixgbe/ixgbe_main.c      |   2 +-
+ .../ethernet/marvell/octeontx2/af/rvu_npc_hash.c   |  43 +++++-
+ .../ethernet/marvell/octeontx2/af/rvu_npc_hash.h   |   8 +-
+ drivers/net/ethernet/stmicro/stmmac/dwmac4_lib.c   |   4 +-
+ drivers/net/ipa/ipa_table.c                        |  22 +--
+ drivers/net/macvlan.c                              |   1 +
+ drivers/net/phy/marvell10g.c                       |   7 +
+ drivers/net/team/team.c                            |   9 ++
+ drivers/net/virtio_net.c                           |   4 +-
+ drivers/net/vxlan/vxlan_core.c                     | 165 +++++++++++++--------
+ drivers/phy/hisilicon/phy-hisi-inno-usb2.c         |   2 +-
+ drivers/phy/mediatek/phy-mtk-dp.c                  |   2 +-
+ drivers/phy/mediatek/phy-mtk-hdmi-mt8195.c         |   2 +-
+ drivers/phy/qualcomm/phy-qcom-snps-femto-v2.c      |  78 ++++++----
+ drivers/soundwire/amd_manager.c                    |   4 +-
+ drivers/soundwire/bus.c                            |   8 +-
+ drivers/soundwire/qcom.c                           |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230728
```
