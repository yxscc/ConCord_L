# Patch Context: SYZBOT-1fb38bb7d3ce0fa3

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=4b358aabb93a2c654cd1dcab1a25a589f6e2b153

### Commit Message
```
[PATCH] Add linux-next specific files for 20210813

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   334 ++
 Next/Trees        |   336 ++
 Next/merge.log    | 10760 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11431 insertions(+)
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
+origin		f8fbb47c6e86c0b75f8df864db702c3e3f757361
+fixes		614124bea77e452aa6df7a8714e8bc820b489922
+kbuild-current	36a21d51725af2ce0700c6ebcb6b9594aac658a6
+arc-current	669d94219d91a2ba950bb12ece69cf0ada53ad4f
+arm-current	463dbba4d189750c2f576449d0bbb11c5413712e
+arm64-fixes	017f5fb9ce793e3558db94ee72068622bc0b79db
+arm-soc-fixes	cbfece75186d6dae6e0fe2b3492ac76eb380afdb
+drivers-memory-fixes	e73f0f0ee7541171d89f2e2491130c7771ba58d3
+m68k-current	21ed49265986931b8921a2404394426870245bd2
+powerpc-fixes	cbc06f051c524dcfe52ef0d1f30647828e226d30
+s390-fixes	ecd92e2167c30faa18df21e3ec3dbec510ddebaa
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		a9a507013a6f98218d1797c8808bd9ba1e79782d
+bpf		2d3a1e3615c5449a4583010f41a6f824a4ffa03e
+ipsec		480e93e12aa04d857f7cc2e6fcec181c0d690404
+netfilter	e3245a7b7b34bd2e97f744fd79463add6e9d41f4
+ipvs		269fc69533de73a9065c0b7971bcd109880290b3
+wireless-drivers	abf3d98dee7c4038152ce88833ddc2189f68cbd4
+mac80211		d09c548dbf3b31cb07bba562e0f452edfa01efe3
+rdma-fixes	2638a32348bbb1c384dbbd515fd2b12c155f0188
+sound-current	67bb66d32905627e29400e2cb7f87a7c4c8cf667
+sound-asoc-fixes	66479edf46aa8ead738d1cc3040717c377a97533
+regmap-fixes	ff1176468d368232b684f75e82563369208bc371
+regulator-fixes	25b549d69e17b24ae7fee1fdf657027c28ea0654
+spi-fixes	36a21d51725af2ce0700c6ebcb6b9594aac658a6
+pci-current	d5450c42cbc30a51a7ad8c4c1bedc765b552c427
+driver-core.current	36a21d51725af2ce0700c6ebcb6b9594aac658a6
+tty.current	36a21d51725af2ce0700c6ebcb6b9594aac658a6
+usb.current	664cc971fb259007e49cc8a3ac43b0787d89443f
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	8da0e55c7988ef9f08a708c38e5c75ecd8862cf8
+usb-chipidea-fixes	5df09c15bab98463203c83ecab88b9321466e626
+phy		e73f0f0ee7541171d89f2e2491130c7771ba58d3
+staging.current	a5056c0bc24f6c9982cfe6f4e3301f3c7d682191
+iio-fixes	5afc1540f13804a31bb704b763308e17688369c5
+char-misc.current	36a21d51725af2ce0700c6ebcb6b9594aac658a6
+soundwire-fixes	e73f0f0ee7541171d89f2e2491130c7771ba58d3
+thunderbolt-fixes	36a21d51725af2ce0700c6ebcb6b9594aac658a6
+input-current	818b26588994d9d95743fca0a427f08ec6c1c41d
+crypto-current	66192b2e3fd8ab97ed518d6c0240e26655a20b4b
+vfio-fixes	dc51ff91cf2d1e9a2d941da483602f71d4a51472
+kselftest-fixes	567c39047dbee341244fe3bf79fea24ee0897ff9
+modules-fixes	055f23b74b20f2824ce33047b4cf2e2aa856bf3b
+dmaengine-fixes	7199ddede9f0f2f68d41e6928e1c6c4bca9c39c0
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	b48027083a78b13356695555a05b0e085e378687
+mfd-fixes	a61f4661fba404418a7c77e86586dc52a58a93c6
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
+mac80211		git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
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
+backlight-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/lee/backlight.git#for-backlight-fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 13 Aug 2021 08:30:07 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  81% (5572/6815)
+HEAD is now at 761c6d7ec820 Merge tag 'arc-5.14-rc6' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc
+Merging origin/master (f8fbb47c6e86 Merge branch 'for-v5.14' of git://git.kernel.org/pub/scm/linux/kernel/git/ebiederm/user-namespace)
+$ git merge origin/master
+Updating 761c6d7ec820..f8fbb47c6e86
+Fast-forward
+ Documentation/userspace-api/seccomp_filter.rst |   2 +-
+ MAINTAINERS                                    |   3 +-
+ fs/notify/fanotify/fanotify_user.c             |  17 ++--
+ fs/notify/inotify/inotify_user.c               |  17 ++--
+ include/asm-generic/vmlinux.lds.h              |   1 +
+ kernel/seccomp.c                               |   2 +-
+ kernel/ucount.c                                |  19 +++--
+ sound/core/pcm_native.c                        |   5 +-
+ sound/pci/hda/patch_realtek.c                  |   2 +
+ sound/soc/Kconfig                              |   1 +
+ sound/soc/amd/acp-da7219-max98357a.c           |   5 ++
+ sound/soc/amd/acp-pcm-dma.c                    |   2 +-
+ sound/soc/amd/raven/acp3x-pcm-dma.c            |   2 +-
+ sound/soc/amd/renoir/acp3x-pdm-dma.c           |   2 +-
+ sound/soc/amd/renoir/rn-pci-acp3x.c            |   2 +
+ sound/soc/codecs/Kconfig                       |   1 +
+ sound/soc/codecs/Makefile                      |   5 +-
+ sound/soc/codecs/cs42l42.c                     | 104 +++++++++++++++++--------
+ sound/soc/codecs/cs42l42.h                     |   3 +
+ sound/soc/codecs/nau8824.c                     |  42 ++--------
+ sound/soc/codecs/rt5682.c                      |   1 +
+ sound/soc/codecs/tlv320aic31xx.c               |  10 +++
+ sound/soc/codecs/tlv320aic32x4.c               |  33 ++++++--
+ sound/soc/codecs/wm_adsp.c                     |   1 -
+ sound/soc/intel/atom/sst-mfld-platform-pcm.c   |   3 +-
+ sound/soc/intel/boards/sof_da7219_max98373.c   |   2 +-
+ sound/soc/kirkwood/kirkwood-dma.c              |  26 +++++--
+ sound/soc/soc-component.c                      |  63 +++++++--------
+ sound/soc/sof/intel/Kconfig                    |   4 +-
+ sound/soc/sof/intel/hda-ipc.c                  |   4 +-
+ sound/soc/sof/intel/hda.c                      |  12 +++
+ sound/soc/uniphier/aio-dma.c                   |   2 +-
+ sound/soc/xilinx/xlnx_formatter_pcm.c          |   4 +-
+ 33 files changed, 242 insertions(+), 160 deletions(-)
+Merging fixes/fixes (614124bea77e Linux 5.13-rc5)
+$ git merge fixes/fixes
+Already up to date.
+Merging kbuild-current/fixes (36a21d51725a Linux 5.14-rc5)
+$ git merge kbuild-current/fixes
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210813
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=889c05cc5834a1eef2dbe1e639cfd7a81c4f4c6d

### Commit Message
```
[PATCH] block: ensure the bdi is freed after inode_detach_wb

