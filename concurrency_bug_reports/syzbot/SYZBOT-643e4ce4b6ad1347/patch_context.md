# Patch Context: SYZBOT-643e4ce4b6ad1347

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=322c4293ecc58110227b49d7e47ae37b9b03566f

### Commit Message
```
[PATCH] loop: make autoclear operation asynchronous

syzbot is reporting circular locking problem at __loop_clr_fd() [1], for
commit 87579e9b7d8dc36e ("loop: use worker per cgroup instead of kworker")
is calling destroy_workqueue() with disk->open_mutex held.

This circular dependency cannot be broken unless we call __loop_clr_fd()
without holding disk->open_mutex. Therefore, defer __loop_clr_fd() from
lo_release() to a WQ context.

Link: https://syzkaller.appspot.com/bug?extid=643e4ce4b6ad1347d372 [1]
Reported-by: syzbot <syzbot+643e4ce4b6ad1347d372@syzkaller.appspotmail.com>
Suggested-by: Christoph Hellwig <hch@infradead.org>
Cc: Jan Kara <jack@suse.cz>
Tested-by: syzbot+643e4ce4b6ad1347d372@syzkaller.appspotmail.com
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Reviewed-by: Christoph Hellwig <hch@lst.de>
Link: https://lore.kernel.org/r/1ed7df28-ebd6-71fb-70e5-1c2972e05ddb@i-love.sakura.ne.jp
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 drivers/block/loop.c | 65 ++++++++++++++++++++++++--------------------
 drivers/block/loop.h |  1 +
 2 files changed, 37 insertions(+), 29 deletions(-)
```

### File: `drivers/block/loop.c`

**Changed lines:**
```diff
-static void __loop_clr_fd(struct loop_device *lo, bool release)
+static void __loop_clr_fd(struct loop_device *lo)
-	/* This is safe: open() is still holding a reference. */
-	module_put(THIS_MODULE);
-		/*
-		 * open_mutex has been held already in release path, so don't
-		 * acquire it if this function is called in such case.
-		 *
-		 * If the reread partition isn't from release path, lo_refcnt
-		 * must be at least one and it can only become zero when the
-		 * current holder is released.
-		 */
-		if (!release)
-			mutex_lock(&lo->lo_disk->open_mutex);
+		mutex_lock(&lo->lo_disk->open_mutex);
-		if (!release)
-			mutex_unlock(&lo->lo_disk->open_mutex);
+		mutex_unlock(&lo->lo_disk->open_mutex);
-	/*
-	 * lo->lo_state is set to Lo_unbound here after above partscan has
-	 * finished. There cannot be anybody else entering __loop_clr_fd() as
-	 * Lo_rundown state protects us from all the other places trying to
-	 * change the 'lo' device.
-	 */
+
+	fput(filp);
+}
+
+static void loop_rundown_completed(struct loop_device *lo)
+{
+	module_put(THIS_MODULE);
+}
-	/*
-	 * Need not hold lo_mutex to fput backing file. Calling fput holding
-	 * lo_mutex triggers a circular lock dependency possibility warning as
-	 * fput can take open_mutex which is usually taken before lo_mutex.
-	 */
-	fput(filp);
+static void loop_rundown_workfn(struct work_struct *work)
+{
+	struct loop_device *lo = container_of(work, struct loop_device,
+					      rundown_work);
+	struct block_device *bdev = lo->lo_device;
+	struct gendisk *disk = lo->lo_disk;
+
+	__loop_clr_fd(lo);
+	kobject_put(&bdev->bd_device.kobj);
+	module_put(disk->fops->owner);
+	loop_rundown_completed(lo);
+}
... (truncated)
```

### File: `drivers/block/loop.h`

