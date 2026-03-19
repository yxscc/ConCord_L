# Patch Context: SYZBOT-b8639c8dcb5ec448

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cddae808aeb77e5c29d22a8e0dfbdaed413f9e04

### Commit Message
```
[PATCH] block: pass a hd_struct to delete_partition

All callers have the hd_struct at hand, so pass it instead of performing
another lookup.

Signed-off-by: Christoph Hellwig <hch@lst.de>
Reviewed-by: Johannes Thumshirn <johannes.thumshirn@wdc.com>
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/blk.h             |  2 +-
 block/genhd.c           |  2 +-
 block/partitions/core.c | 22 ++++++++--------------
 3 files changed, 10 insertions(+), 16 deletions(-)
```

### File: `block/blk.h`

**Changed lines:**
```diff
-void delete_partition(struct gendisk *disk, int partno);
+void delete_partition(struct gendisk *disk, struct hd_struct *part);
```

### File: `block/genhd.c`

**Changed lines:**
```diff
-		delete_partition(disk, part->partno);
+		delete_partition(disk, part);
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
-void delete_partition(struct gendisk *disk, int partno)
+void delete_partition(struct gendisk *disk, struct hd_struct *part)
-	struct hd_struct *part;
-
-	if (partno >= ptbl->len)
-		return;
-	part = rcu_dereference_protected(ptbl->part[partno], 1);
-	if (!part)
-		return;
-
-	rcu_assign_pointer(ptbl->part[partno], NULL);
+	rcu_assign_pointer(ptbl->part[part->partno], NULL);
+	ret = -ENOMEM;
-	disk_put_part(part);
-		return -ENOMEM;
+		goto out_put_part;
-	delete_partition(bdev->bd_disk, partno);
+	delete_partition(bdev->bd_disk, part);
+out_put_part:
+	disk_put_part(part);
-		delete_partition(disk, part->partno);
+		delete_partition(disk, part);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=7a6956579ce6950890ea706f6fcf7874a7981f50

### Commit Message
```
[PATCH] Add linux-next specific files for 20200903

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  329 ++
 Next/Trees        |  331 ++
 Next/merge.log    | 8011 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 8672 insertions(+)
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
+origin		fc3abb53250a90ba2150eebd182137c136f4d25a
+fixes		9123e3a74ec7b934a4a099e98af6a61c2f80bbf5
+kbuild-current	844cbb93dd929d61541862123065f319c792bd06
+arc-current	26907eb605fbc3ba9dbf888f21d9d8d04471271d
+arm-current	5c6360ee4a0e7f62de34341ad5d3c936f49b391d
+arm64-fixes	e0328feda79d9681b3e3245e6e180295550c8ee9
+arm-soc-fixes	9c8b0a9c37b757ae06f382668d5a80eae4921339
+uniphier-fixes	48778464bb7d346b47157d21ffde2af6b2d39110
+drivers-memory-fixes	7ff3a2a626f7161c94fb58a0058dbdaedaa9d166
+m68k-current	382f429bb559fe991b1ece2e5e58c812e28b3ad8
+powerpc-fixes	fc1f178cdb31783ff37296ecae817a1045a1a513
+s390-fixes	5c60ed283e1d87e161441bb273541a948ee96f6a
+sparc		0a95a6d1a4cd6e10e70f8a6c93dc2ecd02e7d6ab
+fscrypt-current	2b4eae95c7361e0a147b838715c8baa1380a428f
+net		1996cf46e4673a25ef2478eb266714f409a98221
+bpf		1eb832ac2dee8a350f3fcd5544886f07a3ef8869
+ipsec		45a36a18d01907710bad5258d81f76c18882ad88
+netfilter	6b6382a857d824c0866056d5736bbcb597a922ed
+ipvs		7c7ab580db49cc7befe5f4b91bb1920cd6b07575
+wireless-drivers	4afc850e2e9e781976fb2c7852ce7bac374af938
+mac80211		c8146fe292a726d71e302719df90b53e2f84f7a5
+rdma-fixes	097a9d23b7250355b182c5fd47dd4c55b22b1c33
+sound-current	b79de57b4378a93115307be6962d05b099eb0f37
+sound-asoc-fixes	7a1852b617739e6bf78e589e271acf6e4b2f8599
+regmap-fixes	f75aef392f869018f78cfedf3c320a6b3fcfda6b
+regulator-fixes	4d59222e60d30464b8c7763349e4e062cca9004a
+spi-fixes	3ffc1e24ed590488436e6c66bd7054e33d2ea1e6
+pci-current	7c2308f79fc81ba0bf24ccd2429fb483a91bcd51
+driver-core.current	40b8b826a6998639dd1c26f0e127f18371e1058d
+tty.current	f75aef392f869018f78cfedf3c320a6b3fcfda6b
+usb.current	6b6c71e897e2bfa6acf8583daf80970cb0a9f87e
+usb-gadget-fixes	bc9a2e226ea95e1699f7590845554de095308b75
+usb-serial-fixes	2bb70f0a4b238323e4e2f392fc3ddeb5b7208c9e
+usb-chipidea-fixes	2d79b3360dcc0a842398e2231d5cffb2c5d60cac
+phy		ad7a7acaedcf45071c822b6c983f9c1e084041c9
+staging.current	a139ffa40f0c24b753838b8ef3dcf6ad10eb7854
+char-misc.current	c626c5fb7fe48729283e8e84dc55d0465b7c4924
+soundwire-fixes	f8d0168e035f6359275efcfd1ad014c80e5adaa9
+thunderbolt-fixes	813050e0a9b871ac575abfd3d321f74916df609d
+input-current	9e8238020c5beba64e7ffafbb7ea0fb02fe68270
+crypto-current	c195d66a8a75c60515819b101975f38b7ec6577f
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	aae7a75a821a793ed6b8ad502a5890fb8e8f172d
+kselftest-fixes	5c1e4f7e9e49b6925b1fb5c507d2c614f3edb292
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	6d6018fc30bee67290dbed2fa51123f7c6f3d691
+backlight-fixes	219d54332a09e8d8741c1e1982f5eae56099de85
+mtd-fixes	f7e6b19bc76471ba03725fe58e0c218a3d6266c3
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
+uniphier-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-uniphier.git#fixes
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#ci-for-usb-stable
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+ide		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/ide.git#master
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
+Thu, 03 Sep 2020 08:17:28 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at b765a32a2e91 Merge tag 'scsi-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/jejb/scsi
+Merging origin/master (fc3abb53250a Merge branch 'for-linus' of git://git.kernel.org/pub/scm/linux/kernel/git/hid/hid)
+$ git merge origin/master
+Updating b765a32a2e91..fc3abb53250a
+Fast-forward
+ MAINTAINERS                                       |   8 +-
+ drivers/hid/hid-core.c                            |  15 ++-
+ drivers/hid/hid-elan.c                            |   2 +
+ drivers/hid/hid-ids.h                             |   3 +
+ drivers/hid/hid-input.c                           |   4 +
+ drivers/hid/hid-microsoft.c                       |   2 +
+ drivers/hid/hid-multitouch.c                      |   2 +
+ drivers/hid/hid-quirks.c                          |   2 +
+ drivers/md/dm-cache-metadata.c                    |   8 +-
+ drivers/md/dm-crypt.c                             |   4 +-
+ drivers/md/dm-integrity.c                         |  12 +++
+ drivers/md/dm-mpath.c                             |  22 ++--
+ drivers/md/dm-thin-metadata.c                     |  10 +-
+ drivers/md/dm-writecache.c                        |  12 ++-
+ drivers/md/persistent-data/dm-block-manager.c     |  14 +--
+ fs/btrfs/block-group.c                            |   4 +-
+ fs/btrfs/ctree.c                                  |   6 +-
+ fs/btrfs/extent-tree.c                            |   2 +-
+ fs/btrfs/extent_io.c                              |   8 +-
+ fs/btrfs/extent_io.h                              |   6 +-
+ fs/btrfs/free-space-tree.c                        |   4 +
+ fs/btrfs/ioctl.c                                  |  27 +++--
+ fs/btrfs/scrub.c                                  | 122 +++++++++++++---------
+ fs/btrfs/tree-checker.c                           |   2 +-
+ fs/btrfs/volumes.c                                |   3 +-
+ fs/eventpoll.c                                    |   6 +-
+ fs/xfs/libxfs/xfs_attr_leaf.c                     |   8 +-
+ fs/xfs/libxfs/xfs_ialloc.c                        |   4 +-
+ fs/xfs/libxfs/xfs_trans_space.h                   |   2 +-
+ fs/xfs/xfs_bmap_util.c                            |   2 +-
+ include/linux/hid.h                               |  42 +++++---
+ tools/include/uapi/linux/perf_event.h             |   2 +-
+ tools/perf/builtin-record.c                       |   2 +-
+ tools/perf/builtin-report.c                       |   3 +
+ tools/perf/builtin-sched.c                        |   6 +-
+ tools/perf/builtin-top.c                          |   2 +
+ tools/perf/tests/bpf.c                            |   2 +-
+ tools/perf/tests/parse-events.c                   |   4 +-
+ tools/perf/tests/parse-metric.c                   |   3 +
+ tools/perf/ui/browsers/hists.c                    |   3 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20200903
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dd9fb9bb3340c791a2be106fdc895db75f177343

### Commit Message
```
[PATCH 1/5] auxdisplay: Replace HTTP links with HTTPS ones

Rationale:
Reduces attack surface on kernel devs opening the links for MITM
as HTTPS traffic is much harder to manipulate.

Deterministic algorithm:
For each file:
  If not .svg:
    For each line:
      If doesn't contain `\bxmlns\b`:
        For each link, `\bhttp://[^# \t\r\n]*(?:\w|/)`:
	  If neither `\bgnu\.org/license`, nor `\bmozilla\.org/MPL\b`:
            If both the HTTP and HTTPS versions
            return 200 OK and serve the same content:
              Replace HTTP with HTTPS.

Signed-off-by: Alexander A. Klimov <grandmaster@al2klimov.de>
Signed-off-by: Miguel Ojeda <miguel.ojeda.sandonis@gmail.com>
---
 drivers/auxdisplay/arm-charlcd.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `drivers/auxdisplay/arm-charlcd.c`

**Changed lines:**
```diff
- * http://en.wikipedia.org/wiki/HD44780_Character_LCD
+ * https://en.wikipedia.org/wiki/HD44780_Character_LCD
```

### File: `include/linux/compiler_attributes.h`

**Changed lines:**
```diff
- *
- * sparse does not support __has_attribute (yet) and defines __GNUC_MINOR__
- * depending on the compiler used to build it; however, these attributes have
- * no semantic effects for sparse, so it does not matter. Also note that,
- * in order to avoid sparse's warnings, even the unsupported ones must be
- * defined to 0.
```

### File: `include/linux/compiler_attributes.h`

**Changed lines:**
```diff
- * In the meantime, to support 4.6 <= gcc < 5, we implement __has_attribute
+ * In the meantime, to support gcc < 5, we implement __has_attribute
```

### File: `include/linux/compiler_types.h`

**Changed lines:**
```diff
-extern void __chk_user_ptr(const volatile void __user *);
-extern void __chk_io_ptr(const volatile void __iomem *);
+static inline void __chk_user_ptr(const volatile void __user *ptr) { }
+static inline void __chk_io_ptr(const volatile void __iomem *ptr) { }
```

### File: `.clang-format`

**Changed lines:**
```diff
+  - 'do_for_each_ftrace_op'
+  - 'for_each_aggr_pgid'
+  - 'for_each_nonreserved_multicast_dest_pgid'
+  - 'for_each_physmem_range'
+  - 'for_each_requested_gpio'
+  - 'for_each_requested_gpio_in_range'
+  - 'for_each_sgtable_dma_page'
+  - 'for_each_sgtable_dma_sg'
+  - 'for_each_sgtable_page'
+  - 'for_each_sgtable_sg'
+  - 'for_each_unicast_dest_pgid'
+  - 'while_for_each_ftrace_op'
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=08fc1ab6d748ab1a690fd483f41e2938984ce353

### Commit Message
```
[PATCH] block: fix locking in bdev_del_partition

We need to hold the whole device bd_mutex to protect against
other thread concurrently deleting out partition before we get
to it, and thus causing a use after free.

Fixes: cddae808aeb7 ("block: pass a hd_struct to delete_partition")
Reported-by: syzbot+6448f3c229bc52b82f69@syzkaller.appspotmail.com
Signed-off-by: Christoph Hellwig <hch@lst.de>
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/partitions/core.c | 27 +++++++++++++--------------
 1 file changed, 13 insertions(+), 14 deletions(-)
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
-	struct hd_struct *part;
-	int ret = 0;
-
-	part = disk_get_part(bdev->bd_disk, partno);
-	if (!part)
-		return -ENXIO;
+	struct hd_struct *part = NULL;
+	int ret;
-	ret = -ENOMEM;
-	bdevp = bdget(part_devt(part));
+	bdevp = bdget_disk(bdev->bd_disk, partno);
-		goto out_put_part;
+		return -ENOMEM;
+	mutex_lock_nested(&bdev->bd_mutex, 1);
+
+	ret = -ENXIO;
+	part = disk_get_part(bdev->bd_disk, partno);
+	if (!part)
+		goto out_unlock;
-	mutex_lock_nested(&bdev->bd_mutex, 1);
-	mutex_unlock(&bdev->bd_mutex);
-
+	mutex_unlock(&bdev->bd_mutex);
-out_put_part:
-	disk_put_part(part);
+	if (part)
+		disk_put_part(part);
```