inode_detach_wb references the "main" bdi of the inode.  With the
recent change to move the bdi from the request_queue to the gendisk
this causes a guaranteed use after free when using certain cgroup
configurations.  The big itself is older through as any non-default
inode reference (e.g. an open file descriptor) could have injected
this use after free even before that.

Fixes: 52ebea749aae ("writeback: make backing_dev_info host cgroup-specific bdi_writebacks")
Reported-by: Qian Cai <quic_qiancai@quicinc.com>
Reported-by: syzbot <syzbot+1fb38bb7d3ce0fa3e1c4@syzkaller.appspotmail.com>
Signed-off-by: Christoph Hellwig <hch@lst.de>
Link: https://lore.kernel.org/r/20210816122614.601358-3-hch@lst.de
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/genhd.c  | 1 -
 fs/block_dev.c | 7 ++++---
 2 files changed, 4 insertions(+), 4 deletions(-)
```

### File: `block/genhd.c`

**Changed lines:**
```diff
-	bdi_put(disk->bdi);
```

### File: `fs/block_dev.c`

**Changed lines:**
```diff
-	if (!bdev_is_partition(bdev))
+	if (!bdev_is_partition(bdev)) {
+		if (bdev->bd_disk && bdev->bd_disk->bdi)
+			bdi_put(bdev->bd_disk->bdi);
+	}
-	/* Detach inode from wb early as bdi_put() may free bdi->wb */
-	inode_detach_wb(inode);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=86f0a011e548774fd8eb952f67bfeb19f3174dd0

### Commit Message
```
[PATCH] s390/dasd: remove dasd_fba_probe() wrapper

commit e03c5941f904 ("s390/dasd: Remove unused parameter from
dasd_generic_probe()") allows us to wire the generic callback up
directly, avoiding the additional level of indirection.

While at it also remove the forward declaration for the dasd_fba_driver
struct, it's no longer needed.

Signed-off-by: Julian Wiedmann <jwi@linux.ibm.com>
Reviewed-by: Jan Hoeppner <hoeppner@linux.ibm.com>
Signed-off-by: Stefan Haberland <sth@linux.ibm.com>
Link: https://lore.kernel.org/r/20210316094513.2601218-2-sth@linux.ibm.com
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 drivers/s390/block/dasd_fba.c | 9 +--------
 1 file changed, 1 insertion(+), 8 deletions(-)
```

### File: `drivers/s390/block/dasd_fba.c`

**Changed lines:**
```diff
-static struct ccw_driver dasd_fba_driver; /* see below */
-static int
-dasd_fba_probe(struct ccw_device *cdev)
-{
-	return dasd_generic_probe(cdev);
-}
-
-	.probe       = dasd_fba_probe,
+	.probe       = dasd_generic_probe,
```