**Changed lines:**
```diff
+	struct work_struct      rundown_work;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ea586a076e8aa606c59b66d86660590f18354b11

### Commit Message
```
[PATCH] Add linux-next specific files for 20211224

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   349 ++
 Next/Trees        |   351 ++
 Next/merge.log    | 13370 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14071 insertions(+)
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
+origin		76657eaef4a759e695eb1883d4f1d9af1e4ff9a8
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	e851dfae4371d3c751f1e18e8eb5eba993de1467
+arc-current	b9cac915c541749864acf02fa7f1b675d6048374
+arm-current	8536a5ef886005bc443c2da9b842d69fd3d7647f
+arm64-fixes	9c5d89bc10551f1aecd768b00fca3339a7b8c8ee
+arm-soc-fixes	7ad8b2fcb8509792a1714d937263aeb5bff4f654
+drivers-memory-fixes	8c5ba21c16bd7f8e23b8740dead6eaf164b8caa0
+tee-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+m68k-current	8a3c0a74ae87473589cb881a3854948d40000b7a
+powerpc-fixes	8734b41b3efe0fc6082c1937b0e88556c396dc96
+s390-fixes	85bf17b28f97ca2749968d8786dc423db320d9c2
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		391e5975c0208ce3739587b33eba08be3e473d79
+bpf		819d11507f6637731947836e6308f5966d64cf9d
+ipsec		68ac0f3810e76a853b5f7b90601a05c3048b8b54
+netfilter	8ca4090fec0217bcb89531c8be80fcfa66a397a1
+ipvs		a50e659b2a1be14784e80f8492aab177e67c53a2
+wireless-drivers	f7d55d2e439fa4430755d69a5d7ad16d43a5ebe6
+mac80211	60ec7fcfe76892a1479afab51ff17a4281923156
+rdma-fixes	12d3bbdd6bd2780b71cc466f3fbc6eb7d43bbc2a
+sound-current	edca7cc4b0accfa69dc032442fe0684e59c691b8
+sound-asoc-fixes	114157960f7223ad8ce9ad93020d69f67c9b3579
+regmap-fixes	459e1cd0d5ec360fb7e601701fbc1179e33de517
+regulator-fixes	85223d609c99eaa07cc598632b426cb33753526f
+spi-fixes	0497943728c7695c474d643ffdf82de0d4183630
+pci-current	87620512681a20ef24ece85ac21ff90c9efed37d
+driver-core.current	136057256686de39cc3a07c2e39ef6bc43003ff6
+tty.current	a7904a538933c525096ca2ccde1e60d0ee62c08e
+usb.current	3f345e907a8e7c56fdebf7231cd67afc85d02aaa
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	a7904a538933c525096ca2ccde1e60d0ee62c08e
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		f0ae8685b2858fc1dabf5ea743642abb5f242375
+staging.current	d58071a8a76d779eedab38033ae4c821c30295a5
+iio-fixes	8f80931a3a4d6a9efd759a7edba9528489453a2d
+char-misc.current	3a0152b219523227c2a62a0a122cf99608287176
+soundwire-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+thunderbolt-fixes	a7904a538933c525096ca2ccde1e60d0ee62c08e
+input-current	4ebfee2bbc1a9c343dd50565ba5ae249fac32267
+crypto-current	27750a315aba7e6675bb1c3dfd4481c4f6888af1
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+modules-fixes	2a987e65025e2b79c6d453b78cb5985ac6e5eb26
+dmaengine-fixes	822c9f2b833c53fc67e8adf6f63ecc3ea24d502c
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	27a030e8729255b2068f35c1cd609b532b263311
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	URL
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/fscrypt.git#for-stable
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#master
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf.git#master
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#master
+wireless-drivers	git	git://git.kernel.org/pub/scm/linux/kernel/git/kvalo/wireless-drivers.git#master
+mac80211	git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/helgaas/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-gadget-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/balbi/usb.git#fixes
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#for-usb-fixes
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 24 Dec 2021 08:08:36 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  65% (5808/8866)
+HEAD is now at 3f066e882bf1 Merge tag 'for-5.16/parisc-7' of git://git.kernel.org/pub/scm/linux/kernel/git/deller/parisc-linux
+Merging origin/master (76657eaef4a7 Merge tag 'net-5.16-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 3f066e882bf1..76657eaef4a7
+Fast-forward (no commit created; -m option ignored)
+ Documentation/networking/bonding.rst               |  11 +-
+ .../ethernet/freescale/dpaa2/overview.rst          |   1 +
+ Documentation/networking/timestamping.rst          |   4 +-
+ Documentation/sound/hd-audio/models.rst            |   2 +
+ arch/arm/boot/dts/imx6qdl-wandboard.dtsi           |   1 +
+ .../dts/allwinner/sun50i-h5-orangepi-zero-plus.dts |   2 +-
+ arch/arm64/boot/dts/freescale/fsl-lx2160a.dtsi     |   4 +-
+ drivers/bus/sunxi-rsb.c                            |   8 +-
+ drivers/gpio/gpio-dln2.c                           |  19 ++-
+ drivers/gpio/gpio-virtio.c                         |   6 +-
+ drivers/mmc/core/core.c                            |   7 +-
+ drivers/mmc/core/core.h                            |   1 +
+ drivers/mmc/core/host.c                            |   9 ++
+ drivers/mmc/host/meson-mx-sdhc-mmc.c               |  16 ++
+ drivers/mmc/host/mmci_stm32_sdmmc.c                |   2 +
+ drivers/mmc/host/sdhci-tegra.c                     |  43 +++--
+ drivers/net/bonding/bond_options.c                 |   2 +-
+ drivers/net/ethernet/google/gve/gve_adminq.c       |   8 +-
+ drivers/net/ethernet/intel/ice/ice_base.c          |  17 ++
+ drivers/net/ethernet/intel/ice/ice_txrx.c          |  19 ++-
+ drivers/net/ethernet/intel/ice/ice_txrx.h          |   1 -
+ drivers/net/ethernet/intel/ice/ice_xsk.c           |  66 ++++----
+ drivers/net/ethernet/intel/igb/igb_main.c          |  19 ++-
+ drivers/net/ethernet/lantiq_xrx200.c               |  34 ++--
+ .../net/ethernet/marvell/prestera/prestera_main.c  |  35 +++--
+ drivers/net/ethernet/micrel/ks8851_par.c           |   2 +
+ drivers/net/ethernet/qlogic/qlcnic/qlcnic_sriov.h  |   2 +-
+ .../ethernet/qlogic/qlcnic/qlcnic_sriov_common.c   |  12 +-
+ .../net/ethernet/qlogic/qlcnic/qlcnic_sriov_pf.c   |   4 +-
+ drivers/net/ethernet/sfc/falcon/rx.c               |   5 +-
+ drivers/net/ethernet/sfc/rx_common.c               |   5 +-
+ drivers/net/ethernet/smsc/smc911x.c                |   5 +
+ .../net/ethernet/stmicro/stmmac/dwmac-visconti.c   |   2 +-
+ drivers/net/ethernet/stmicro/stmmac/stmmac_ptp.c   |   2 +-
+ drivers/net/fjes/fjes_main.c                       |   5 +
+ drivers/net/hamradio/mkiss.c                       |   4 +-
+ drivers/net/tun.c                                  | 115 +++++++-------
+ drivers/net/usb/asix_common.c                      |   8 +-
+ drivers/net/usb/r8152.c                            |  43 ++++-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20211224
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=04fe99a8d936d46a310ca61b8b63dc270962bf01

### Commit Message
```
[PATCH] Add linux-next specific files for 20211207

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  347 ++
 Next/Trees        |  349 ++
 Next/merge.log    | 8477 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9174 insertions(+)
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
+origin		f80ef9e49fdfbfbc4197711230098b90e6b05a7e
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	e851dfae4371d3c751f1e18e8eb5eba993de1467
+arc-current	b9cac915c541749864acf02fa7f1b675d6048374
+arm-current	418ace9992a7647c446ed3186df40cf165b67298
+arm64-fixes	35b6b28e69985eafb20b3b2c7bd6eca452b56b53
+arm-soc-fixes	383a44aec91c327ef4a9d03cfa65d1eaf3746c06
+drivers-memory-fixes	8c5ba21c16bd7f8e23b8740dead6eaf164b8caa0
+tee-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+m68k-current	8a3c0a74ae87473589cb881a3854948d40000b7a
+powerpc-fixes	3dc709e518b47386e6af937eaec37bb36539edfd
+s390-fixes	0fcfb00b28c0b7884635dacf38e46d60bf3d4eb1
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		2be6d4d16a0849455a5c22490e3c5983495fed00
+bpf		2fa7d94afc1afbb4d702760c058dc2d7ed30f226
+ipsec		ec3bb890817e4398f2d46e12e2e205495b116be9
+netfilter	b43c2793f5e9910862e8fe07846b74e45b104501
+ipvs		619ca0d0108a5866cca7793bd7e19c5d7a30e750
+wireless-drivers	191587cd1a5f36852a0fc32cff2d5bc7680551db
+mac80211	1eda919126b420fee6b8d546f7f728fbbd4b8f11
+rdma-fixes	db6169b5bac1c75ed37cfdaedc7dfb1618f3f362
+sound-current	fb1af5bea4670c835e42fc0c14c49d3499468774
+sound-asoc-fixes	de2138b0ab8ac888a97868a08c29c2e37f8b71bd
+regmap-fixes	459e1cd0d5ec360fb7e601701fbc1179e33de517
+regulator-fixes	6966df483d7b5b218aeb0e13e7e334a8fc3c1744
+spi-fixes	4095fa088b566c9b5a191276c05e2db4e57a9bfe
+pci-current	39bd54d43b3f8b3c7b3a75f5d868d8bb858860e7
+driver-core.current	136057256686de39cc3a07c2e39ef6bc43003ff6
+tty.current	0fcfb00b28c0b7884635dacf38e46d60bf3d4eb1
+usb.current	0fcfb00b28c0b7884635dacf38e46d60bf3d4eb1
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		f0ae8685b2858fc1dabf5ea743642abb5f242375
+staging.current	d58071a8a76d779eedab38033ae4c821c30295a5
+iio-fixes	893621e0606747c5bbefcaf2794d12c7aa6212b7
+char-misc.current	0edeb8992db8e7de9b8fe3164ace9a4356b17021
+soundwire-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+thunderbolt-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+input-current	1d72d9f960ccf1052a0630a68c3d358791dbdaaa
+crypto-current	beaaaa37c664e9afdf2913aee19185d8e3793b50
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+modules-fixes	0d67e332e6df72f43eaa21228daa3a79e23093f3
+dmaengine-fixes	fa51b16d05583c7aebbc06330afb50276243d198
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	27a030e8729255b2068f35c1cd609b532b263311
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	URL
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/fscrypt.git#for-stable
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#master
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf.git#master
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#master
+wireless-drivers	git	git://git.kernel.org/pub/scm/linux/kernel/git/kvalo/wireless-drivers.git#master
+mac80211	git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/helgaas/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-gadget-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/balbi/usb.git#fixes
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#for-usb-fixes
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jeyu/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Tue, 07 Dec 2021 08:11:42 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 944207047ca4 Merge tag 'usb-5.16-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb
+Merging origin/master (f80ef9e49fdf Merge tag 'docs-5.16-3' of git://git.lwn.net/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 944207047ca4..f80ef9e49fdf
+Fast-forward (no commit created; -m option ignored)
+ .../admin-guide/blockdev/drbd/figures.rst          |  4 +--
+ .../drbd/{node-states-8.dot => peer-states-8.dot}  |  5 ----
+ Documentation/conf.py                              | 15 +++++++----
+ .../devicetree/bindings/spi/spi-rockchip.yaml      |  1 +
+ Documentation/process/changes.rst                  | 11 ++++++++
+ Documentation/process/submitting-patches.rst       |  3 ++-
+ Makefile                                           |  2 +-
+ arch/parisc/Makefile                               |  5 ++++
+ arch/parisc/configs/generic-64bit_defconfig        | 14 +++++++++-
+ arch/parisc/install.sh                             |  1 +
+ arch/parisc/kernel/time.c                          | 30 ++++++----------------
+ arch/x86/Kconfig                                   |  1 +
+ arch/x86/platform/efi/quirks.c                     |  3 ++-
+ drivers/char/agp/parisc-agp.c                      |  6 ++---
+ include/linux/regulator/driver.h                   | 14 +++++-----
+ 15 files changed, 68 insertions(+), 47 deletions(-)
+ rename Documentation/admin-guide/blockdev/drbd/{node-states-8.dot => peer-states-8.dot} (71%)
+Merging fixes/fixes (d06c942efea4 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging kbuild-current/fixes (e851dfae4371 Merge tag 'kgdb-5.16-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/danielt/linux)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (b9cac915c541 ARC: thread_info.h: correct two typos in a comment)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Merge made by the 'recursive' strategy.
+ arch/arc/include/asm/thread_info.h | 4 ++--
+ 1 file changed, 2 insertions(+), 2 deletions(-)
+Merging arm-current/fixes (418ace9992a7 ARM: 9156/1: drop cc-option fallbacks for architecture selection)
+$ git merge -m Merge branch 'fixes' of git://git.armlinux.org.uk/~rmk/linux-arm.git arm-current/fixes
+Already up to date.
+Merging arm64-fixes/for-next/fixes (35b6b28e6998 arm64: ftrace: add missing BTIs)
+$ git merge -m Merge branch 'for-next/fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux arm64-fixes/for-next/fixes
+Already up to date.
+Merging arm-soc-fixes/arm/fixes (383a44aec91c memory: mtk-smi: Fix a null dereference for the ostd)
+$ git merge -m Merge branch 'arm/fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git arm-soc-fixes/arm/fixes
+Already up to date.
+Merging drivers-memory-fixes/fixes (8c5ba21c16bd memory: mtk-smi: Fix a null dereference for the ostd)
+$ git merge -m Merge branch 'fixes' of https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git drivers-memory-fixes/fixes
+Merge made by the 'recursive' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20211207
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=f9006acc8dfe59e25aa75729728ac57a8d84fc32

### Commit Message
```
[PATCH] netfilter: arp_tables: pass table pointer via nf_hook_ops

Same change as previous patch.  Only difference:
no need to handle NULL template_ops parameter, the only caller
(arptable_filter) always passes non-NULL argument.

This removes all remaining accesses to net->ipv4.arptable_filter.

Signed-off-by: Florian Westphal <fw@strlen.de>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/linux/netfilter_arp/arp_tables.h |  2 +-
 net/ipv4/netfilter/arp_tables.c          | 43 ++++++++++++++++--------
 net/ipv4/netfilter/arptable_filter.c     |  6 ++--
 3 files changed, 32 insertions(+), 19 deletions(-)
```

### File: `include/linux/netfilter_arp/arp_tables.h`

**Changed lines:**
```diff
-			const struct nf_hook_ops *ops, struct xt_table **res);
+			const struct nf_hook_ops *ops);
```

### File: `net/ipv4/netfilter/arp_tables.c`

**Changed lines:**
```diff
-			const struct nf_hook_ops *ops,
-			struct xt_table **res)
+			const struct nf_hook_ops *template_ops)
-	int ret;
+	struct nf_hook_ops *ops;
+	unsigned int num_ops;
+	int ret, i;
-	if (ret != 0)
-		goto out_free;
+	if (ret != 0) {
+		xt_free_table_info(newinfo);
+		return ret;
+	}
-		ret = PTR_ERR(new_table);
-		goto out_free;
+		xt_free_table_info(newinfo);
+		return PTR_ERR(new_table);
-	/* set res now, will see skbs right after nf_register_net_hooks */
-	WRITE_ONCE(*res, new_table);
+	num_ops = hweight32(table->valid_hooks);
+	if (num_ops == 0) {
+		ret = -EINVAL;
+		goto out_free;
+	}
-	ret = nf_register_net_hooks(net, ops, hweight32(table->valid_hooks));
-	if (ret != 0) {
-		__arpt_unregister_table(net, new_table);
-		*res = NULL;
+	ops = kmemdup(template_ops, sizeof(*ops) * num_ops, GFP_KERNEL);
+	if (!ops) {
+		ret = -ENOMEM;
+		goto out_free;
+	for (i = 0; i < num_ops; i++)
+		ops[i].priv = new_table;
+
+	new_table->ops = ops;
+
+	ret = nf_register_net_hooks(net, ops, num_ops);
+	if (ret != 0)
+		goto out_free;
+
-	xt_free_table_info(newinfo);
+	__arpt_unregister_table(net, new_table);
```

### File: `net/ipv4/netfilter/arptable_filter.c`

**Changed lines:**
```diff
-	return arpt_do_table(skb, state, state->net->ipv4.arptable_filter);
+	return arpt_do_table(skb, state, priv);
-	err = arpt_register_table(net, &packet_filter, repl, arpfilter_ops,
-				  &net->ipv4.arptable_filter);
+	err = arpt_register_table(net, &packet_filter, repl, arpfilter_ops);
-	net->ipv4.arptable_filter = NULL;
```
