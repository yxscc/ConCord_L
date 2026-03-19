# Patch Context: SYZBOT-4cb1e27475bf90a9

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6e47a3cc68fc525428297a00524833361ebbb0e9

### Commit Message
```
[PATCH] ext4: get rid of super block and sbi from handle_mount_ops()

At the parsing phase of mount in the new mount api sb will not be
available. We've already removed some uses of sb and sbi, but now we
need to get rid of the rest of it.

Use ext4_fs_context to store all of the configuration specification so
that it can be later applied to the super block and sbi.

Signed-off-by: Lukas Czerner <lczerner@redhat.com>
Reviewed-by: Carlos Maiolino <cmaiolino@redhat.com>
Link: https://lore.kernel.org/r/20211027141857.33657-9-lczerner@redhat.com
Signed-off-by: Theodore Ts'o <tytso@mit.edu>
---
 fs/ext4/super.c | 541 ++++++++++++++++++++++++++++++++----------------
 1 file changed, 368 insertions(+), 173 deletions(-)
```

### File: `fs/ext4/super.c`

**Changed lines:**
```diff
-static void ext4_apply_quota_options(struct fs_context *fc,
-				     struct super_block *sb);
+static int ext4_apply_options(struct fs_context *fc, struct super_block *sb);
-static int ext4_set_test_dummy_encryption(struct super_block *sb,
-					  struct fs_parameter *param,
-					  bool is_remount)
+static int ext4_set_test_dummy_encryption(struct super_block *sb, char *arg)
-	/*
-	 * This mount option is just for testing, and it's not worthwhile to
-	 * implement the extra complexity (e.g. RCU protection) that would be
-	 * needed to allow it to be set or changed during remount.  We do allow
-	 * it to be specified during remount, but only if there is no change.
-	 */
-	if (is_remount && !sbi->s_dummy_enc_policy.policy) {
-		ext4_msg(sb, KERN_WARNING,
-			 "Can't set test_dummy_encryption on remount");
-		return -1;
-	}
-	err = fscrypt_set_test_dummy_encryption(sb, param->string,
+	err = fscrypt_set_test_dummy_encryption(sb, arg,
-		if (err == -EEXIST)
-			ext4_msg(sb, KERN_WARNING,
-				 "Can't change test_dummy_encryption on remount");
-		else if (err == -EINVAL)
-			ext4_msg(sb, KERN_WARNING,
-				 "Value of option \"%s\" is unrecognized",
-				 param->key);
-		else
-			ext4_msg(sb, KERN_WARNING,
-				 "Error processing option \"%s\" [%d]",
-				 param->key, err);
-		return -1;
+		ext4_msg(sb, KERN_WARNING,
+			 "Error while setting test dummy encryption [%d]", err);
+		return err;
-#else
-	ext4_msg(sb, KERN_WARNING,
-		 "Test dummy encryption mount option ignored");
-	return 1;
+	return 0;
+#define EXT4_SPEC_JQUOTA			(1 <<  0)
+#define EXT4_SPEC_JQFMT				(1 <<  1)
+#define EXT4_SPEC_DATAJ				(1 <<  2)
+#define EXT4_SPEC_SB_BLOCK			(1 <<  3)
+#define EXT4_SPEC_JOURNAL_DEV			(1 <<  4)
+#define EXT4_SPEC_JOURNAL_IOPRIO		(1 <<  5)
+#define EXT4_SPEC_DUMMY_ENCRYPTION		(1 <<  6)
+#define EXT4_SPEC_s_want_extra_isize		(1 <<  7)
+#define EXT4_SPEC_s_max_batch_time		(1 <<  8)
+#define EXT4_SPEC_s_min_batch_time		(1 <<  9)
... (truncated)
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=2e0046650f0f192a84a1793f0dc2f0991ed9a3e4

### Commit Message
```
[PATCH] Add linux-next specific files for 20210630

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   331 +
 Next/Trees        |   333 +
 Next/merge.log    | 15267 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 15932 insertions(+)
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
+origin		349a2d52ffe59b7a0c5876fa7ee9f3eaf188b830
+fixes		614124bea77e452aa6df7a8714e8bc820b489922
+kbuild-current	c4681547bcce777daf576925a966ffa824edd09d
+arc-current	13311e74253fe64329390df80bed3f07314ddd61
+arm-current	dad7b9896a5dbac5da8275d5a6147c65c81fb5f2
+arm64-fixes	e69012400b0cb42b2070748322cb72f9effec00f
+arm-soc-fixes	048c958f12a223f154987ade94a702cc25fa0485
+drivers-memory-fixes	6efb943b8616ec53a5e444193dccf1af9ad627b5
+m68k-current	c1367ee016e3550745315fb9a2dd1e4ce02cdcf6
+powerpc-fixes	60b7ed54a41b550d50caf7f2418db4a7e75b5bdc
+s390-fixes	62fb9874f5da54fdb243003b386128037319b219
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		a118ff661889ecee3ca90f8125bad8fb5bbc07d5
+bpf		d6765985a42a660f078896d5c5b27f97c580a490
+ipsec		a118ff661889ecee3ca90f8125bad8fb5bbc07d5
+netfilter	a118ff661889ecee3ca90f8125bad8fb5bbc07d5
+ipvs		f4cdcae03f9cfbfd6a74b8d785c92a6b48fd833e
+wireless-drivers	1f9482aa8d412b4ba06ce6ab8e333fb8ca29a06e
+mac80211		f4b29d2ee903f15b5e3f9bbb485079b2a7fe6616
+rdma-fixes	13311e74253fe64329390df80bed3f07314ddd61
+sound-current	5c6d4f97267f02f47acea8a652265348ec12de51
+sound-asoc-fixes	666dbf787983b111634e2006595a66dafc75f8b5
+regmap-fixes	614124bea77e452aa6df7a8714e8bc820b489922
+regulator-fixes	5bbfe80ad966ecec3fa3a7212cc771b6cc060ab1
+spi-fixes	edf978a5a17dc9e38625b33821dc71f10c46f694
+pci-current	6efb943b8616ec53a5e444193dccf1af9ad627b5
+driver-core.current	009c9aa5be652675a06d5211e1640e02bbb1c33d
+tty.current	009c9aa5be652675a06d5211e1640e02bbb1c33d
+usb.current	13311e74253fe64329390df80bed3f07314ddd61
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	009c9aa5be652675a06d5211e1640e02bbb1c33d
+usb-chipidea-fixes	c6d580d96f140596d69220f60ce0cfbea4ee5c0f
+phy		d1ce245fe409241ed6168c835a5b55ef52bdb6a9
+staging.current	009c9aa5be652675a06d5211e1640e02bbb1c33d
+iio-fixes	e9de1ecadeab5fbffd873b9110e969c869554a56
+char-misc.current	009c9aa5be652675a06d5211e1640e02bbb1c33d
+soundwire-fixes	da096fbccd52803db3edd9dd0c5ae4079d31c456
+thunderbolt-fixes	13311e74253fe64329390df80bed3f07314ddd61
+input-current	45a4b68354ffccbc9ca71027bd34754ca24f5183
+crypto-current	66192b2e3fd8ab97ed518d6c0240e26655a20b4b
+vfio-fixes	dc51ff91cf2d1e9a2d941da483602f71d4a51472
+kselftest-fixes	d07f6ca923ea0927a1024dfccafc5b53b61cfecc
+modules-fixes	055f23b74b20f2824ce33047b4cf2e2aa856bf3b
+dmaengine-fixes	9041575348b21ade1fb74d790f1aac85d68198c7
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	562b4e91d3b221f737f84ff78ee7d348c8a6891f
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
+Wed, 30 Jun 2021 08:15:47 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  67% (7545/11130)
+HEAD is now at 9840cfcb97fc Merge tag 'arm64-upstream' of git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux
+Merging origin/master (349a2d52ffe5 Merge tag 'devprop-5.14-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge origin/master
+Updating 9840cfcb97fc..349a2d52ffe5
+Fast-forward
+ Documentation/ABI/obsolete/sysfs-cpuidle           |    2 +-
+ Documentation/ABI/removed/sysfs-kernel-uids        |    2 +-
+ Documentation/ABI/stable/sysfs-bus-vmbus           |    2 +-
+ Documentation/ABI/stable/sysfs-bus-xen-backend     |    2 +-
+ Documentation/ABI/stable/sysfs-devices-system-cpu  |   83 +
+ Documentation/ABI/stable/sysfs-driver-dma-idxd     |    2 +-
+ Documentation/ABI/stable/sysfs-driver-mlxreg-io    |    4 +-
+ Documentation/ABI/testing/configfs-iio             |    2 +-
+ Documentation/ABI/testing/configfs-most            |    8 +-
+ Documentation/ABI/testing/configfs-usb-gadget      |    2 +-
+ Documentation/ABI/testing/configfs-usb-gadget-uvc  |    4 +-
+ Documentation/ABI/testing/debugfs-driver-genwqe    |    2 +-
+ .../ABI/testing/debugfs-driver-habanalabs          |    2 +-
+ Documentation/ABI/testing/evm                      |   36 +-
+ Documentation/ABI/testing/sysfs-bus-fsi            |    2 +-
+ Documentation/ABI/testing/sysfs-bus-iio            |    6 +-
+ Documentation/ABI/testing/sysfs-bus-pci            |    4 +-
+ Documentation/ABI/testing/sysfs-class-backlight    |  100 +
+ .../ABI/testing/sysfs-class-backlight-adp5520      |   31 -
+ .../ABI/testing/sysfs-class-backlight-adp8860      |   37 -
+ .../testing/sysfs-class-backlight-driver-adp8870   |   32 -
+ .../ABI/testing/sysfs-class-led-driver-el15203000  |    9 -
+ .../ABI/testing/sysfs-class-led-trigger-pattern    |    3 +
+ Documentation/ABI/testing/sysfs-devices-system-cpu |   10 +-
+ Documentation/ABI/testing/sysfs-driver-ufs         |    4 +-
+ Documentation/ABI/testing/sysfs-fs-f2fs            |    2 +-
+ .../ABI/testing/sysfs-kernel-iommu_groups          |   12 +-
+ Documentation/Makefile                             |    2 +-
+ Documentation/PCI/acpi-info.rst                    |   18 +-
+ Documentation/PCI/endpoint/pci-endpoint-cfs.rst    |    2 +-
+ Documentation/PCI/pci.rst                          |    6 +-
+ Documentation/admin-guide/cputopology.rst          |   85 +-
+ Documentation/admin-guide/ext4.rst                 |    2 +-
+ .../special-register-buffer-data-sampling.rst      |    3 +-
+ Documentation/admin-guide/kdump/kdump.rst          |  170 +-
+ Documentation/admin-guide/kernel-parameters.txt    |   27 +-
+ Documentation/admin-guide/media/bt8xx.rst          |   15 +-
+ Documentation/admin-guide/media/bttv.rst           |   21 +-
+ Documentation/admin-guide/media/index.rst          |   12 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210630
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8ad8187c3b536ee2b10502a8340c014204a1af0

### Commit Message
```
[PATCH] fs/pipe: allow sendfile() to pipe again

After commit 36e2c7421f02 ("fs: don't allow splice read/write
without explicit ops") sendfile() could no longer send data
from a real file to a pipe, breaking for example certain cgit
setups (e.g. when running behind fcgiwrap), because in this
case cgit will try to do exactly this: sendfile() to a pipe.

Fix this by using iter_file_splice_write for the splice_write
method of pipes, as suggested by Christoph.

Cc: stable@vger.kernel.org
Fixes: 36e2c7421f02 ("fs: don't allow splice read/write without explicit ops")
Suggested-by: Christoph Hellwig <hch@lst.de>
Reviewed-by: Christoph Hellwig <hch@lst.de>
Tested-by: Johannes Berg <johannes@sipsolutions.net>
Signed-off-by: Johannes Berg <johannes@sipsolutions.net>
Signed-off-by: Linus Torvalds <torvalds@linux-foundation.org>
---
 fs/pipe.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `fs/pipe.c`

**Changed lines:**
```diff
+	.splice_write	= iter_file_splice_write,
```
