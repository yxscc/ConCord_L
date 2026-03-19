# Patch Context: SYZBOT-46073c22edd7f242

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=800552ceecc749aa4e87c95291be232c80bd1e56

### Commit Message
```
[PATCH] udf: Fix spelling in EXT_NEXT_EXTENT_ALLOCDESCS
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Change EXT_NEXT_EXTENT_ALLOCDECS to proper spelling
EXT_NEXT_EXTENT_ALLOCDESCS.

Link: https://lore.kernel.org/r/20200107212904.30471-1-pali.rohar@gmail.com
Signed-off-by: Pali Rohár <pali.rohar@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/ecma_167.h | 2 +-
 fs/udf/inode.c    | 6 +++---
 fs/udf/truncate.c | 2 +-
 3 files changed, 5 insertions(+), 5 deletions(-)
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
-#define EXT_NEXT_EXTENT_ALLOCDECS	0xC0000000
+#define EXT_NEXT_EXTENT_ALLOCDESCS	0xC0000000
```

### File: `fs/udf/inode.c`

**Changed lines:**
```diff
-			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDECS, 0);
+			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDESCS, 0);
-			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDECS, 0);
+			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDESCS, 0);
-	       (EXT_NEXT_EXTENT_ALLOCDECS >> 30)) {
+	       (EXT_NEXT_EXTENT_ALLOCDESCS >> 30)) {
```

### File: `fs/udf/truncate.c`

**Changed lines:**
```diff
-		if (etype == (EXT_NEXT_EXTENT_ALLOCDECS >> 30)) {
+		if (etype == (EXT_NEXT_EXTENT_ALLOCDESCS >> 30)) {
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=a47fc304d2b678db1a5d760a7d644dac9b067752

### Commit Message
```
[PATCH] Add linux-next specific files for 20230831

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   367 ++
 Next/Trees        |   369 ++
 Next/merge.log    | 13291 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14028 insertions(+)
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
+origin		4fb0dacb78c6a041bbd38ddd998df806af5c2c69
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	d7257f1886f26c7ce2b81481beac228bc8881e6e
+kbuild-current	6ccbd7fd474674654019a20177c943359469103a
+arc-current	c40cad3b0aa47d6d0995637178fb6607ac3d45c1
+arm-current	6995e2de6891c724bfeb2db33d7b87775f913ad1
+arm64-fixes	2f43f549cd0b3164ea0345e59aa3958c0d243383
+arm-soc-fixes	3c78dbf251350fdf3a9dab3b9c3391fb89df208d
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	faafd6ca7e6e7100d21d3f43ec17674f36c9f843
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	eb1e6ccdcf785e633863c5c7cec32d6c1e7b09dd
+powerpc-fixes	4f3175979e62de3b929bfa54a0db4b87d36257a7
+s390-fixes	e5b7ca09e9aa4d483ab84c5f2ba88f0cc7c66540
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		e4da8c78973c1e307c0431e0b99a969ffb8aa3f1
+bpf		7d35eb1a184a3f0759ad9e9cde4669b5c55b2063
+ipsec		f3ec2b5d879ef5bbcb24678914641343cb6399a2
+netfilter	931abcdcad1024df0cdcd9d7d114c4d3a28bc09c
+ipvs		931abcdcad1024df0cdcd9d7d114c4d3a28bc09c
+wireless	bd6c11bc43c496cddfc6cf603b5d45365606dbd5
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+sound-current	358040e3807754944dbddf948a23c6d914297ed7
+sound-asoc-fixes	9ff9bd9ce7f3dfabd5e0e85c3f770f4858037fea
+regmap-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+regulator-fixes	35d0d2350d774fecf596cfb2fb050559fe5e1850
+spi-fixes	1690a28dff8b9598d1938e2f0d7dc771bd3f60a7
+pci-current	cc22522fd55e257c86d340ae9aedc122e705a435
+driver-core.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+tty.current	b320441c04c9bea76cbee1196ae55c20288fd7a6
+usb.current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+usb-serial-fixes	706a741595047797872e669b3101429ab8d378ef
+phy		52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+staging.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+iio-fixes	34477b2d710ad203eb67103806970b2c21e718ec
+counter-current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+char-misc.current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+soundwire-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+thunderbolt-fixes	706a741595047797872e669b3101429ab8d378ef
+input-current	eb09074bdb05ffd6bfe77f8b4a41b76ef78c997b
+crypto-current	ba22e81872c1232ea4ba421251d8109a5ed68c52
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	569f8b501b177f21121d483a96491716ab8905f4
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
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
+Thu, 31 Aug 2023 08:29:23 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  58% (5781/9809)
+HEAD is now at b96a3e9142fd Merge tag 'mm-stable-2023-08-28-18-26' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm
+Merging origin/master (4fb0dacb78c6 Merge tag 'sound-6.6-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating b96a3e9142fd..4fb0dacb78c6
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/ima_policy               |    6 +-
+ Documentation/ABI/testing/sysfs-devices-memory     |    8 +
+ Documentation/ABI/testing/sysfs-devices-system-cpu |    8 +
+ Documentation/admin-guide/kernel-parameters.txt    |   13 +-
+ Documentation/admin-guide/mm/memory-hotplug.rst    |    8 +
+ Documentation/core-api/cpu_hotplug.rst             |   18 +
+ Documentation/core-api/kernel-api.rst              |    6 +-
+ .../bindings/clock/qcom,dispcc-sm6125.yaml         |   24 +-
+ .../bindings/display/bridge/toshiba,tc358767.yaml  |    3 +
+ .../bindings/display/msm/dp-controller.yaml        |    1 +
+ .../bindings/display/msm/dsi-controller-main.yaml  |    6 +
+ .../bindings/display/msm/dsi-phy-14nm.yaml         |   11 +
+ .../devicetree/bindings/display/msm/gpu.yaml       |    6 +
+ .../bindings/display/msm/mdss-common.yaml          |    6 +
+ .../bindings/display/msm/qcom,sc7180-dpu.yaml      |    5 +-
+ .../bindings/display/msm/qcom,sm6125-mdss.yaml     |  213 ++
+ .../bindings/display/msm/qcom,sm6350-mdss.yaml     |    7 -
+ .../bindings/display/msm/qcom,sm6375-mdss.yaml     |    7 -
+ .../bindings/display/msm/qcom,sm8350-mdss.yaml     |    6 +
+ .../bindings/display/msm/qcom,sm8450-mdss.yaml     |    8 +
+ .../bindings/display/msm/qcom,sm8550-mdss.yaml     |    8 +
+ .../bindings/display/panel/ilitek,ili9881c.yaml    |    1 +
+ .../bindings/display/panel/panel-lvds.yaml         |    6 +
+ .../bindings/display/panel/panel-simple.yaml       |    6 +-
+ .../bindings/display/panel/sitronix,st7789v.yaml   |   13 +-
+ .../display/panel/startek,kd070fhfid015.yaml       |   69 +
+ .../bindings/display/panel/visionox,r66451.yaml    |   59 +
+ .../bindings/display/solomon,ssd1307fb.yaml        |   28 +-
+ .../bindings/display/ti/ti,am65x-dss.yaml          |   18 +-
+ .../devicetree/bindings/input/elan,ekth6915.yaml   |    5 +
+ .../devicetree/bindings/input/goodix,gt7375p.yaml  |    5 +
+ .../devicetree/bindings/input/hid-over-i2c.yaml    |    2 +
+ .../bindings/input/touchscreen/touchscreen.yaml    |    7 +
+ .../bindings/sound/amlogic,axg-sound-card.yaml     |   15 +-
+ .../bindings/sound/amlogic,gx-sound-card.yaml      |   17 +-
+ .../devicetree/bindings/sound/audio-iio-aux.yaml   |   64 +
+ .../devicetree/bindings/sound/awinic,aw88395.yaml  |    4 +-
+ .../devicetree/bindings/sound/fsl,rpmsg.yaml       |   18 +-
+ .../bindings/sound/google,sc7180-trogdor.yaml      |   17 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230831
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6f861765464f43a71462d52026fbddfc858239a5

### Commit Message
```
[PATCH] fs: Block writes to mounted block devices

Ask block layer to block writes to block devices mounted by filesystems.

Signed-off-by: Jan Kara <jack@suse.cz>
Link: https://lore.kernel.org/r/20231101174325.10596-5-jack@suse.cz
Reviewed-by: Christian Brauner <brauner@kernel.org>
Reviewed-by: Jens Axboe <axboe@kernel.dk>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 include/linux/blkdev.h | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `include/linux/blkdev.h`

**Changed lines:**
```diff
-	(BLK_OPEN_READ | (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
+	(BLK_OPEN_READ | BLK_OPEN_RESTRICT_WRITES | \
+	 (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=49be68c4931d9f0f171e5f01a574fc40205db2b5

### Commit Message
```
[PATCH] udf: Fix meaning of ENTITYID_FLAGS_* macros to be really
 bitwise-or flags
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Currently ENTITYID_FLAGS_* macros definitions are written as hex numbers
but their meaning is not bitwise-or flags. But rather bit position. This is
unusual and could be misleading. So change meaning of ENTITYID_FLAGS_*
macros definitions to be really bitwise-or flags.

Link: https://lore.kernel.org/r/20200112221353.29711-1-pali.rohar@gmail.com
Signed-off-by: Pali Rohár <pali.rohar@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/ecma_167.h | 4 ++--
 fs/udf/super.c    | 2 +-
 2 files changed, 3 insertions(+), 3 deletions(-)
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
-#define ENTITYID_FLAGS_DIRTY		0x00
-#define ENTITYID_FLAGS_PROTECTED	0x01
+#define ENTITYID_FLAGS_DIRTY		0x01
+#define ENTITYID_FLAGS_PROTECTED	0x02
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	if (ident->flags & (1 << ENTITYID_FLAGS_DIRTY)) {
+	if (ident->flags & ENTITYID_FLAGS_DIRTY) {
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=a4a8b99ec819ca60b49dc582a4287ef03411f117

### Commit Message
```
[PATCH] udf: Fix free space reporting for metadata and virtual
 partitions
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Free space on filesystems with metadata or virtual partition maps
currently gets misreported. This is because these partitions are just
remapped onto underlying real partitions from which keep track of free
blocks. Take this remapping into account when counting free blocks as
well.

Reviewed-by: Pali Rohár <pali.rohar@gmail.com>
Reported-by: Pali Rohár <pali.rohar@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/super.c | 22 +++++++++++++++++-----
 1 file changed, 17 insertions(+), 5 deletions(-)
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	struct udf_sb_info *sbi;
+	struct udf_sb_info *sbi = UDF_SB(sb);
+	unsigned int part = sbi->s_partition;
+	int ptype = sbi->s_partmaps[part].s_partition_type;
+
+	if (ptype == UDF_METADATA_MAP25) {
+		part = sbi->s_partmaps[part].s_type_specific.s_metadata.
+							s_phys_partition_ref;
+	} else if (ptype == UDF_VIRTUAL_MAP15 || ptype == UDF_VIRTUAL_MAP20) {
+		/*
+		 * Filesystems with VAT are append-only and we cannot write to
+ 		 * them. Let's just report 0 here.
+		 */
+		return 0;
+	}
-	sbi = UDF_SB(sb);
-		if (le32_to_cpu(lvid->numOfPartitions) > sbi->s_partition) {
+		if (le32_to_cpu(lvid->numOfPartitions) > part) {
-					lvid->freeSpaceTable[sbi->s_partition]);
+					lvid->freeSpaceTable[part]);
-	map = &sbi->s_partmaps[sbi->s_partition];
+	map = &sbi->s_partmaps[part];
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=5474ca7da6f34fa95e82edc747d5faa19cbdfb5c

### Commit Message
```
[PATCH] reiserfs: Fix memory leak of journal device string

When a filesystem is mounted with jdev mount option, we store the
journal device name in an allocated string in superblock. However we
fail to ever free that string. Fix it.

Reported-by: syzbot+1c6756baf4b16b94d2a6@syzkaller.appspotmail.com
Fixes: c3aa077648e1 ("reiserfs: Properly display mount options in /proc/mounts")
CC: stable@vger.kernel.org
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/reiserfs/super.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `fs/reiserfs/super.c`

**Changed lines:**
```diff
+	kfree(REISERFS_SB(s)->s_jdev);
+	kfree(sbi->s_jdev);
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1ead083ae1472e5aaee7f18ea827b13f55bd10a6

### Commit Message
```
[PATCH] quota: avoid time_t in v1_disk_dqblk definition

The time_t type is part of the user interface and not always the
same, with the move to 64-bit timestamps and the difference between
architectures.

Make the quota format definition independent of this type and use
a basic type of the same length. Make it unsigned in the process
to keep the v1 format working until year 2106 instead of 2038
on 32-bit architectures.

Hopefully, everybody has already moved to a newer format long
ago (v2 was introduced with linux-2.4), but it's hard to be sure.

Link: https://lore.kernel.org/r/20191213205221.3787308-6-arnd@arndb.de
Signed-off-by: Arnd Bergmann <arnd@arndb.de>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/quota/quotaio_v1.h | 6 ++++--
 1 file changed, 4 insertions(+), 2 deletions(-)
```

### File: `fs/quota/quotaio_v1.h`

**Changed lines:**
```diff
-	time_t dqb_btime;	/* time limit for excessive disk use */
-	time_t dqb_itime;	/* time limit for excessive inode use */
+
+	/* below fields differ in length on 32-bit vs 64-bit architectures */
+	unsigned long dqb_btime; /* time limit for excessive disk use */
+	unsigned long dqb_itime; /* time limit for excessive inode use */
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=4d5c1adaf893b8aa52525d2b81995e949bcb3239

### Commit Message
```
[PATCH] reiserfs: Fix spurious unlock in reiserfs_fill_super() error
 handling

When we fail to allocate string for journal device name we jump to
'error' label which tries to unlock reiserfs write lock which is not
held. Jump to 'error_unlocked' instead.

Fixes: f32485be8397 ("reiserfs: delay reiserfs lock until journal initialization")
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/reiserfs/super.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/reiserfs/super.c`

**Changed lines:**
```diff
-			goto error;
+			goto error_unlocked;
```

## Section 9
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=154a4dcfc95f9dfcb2fda3ddf24c0602060d1120

### Commit Message
```
[PATCH] fs/reiserfs: remove unused macros

these macros are never used from introduced. better to
remove them.

Link: https://lore.kernel.org/r/1579602338-57079-1-git-send-email-alex.shi@linux.alibaba.com
Signed-off-by: Alex Shi <alex.shi@linux.alibaba.com>
Cc: Andrew Morton <akpm@linux-foundation.org>
Cc: Jan Kara <jack@suse.cz>
Cc: Bharath Vedartham <linux.bhar@gmail.com>
Cc: Hariprasad Kelam <hariprasad.kelam@gmail.com>
Cc: Jason Yan <yanaijie@huawei.com>
Cc: zhengbin <zhengbin13@huawei.com>
Cc: Jia-Ju Bai <baijiaju1990@gmail.com>
Cc: reiserfs-devel@vger.kernel.org
Cc: linux-kernel@vger.kernel.org
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/reiserfs/journal.c | 2 --
 fs/reiserfs/procfs.c  | 1 -
 fs/reiserfs/stree.c   | 6 ------
 3 files changed, 9 deletions(-)
```

### File: `fs/reiserfs/journal.c`

**Changed lines:**
```diff
-#define JOURNAL_WORK_ENTRY(h) (list_entry((h), struct reiserfs_journal_list, \
-                               j_working_list))
```

### File: `fs/reiserfs/procfs.c`

**Changed lines:**
```diff
-#define DJV( x ) le32_to_cpu( s_v1 -> x )
```

### File: `fs/reiserfs/stree.c`

**Changed lines:**
```diff
-/* unformatted nodes are not logged anymore, ever.  This is safe now */
-#define held_by_others(bh) (atomic_read(&(bh)->b_count) > 1)
-
-/* block can not be forgotten as it is in I/O or held by someone */
-#define block_in_use(bh) (buffer_locked(bh) || (held_by_others(bh)))
-
```

## Section 10
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=d9e9866803f7b6c3fdd35d345e97fb0b2908bbbc

### Commit Message
```
[PATCH] ext2: Adjust indentation in ext2_fill_super

Clang warns:

../fs/ext2/super.c:1076:3: warning: misleading indentation; statement is
not part of the previous 'if' [-Wmisleading-indentation]
        sbi->s_groups_count = ((le32_to_cpu(es->s_blocks_count) -
        ^
../fs/ext2/super.c:1074:2: note: previous statement is here
        if (EXT2_BLOCKS_PER_GROUP(sb) == 0)
        ^
1 warning generated.

This warning occurs because there is a space before the tab on this
line. Remove it so that the indentation is consistent with the Linux
kernel coding style and clang no longer warns.

Fixes: 41f04d852e35 ("[PATCH] ext2: fix mounts at 16T")
Link: https://github.com/ClangBuiltLinux/linux/issues/827
Link: https://lore.kernel.org/r/20191218031930.31393-1-natechancellor@gmail.com
Signed-off-by: Nathan Chancellor <natechancellor@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/ext2/super.c | 6 +++---
 1 file changed, 3 insertions(+), 3 deletions(-)
```

### File: `fs/ext2/super.c`

**Changed lines:**
```diff
- 	sbi->s_groups_count = ((le32_to_cpu(es->s_blocks_count) -
- 				le32_to_cpu(es->s_first_data_block) - 1)
- 					/ EXT2_BLOCKS_PER_GROUP(sb)) + 1;
+	sbi->s_groups_count = ((le32_to_cpu(es->s_blocks_count) -
+				le32_to_cpu(es->s_first_data_block) - 1)
+					/ EXT2_BLOCKS_PER_GROUP(sb)) + 1;
```

## Section 11
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=356557be8670ffdb6dc01cc2702e3614bcf64310

### Commit Message
```
[PATCH] udf: Clarify meaning of f_files in udf_statfs

UDF does not have separate preallocated table of inodes. So similarly to
XFS we pretend that every free block is also a free inode in statfs(2)
output. Clarify this in a comment.

Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/super.c | 4 ++++
 1 file changed, 4 insertions(+)
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
+	/*
+	 * Let's pretend each free block is also a free 'inode' since UDF does
+	 * not have separate preallocated table of inodes.
+	 */
```

## Section 12
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=021533194476035883300d60fbb3136426ac8ea5

### Commit Message
```
[PATCH] Kconfig: Disable -Wstringop-overflow for GCC globally

It turns out it was never just gcc-11 that was broken.  Apparently it
just happens to work on x86-64 with other gcc versions.

On arm64, I see warnings with gcc version 13.2.1, and the kernel test
robot reports the same problem on s390 with gcc 13.2.0.

Admittedly it seems to be just the new Xe drm driver, but this is
keeping me from doing my normal arm64 build testing.  So it gets
reverted until somebody figures out what causes the problem (and why it
doesn't show on x86-64, which is what makes me suspect it was never just
about gcc-11, and more about just random happenstance).

This also changes the Kconfig naming a bit - just make the "disable this
for GCC" conditional be one simple Kconfig entry, and we can put the gcc
version dependencies in that entry once we figure out what the correct
rules are.

The version dependency _may_ still end up being "gcc version larger than
11" if the issue is purely in the Xe driver, but even if that ends up
the case, let's make that all part of the "GCC_NO_STRINGOP_OVERFLOW"
logic.

For now, we just disable it for all gcc versions while the exact cause
is unknown.

Link: https://lore.kernel.org/all/202401161031.hjGJHMiJ-lkp@intel.com/T/
Cc: Gustavo A. R. Silva <gustavoars@kernel.org>
Cc: Kees Cook <keescook@chromium.org>
Signed-off-by: Linus Torvalds <torvalds@linux-foundation.org>
---
 init/Kconfig | 6 +++---
 1 file changed, 3 insertions(+), 3 deletions(-)
```

### File: `init/Kconfig`

**Changed lines:**
```diff
-# Currently, disable -Wstringop-overflow for GCC 11, globally.
-config GCC11_NO_STRINGOP_OVERFLOW
+# Currently, disable -Wstringop-overflow for GCC globally.
+config GCC_NO_STRINGOP_OVERFLOW
-	default y if CC_IS_GCC && GCC_VERSION >= 110000 && GCC_VERSION < 120000 && GCC11_NO_STRINGOP_OVERFLOW
+	default y if CC_IS_GCC && GCC_NO_STRINGOP_OVERFLOW
```

## Section 13
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=01af33cc9894b4489fb68fa35c40e9fe85df63dc

### Commit Message
```
[PATCH] Add linux-next specific files for 20240125

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  366 +++++
 Next/Trees        |  368 +++++
 Next/merge.log    | 3302 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 4037 insertions(+)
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
+origin		cf10015a24f36a82370151a88cb8610c8779e927
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	228ccec75be0ed98b4cd7cd34b4aff53c3fce01a
+kbuild-current	e5075d8ec5647322fb9e699bfb76331cc8ee098d
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	3c0696076aad60a2f04c019761921954579e1b0e
+arm-soc-fixes	643fe70e7bcdcc9e2d96952f7fc2bab56385cce5
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	18f14afe281648e31ed35c9ad2fcb724c4838ad9
+s390-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		0719b5338a0cbe80d1637a5fb03d8141b5bfc7a1
+bpf		1732ebc4a26181c8f116c7639db99754b313edc8
+ipsec		1982a2a02c9197436d4a8ea12f66bafab53f16a0
+netfilter	d6938c1c76c64f42363d0d1f051e1b4641c2ad40
+ipvs		b29be0ca8e816119ccdf95cc7d7c7be9bde005f1
+wireless	bcbc84af1183c8cf3d1ca9b78540c2185cd85e7f
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+sound-current	668abe6dc7b61941fa5c724c06797efb0b87f070
+sound-asoc-fixes	7c70825d1603001e09907b383ed5d1bd283d61a0
+regmap-fixes	8b921545ddc68c960f86699af906b6c6f361f16c
+regulator-fixes	a67e1f0bd4564b485e0f0c3ed7f6bf17688be268
+spi-fixes	2f8c7c3715f2c6fb51a4ecc0905c04dd78a3da29
+pci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+driver-core.current	6613476e225e090cc9aad49be7fa504e290dd33d
+tty.current	6613476e225e090cc9aad49be7fa504e290dd33d
+usb.current	6613476e225e090cc9aad49be7fa504e290dd33d
+usb-serial-fixes	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+phy		4e4a1183f281d95fbb6caf28d670775d13264beb
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	9c46e3a5232d855a65f440b298a2a66497f799d2
+counter-current	6613476e225e090cc9aad49be7fa504e290dd33d
+char-misc.current	6613476e225e090cc9aad49be7fa504e290dd33d
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+input-current	180a8f12c21f41740fee09ca7f7aa98ff5bb99f8
+crypto-current	9aedd10fe38418319bd8ed55dc68a40ec04aaa05
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	6c8c9d6e1bce2871df58a85d2c0c545007c34f5f
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	0650006a93a2ce3b57f86e7f000347d9ae7737ef
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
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
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 25 Jan 2024 09:16:14 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 7ed2632ec7d7 drm/ttm: fix ttm pool initialization for no-dma-device drivers
+Merging origin/master (cf10015a24f3 Merge tag 'execve-v6.8-rc2' of git://git.kernel.org/pub/scm/linux/kernel/git/kees/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 7ed2632ec7d7..cf10015a24f3
+Fast-forward (no commit created; -m option ignored)
+ MAINTAINERS                                  |  3 +-
+ drivers/video/fbdev/core/fbcon.c             |  3 +-
+ drivers/video/fbdev/savage/savagefb_driver.c |  3 ++
+ drivers/video/fbdev/sis/sis_main.c           |  2 ++
+ drivers/video/fbdev/stifb.c                  |  2 +-
+ drivers/video/fbdev/vt8500lcdfb.c            |  1 -
+ fs/exec.c                                    | 41 +++++++++++++++++++++-------
+ fs/tracefs/event_inode.c                     | 14 ++++++++--
+ fs/tracefs/internal.h                        |  7 +++--
+ include/linux/sched.h                        |  2 +-
+ kernel/fork.c                                |  1 +
+ kernel/trace/tracing_map.c                   |  7 ++++-
+ samples/cgroup/.gitignore                    |  3 ++
+ security/apparmor/lsm.c                      |  4 ++-
+ security/tomoyo/tomoyo.c                     |  3 +-
+ 15 files changed, 71 insertions(+), 25 deletions(-)
+ create mode 100644 samples/cgroup/.gitignore
+Merging fixes/fixes (2dde18cd1d8f Linux 6.5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (228ccec75be0 mm/userfaultfd: UFFDIO_MOVE implementation should use ptep_get())
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Auto-merging MAINTAINERS
+Merge made by the 'ort' strategy.
+ CREDITS                                            |  13 +
+ MAINTAINERS                                        |  11 +-
+ arch/Kconfig                                       |   1 +
+ arch/x86/include/asm/kmsan.h                       |  17 +-
+ fs/hugetlbfs/inode.c                               |  15 +-
+ fs/proc/array.c                                    |  66 ++--
+ fs/xfs/scrub/xfile.c                               |   5 +
+ include/linux/mman.h                               |   1 +
+ include/linux/mmzone.h                             |   6 +-
+ include/linux/pagemap.h                            |  14 +
+ kernel/events/uprobes.c                            |   2 +-
+ kernel/exit.c                                      |  10 +-
+ kernel/sys.c                                       |  54 +--
+ lib/stackdepot.c                                   | 373 +++++++++++++++------
+ mm/huge_memory.c                                   |  18 +-
+ mm/hugetlb.c                                       |  10 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240125
```

## Section 14
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=614644676394951e73194ea96b3f026c1adf5443

### Commit Message
```
[PATCH] udf: Update header files to UDF 2.60
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

This change synchronizes header files ecma_167.h and osta_udf.h with
udftools 2.2 project which already has definitions for UDF 2.60 revision.

Link: https://lore.kernel.org/r/20200107212904.30471-3-pali.rohar@gmail.com
Signed-off-by: Pali Rohár <pali.rohar@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/ecma_167.h | 26 ++++++++++++--
 fs/udf/osta_udf.h | 90 +++++++++++++++++++++++++++++++----------------
 2 files changed, 83 insertions(+), 33 deletions(-)
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
- * Copyright (c) 2001-2002  Ben Fennema <bfennema@falcon.csc.calpoly.edu>
+ * Copyright (c) 2001-2002  Ben Fennema
+ * Copyright (c) 2017-2019  Pali Rohár <pali.rohar@gmail.com>
+/**
+ * @file
+ * ECMA-167r3 defines and structure definitions
+ */
+
+/* Character sets and coding - d-characters (ECMA 167r3 1/7.2) */
+typedef uint8_t		dchars;
+
+/* Fixed-length character fields - d-string (EMCA 167r3 1/7.2.12) */
+/* Generic Descriptor */
+struct genericDesc {
+	struct tag	descTag;
+	__le32		volDescSeqNum;
+	uint8_t		reserved[492];
+} __packed;
+
-#define GP_PARTIITON_MAP_TYPE_1		0x01
+#define GP_PARTITION_MAP_TYPE_1		0x01
+#define EXTATTR_SUBTYPE			1
+#define EXT_LENGTH_MASK			0x3FFFFFFF
+#define EXT_TYPE_MASK			0xC0000000
-	dstring		componentIdent[0];
+	dchars		componentIdent[0];
```

### File: `fs/udf/osta_udf.h`

**Changed lines:**
```diff
- * This file is based on OSTA UDF(tm) 2.50 (April 30, 2003)
+ * This file is based on OSTA UDF(tm) 2.60 (March 1, 2005)
- * Copyright (c) 2001-2004  Ben Fennema <bfennema@falcon.csc.calpoly.edu>
+ * Copyright (c) 2001-2004  Ben Fennema
+ * Copyright (c) 2017-2019  Pali Rohár <pali.rohar@gmail.com>
+/**
+ * @file
+ * OSTA-UDF defines and structure definitions
+ */
+
-/* OSTA CS0 Charspec (UDF 2.50 2.1.2) */
+/* OSTA CS0 Charspec (UDF 2.60 2.1.2) */
-/* Entity Identifier (UDF 2.50 2.1.5) */
-/* Identifiers (UDF 2.50 2.1.5.2) */
+/* Entity Identifier (UDF 2.60 2.1.5) */
+/* Identifiers (UDF 2.60 2.1.5.2) */
+/* Implementation Use Extended Attribute (UDF 2.60 3.3.4.5) */
+/* Virtual Allocation Table (UDF 1.50 2.2.10) */
+/* Logical Volume Extended Information (UDF 1.50 Errata, DCN 5003, 3.3.4.5.1.3) */
+/* OS2EA (UDF 1.50 3.3.4.5.3.1) */
+/* MacUniqueIDTable (UDF 1.50 3.3.4.5.4.3) */
+/* MacResourceFork (UDF 1.50 3.3.4.5.4.4) */
+#define UDF_ID_VAT_LVEXTENSION		"*UDF VAT LVExtension"
+#define UDF_ID_OS400_DIRINFO		"*UDF OS/400 DirInfo"
-/* Identifier Suffix (UDF 2.50 2.1.5.3) */
+/* Identifier Suffix (UDF 2.60 2.1.5.3) */
-	uint8_t		reserved[6];
+	uint8_t		impUse[6];
-/* Logical Volume Integrity Descriptor (UDF 2.50 2.2.6) */
-/* Implementation Use (UDF 2.50 2.2.6.4) */
+/* Logical Volume Integrity Descriptor (UDF 2.60 2.2.6) */
+/* Implementation Use (UDF 2.60 2.2.6.4) */
-/* Implementation Use Volume Descriptor (UDF 2.50 2.2.7) */
-/* Implementation Use (UDF 2.50 2.2.7.2) */
+/* Implementation Use Volume Descriptor (UDF 2.60 2.2.7) */
+/* Implementation Use (UDF 2.60 2.2.7.2) */
-/* Virtual Partition Map (UDF 2.50 2.2.8) */
+/* Virtual Partition Map (UDF 2.60 2.2.8) */
-/* Sparable Partition Map (UDF 2.50 2.2.9) */
+/* Sparable Partition Map (UDF 2.60 2.2.9) */
-/* Metadata Partition Map (UDF 2.4.0 2.2.10) */
+/* Metadata Partition Map (UDF 2.60 2.2.10) */
-	__le32		VirtualSector[0];
+	__le32		vatEntry[0];
-/* Virtual Allocation Table (UDF 2.50 2.2.11) */
+/* Virtual Allocation Table (UDF 2.60 2.2.11) */
-	__le16		minReadRevision;
-	__le16		minWriteRevision;
-	__le16		maxWriteRevision;
+	__le16		minUDFReadRev;
... (truncated)
```

## Section 15
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=57debb815459d2ef3e25aacfe355307d14b73a91

### Commit Message
```
[PATCH] udf: Disallow R/W mode for disk with Metadata partition
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Currently we do not support writing to UDF disks with Metadata partition.
There is already check that disks with declared minimal write revision to
UDF 2.50 or higher are mounted only in R/O mode but this does not cover
situation when minimal write revision is set incorrectly (e.g. to 2.01).

Link: https://lore.kernel.org/r/20200112144959.28104-1-pali.rohar@gmail.com
Signed-off-by: Pali Rohár <pali.rohar@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/super.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	    map->s_partition_type == UDF_VIRTUAL_MAP20)
+	    map->s_partition_type == UDF_VIRTUAL_MAP20 ||
+	    map->s_partition_type == UDF_METADATA_MAP25)
```

## Section 16
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=871b9b14c673d862b2f24478ed3583a40906ea66

### Commit Message
```
[PATCH] udf: Move OSTA Identifier Suffix macros from ecma_167.h to
 osta_udf.h
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Rename structure name and its members to match naming convention and fix
endianity type for UDFRevision member. Also remove duplicate definition of
UDF_ID_COMPLIANT which is already in osta_udf.h.

Link: https://lore.kernel.org/r/20200107212904.30471-2-pali.rohar@gmail.com
Signed-off-by: Pali Rohár <pali.rohar@gmail.com>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/ecma_167.h | 14 --------------
 fs/udf/osta_udf.h | 10 ++++++++--
 fs/udf/super.c    |  8 ++++----
 3 files changed, 12 insertions(+), 20 deletions(-)
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
-/* OSTA UDF 2.1.5.2 */
-#define UDF_ID_COMPLIANT "*OSTA UDF Compliant"
-
-/* OSTA UDF 2.1.5.3 */
-struct domainEntityIDSuffix {
-	uint16_t	revision;
-	uint8_t		flags;
-	uint8_t		reserved[5];
-};
-
-/* OSTA UDF 2.1.5.3 */
-#define ENTITYIDSUFFIX_FLAGS_HARDWRITEPROTECT 0
-#define ENTITYIDSUFFIX_FLAGS_SOFTWRITEPROTECT 1
-
```

### File: `fs/udf/osta_udf.h`

**Changed lines:**
```diff
-#define IS_DF_HARD_WRITE_PROTECT	0x01
-#define IS_DF_SOFT_WRITE_PROTECT	0x02
+#define DOMAIN_FLAGS_HARD_WRITE_PROTECT	0x01
+#define DOMAIN_FLAGS_SOFT_WRITE_PROTECT	0x02
+
+struct domainIdentSuffix {
+	__le16		UDFRevision;
+	uint8_t		domainFlags;
+	uint8_t		reserved[5];
+} __packed;
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	struct domainEntityIDSuffix *suffix;
+	struct domainIdentSuffix *suffix;
-	suffix = (struct domainEntityIDSuffix *)ident->identSuffix;
-	if (suffix->flags & (1 << ENTITYIDSUFFIX_FLAGS_HARDWRITEPROTECT) ||
-	    suffix->flags & (1 << ENTITYIDSUFFIX_FLAGS_SOFTWRITEPROTECT)) {
+	suffix = (struct domainIdentSuffix *)ident->identSuffix;
+	if ((suffix->domainFlags & DOMAIN_FLAGS_HARD_WRITE_PROTECT) ||
+	    (suffix->domainFlags & DOMAIN_FLAGS_SOFT_WRITE_PROTECT)) {
```

## Section 17
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=34e92542da964304f41f97deee6e34085ad8106b

### Commit Message
```
[PATCH] ext2: set proper errno in error case of ext2_fill_super()

Set proper errno in the case of failure of
initializing percpu variables.

Link: https://lore.kernel.org/r/20191129013636.7624-1-cgxu519@mykernel.net
Signed-off-by: Chengguang Xu <cgxu519@mykernel.net>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/ext2/super.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `fs/ext2/super.c`

**Changed lines:**
```diff
+		ret = err;
```

## Section 18
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b6dad5178ceaf23f369c3711062ce1f2afc33644

### Commit Message
```
[PATCH] nios2: dts: Fix tse_mac "max-frame-size" property

The given value of 1518 seems to refer to the layer 2 ethernet frame
size without 802.1Q tag. Actual use of the "max-frame-size" including in
the consumer of the "altr,tse-1.0" compatible is the MTU.

Fixes: 95acd4c7b69c ("nios2: Device tree support")
Fixes: 61c610ec61bb ("nios2: Add Max10 device tree")
Cc: <stable@vger.kernel.org>
Signed-off-by: Janne Grunau <j@jannau.net>
Signed-off-by: Dinh Nguyen <dinguyen@kernel.org>
---
 arch/nios2/boot/dts/10m50_devboard.dts | 2 +-
 arch/nios2/boot/dts/3c120_devboard.dts | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
```

### File: `arch/nios2/boot/dts/10m50_devboard.dts`

**Changed lines:**
```diff
-			max-frame-size = <1518>;
+			max-frame-size = <1500>;
```

### File: `arch/nios2/boot/dts/3c120_devboard.dts`

**Changed lines:**
```diff
-				max-frame-size = <1518>;
+				max-frame-size = <1500>;
```

## Section 19
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ecb1b8288dc7ccbdcb3b9df005fa1c0e0c0388a7

### Commit Message
```
[PATCH 01/88] wifi: p54: fix GCC format truncation warning with
 wiphy->fw_version

GCC 13.2 warns:

drivers/net/wireless/intersil/p54/fwio.c:128:34: warning: '%s' directive output may be truncated writing up to 39 bytes into a region of size 32 [-Wformat-truncation=]
drivers/net/wireless/intersil/p54/fwio.c:128:33: note: directive argument in the range [0, 16777215]
drivers/net/wireless/intersil/p54/fwio.c:128:33: note: directive argument in the range [0, 255]
drivers/net/wireless/intersil/p54/fwio.c:127:17: note: 'snprintf' output between 7 and 52 bytes into a destination of size 32

The issue here is that wiphy->fw_version is 32 bytes and in theory the string
we try to place there can be 39 bytes. wiphy->fw_version is used for providing
the firmware version to user space via ethtool, so not really important.
fw_version in theory can be 24 bytes but in practise it's shorter, so even if
print only 19 bytes via ethtool there should not be any practical difference.

I did consider removing fw_var from the string altogether or making the maximum
length for fw_version 19 bytes, but chose this approach as it was the least
intrusive.

Compile tested only.

Signed-off-by: Kalle Valo <kvalo@kernel.org>
Acked-by: Christian Lamparter <chunkeey@gmail.com> # Tested with Dell 1450 USB
Signed-off-by: Kalle Valo <kvalo@kernel.org>
Link: https://msgid.link/20231219162516.898205-1-kvalo@kernel.org
---
 drivers/net/wireless/intersil/p54/fwio.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `drivers/net/wireless/intersil/p54/fwio.c`

**Changed lines:**
```diff
-				"%s - %x.%x", fw_version,
+				"%.19s - %x.%x", fw_version,
```

### File: `drivers/net/wireless/ath/ath11k/core.h`

**Changed lines:**
```diff
-
-#ifdef CONFIG_ATH11K_DEBUGFS
-	struct dentry *debugfs_twt;
-#endif /* CONFIG_ATH11K_DEBUGFS */
```

### File: `drivers/net/wireless/ath/ath11k/debugfs.c`

**Changed lines:**
```diff
-void ath11k_debugfs_add_interface(struct ath11k_vif *arvif)
+void ath11k_debugfs_op_vif_add(struct ieee80211_hw *hw,
+			       struct ieee80211_vif *vif)
+	struct ath11k_vif *arvif = ath11k_vif_to_arvif(vif);
+	struct dentry *debugfs_twt;
-	arvif->debugfs_twt = debugfs_create_dir("twt",
-						arvif->vif->debugfs_dir);
-	debugfs_create_file("add_dialog", 0200, arvif->debugfs_twt,
+	debugfs_twt = debugfs_create_dir("twt",
+					 arvif->vif->debugfs_dir);
+	debugfs_create_file("add_dialog", 0200, debugfs_twt,
-	debugfs_create_file("del_dialog", 0200, arvif->debugfs_twt,
+	debugfs_create_file("del_dialog", 0200, debugfs_twt,
-	debugfs_create_file("pause_dialog", 0200, arvif->debugfs_twt,
+	debugfs_create_file("pause_dialog", 0200, debugfs_twt,
-	debugfs_create_file("resume_dialog", 0200, arvif->debugfs_twt,
+	debugfs_create_file("resume_dialog", 0200, debugfs_twt,
-void ath11k_debugfs_remove_interface(struct ath11k_vif *arvif)
-{
-	if (!arvif->debugfs_twt)
-		return;
-
-	debugfs_remove_recursive(arvif->debugfs_twt);
-	arvif->debugfs_twt = NULL;
-}
```

### File: `drivers/net/wireless/ath/ath11k/debugfs.h`

**Changed lines:**
```diff
-void ath11k_debugfs_add_interface(struct ath11k_vif *arvif);
-void ath11k_debugfs_remove_interface(struct ath11k_vif *arvif);
+void ath11k_debugfs_op_vif_add(struct ieee80211_hw *hw,
+			       struct ieee80211_vif *vif);
-static inline void ath11k_debugfs_add_interface(struct ath11k_vif *arvif)
-{
-}
-
-static inline void ath11k_debugfs_remove_interface(struct ath11k_vif *arvif)
-{
-}
-
```

### File: `drivers/net/wireless/ath/ath11k/mac.c`

**Changed lines:**
```diff
-	/* In the case of hardware recovery, debugfs files are
-	 * not deleted since ieee80211_ops.remove_interface() is
-	 * not invoked. In such cases, try to delete the files.
-	 * These will be re-created later.
-	 */
-	ath11k_debugfs_remove_interface(arvif);
-
-	ath11k_debugfs_add_interface(arvif);
-
-	ath11k_debugfs_remove_interface(arvif);
-
+	.vif_add_debugfs		= ath11k_debugfs_op_vif_add,
```

### File: `net/wireless/nl80211.c`

**Changed lines:**
```diff
+		if_start = 0;
```

### File: `net/mac80211/Kconfig`

**Changed lines:**
```diff
-	depends on !KERNEL_6_2
```

### File: `net/wireless/Kconfig`

**Changed lines:**
```diff
-	depends on !KERNEL_6_2
```

### File: `net/mac80211/sta_info.c`

**Changed lines:**
```diff
-		if (!(sta->sta.valid_links & BIT(i)))
+		struct link_sta_info *link_sta;
+
+		link_sta = rcu_access_pointer(sta->link[i]);
+		if (!link_sta)
```

### File: `drivers/net/wireless/intel/iwlwifi/iwl-dbg-tlv.c`

**Changed lines:**
```diff
- * Copyright (C) 2018-2023 Intel Corporation
+ * Copyright (C) 2018-2024 Intel Corporation
-	memcpy(node_trig->data + offset, trig->data, trig_data_len);
+	memcpy((u8 *)node_trig->data + offset, trig->data, trig_data_len);
```

### File: `net/mac80211/sta_info.c`

**Changed lines:**
```diff
+	ieee80211_check_fast_xmit(sta);
+
```

### File: `net/mac80211/tx.c`

**Changed lines:**
```diff
-	if (!test_sta_flag(sta, WLAN_STA_AUTHORIZED))
+	if (!test_sta_flag(sta, WLAN_STA_AUTHORIZED) || !sta->uploaded)
- run nginx/wrk test:
- continuously dump SMC-D connections in parallel:
```

### File: `net/smc/smc_diag.c`

**Changed lines:**
```diff
-	    !list_empty(&smc->conn.lgr->list)) {
+	    !list_empty(&smc->conn.lgr->list) && smc->conn.rmb_desc) {
```

### File: `tools/testing/selftests/drivers/net/bonding/settings`

**Changed lines:**
```diff
-timeout=120
+timeout=1200
```

### File: `include/net/inet_connection_sock.h`

**Changed lines:**
```diff
+static inline void inet_init_csk_locks(struct sock *sk)
+{
+	struct inet_connection_sock *icsk = inet_csk(sk);
+
+	spin_lock_init(&icsk->icsk_accept_queue.rskq_lock);
+	spin_lock_init(&icsk->icsk_accept_queue.fastopenq.lock);
+}
+
```

### File: `net/core/request_sock.c`

**Changed lines:**
```diff
-	spin_lock_init(&queue->rskq_lock);
-
-	spin_lock_init(&queue->fastopenq.lock);
```

### File: `net/ipv4/af_inet.c`

**Changed lines:**
```diff
+	if (INET_PROTOSW_ICSK & answer_flags)
+		inet_init_csk_locks(sk);
+
```

### File: `net/ipv4/inet_connection_sock.c`

**Changed lines:**
```diff
+
+	if (newsk)
+		inet_init_csk_locks(newsk);
+
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
+	/* FW may be unresponsive after FLR. FLR must complete within 100 msec
+	 * so wait before continuing with recovery.
+	 */
+	if (rc)
+		msleep(100);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
-					return rc;
+					goto get_rings_exit;
+get_rings_exit:
-	return 0;
+	return rc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
-	if (bp->flags & BNXT_FLAG_CHIP_P5_PLUS)
-		return DIV_ROUND_UP(rx_rings, BNXT_RSS_TABLE_ENTRIES_P5);
+	if (bp->flags & BNXT_FLAG_CHIP_P5_PLUS) {
+		if (!rx_rings)
+			return 0;
+		return bnxt_calc_nr_ring_pages(rx_rings - 1,
+					       BNXT_RSS_TABLE_ENTRIES_P5);
+	}
+			u16 rss_ctx = bnxt_get_nr_rss_ctxs(bp, ring_grps);
+
-			req->num_rsscos_ctxs =
-				cpu_to_le16(DIV_ROUND_UP(ring_grps, 64));
+			req->num_rsscos_ctxs = cpu_to_le16(rss_ctx);
+		u16 rss_ctx = bnxt_get_nr_rss_ctxs(bp, ring_grps);
+
-		req->num_rsscos_ctxs = cpu_to_le16(DIV_ROUND_UP(ring_grps, 64));
+		req->num_rsscos_ctxs = cpu_to_le16(rss_ctx);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_ethtool.c`

**Changed lines:**
```diff
-		return ALIGN(bp->rx_nr_rings, BNXT_RSS_TABLE_ENTRIES_P5);
+		return bnxt_get_nr_rss_ctxs(bp, bp->rx_nr_rings) *
+		       BNXT_RSS_TABLE_ENTRIES_P5;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
+	bnxt_init_napi(bp);
+		bnxt_del_napi(bp);
+	bnxt_del_napi(bp);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
-	tcs = netdev_get_num_tc(dev);
+	tcs = bp->num_tc;
-	if (netdev_get_num_tc(bp->dev))
+	if (bp->num_tc) {
+		bp->num_tc = 0;
+	}
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
+		bp->num_tc = 0;
-	if (netdev_get_num_tc(dev) == tc)
+	if (bp->num_tc == tc)
+		bp->num_tc = tc;
+		bp->num_tc = 0;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.h`

**Changed lines:**
```diff
+	u8			num_tc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_dcb.c`

**Changed lines:**
```diff
-		int tc = netdev_get_num_tc(bp->dev);
+		int tc = bp->num_tc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_ethtool.c`

**Changed lines:**
```diff
-	tcs = netdev_get_num_tc(dev);
+	tcs = bp->num_tc;
-	tcs = netdev_get_num_tc(dev);
+	tcs = bp->num_tc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_xdp.c`

**Changed lines:**
```diff
-	tc = netdev_get_num_tc(dev);
+	tc = bp->num_tc;
```

### File: `net/8021q/vlan_netlink.c`

**Changed lines:**
```diff
+			if (nla_type(attr) != IFLA_VLAN_QOS_MAPPING)
+				continue;
+			if (nla_type(attr) != IFLA_VLAN_QOS_MAPPING)
+				continue;
- Uses LL_RESERVED_SPACE() to reserve space.
- Check all conditions again after socket lock is held again.
- Do not account Ethernet header for mtu limitation.
```

### File: `net/llc/af_llc.c`

**Changed lines:**
```diff
+	DECLARE_SOCKADDR(struct sockaddr_llc *, addr, msg->msg_name);
-	DECLARE_SOCKADDR(struct sockaddr_llc *, addr, msg->msg_name);
+	int rc = -EINVAL, copied = 0, hdrlen, hh_len;
+	struct net_device *dev;
-	int rc = -EINVAL, copied = 0, hdrlen;
-	hdrlen = llc->dev->hard_header_len + llc_ui_header_len(sk, addr);
+	dev = llc->dev;
+	hh_len = LL_RESERVED_SPACE(dev);
+	hdrlen = llc_ui_header_len(sk, addr);
-	if (size > llc->dev->mtu)
-		size = llc->dev->mtu;
+	size = min_t(size_t, size, READ_ONCE(dev->mtu));
-	skb = sock_alloc_send_skb(sk, size, noblock, &rc);
+	skb = sock_alloc_send_skb(sk, hh_len + size, noblock, &rc);
-	skb->dev      = llc->dev;
+	if (sock_flag(sk, SOCK_ZAPPED) ||
+	    llc->dev != dev ||
+	    hdrlen != llc_ui_header_len(sk, addr) ||
+	    hh_len != LL_RESERVED_SPACE(dev) ||
+	    size > READ_ONCE(dev->mtu))
+		goto out;
+	skb->dev      = dev;
-	skb_reserve(skb, hdrlen);
+	skb_reserve(skb, hh_len + hdrlen);
```

### File: `include/net/llc_pdu.h`

**Changed lines:**
```diff
-	if (skb->protocol == htons(ETH_P_802_2))
-		memcpy(sa, eth_hdr(skb)->h_source, ETH_ALEN);
+	memcpy(sa, eth_hdr(skb)->h_source, ETH_ALEN);
-	if (skb->protocol == htons(ETH_P_802_2))
-		memcpy(da, eth_hdr(skb)->h_dest, ETH_ALEN);
+	memcpy(da, eth_hdr(skb)->h_dest, ETH_ALEN);
```

### File: `net/llc/llc_core.c`

**Changed lines:**
```diff
-static struct packet_type llc_tr_packet_type __read_mostly = {
-	.type = cpu_to_be16(ETH_P_TR_802_2),
-	.func = llc_rcv,
-};
-
-	dev_add_pack(&llc_tr_packet_type);
-	dev_remove_pack(&llc_tr_packet_type);
```

### File: `include/linux/skmsg.h`

**Changed lines:**
```diff
-static inline bool sk_is_udp(const struct sock *sk)
-{
-	return sk->sk_type == SOCK_DGRAM &&
-	       sk->sk_protocol == IPPROTO_UDP;
-}
-
```

### File: `include/net/inet_sock.h`

**Changed lines:**
```diff
-static inline bool sk_is_inet(struct sock *sk)
-{
-	return sk->sk_family == AF_INET || sk->sk_family == AF_INET6;
-}
-
```

### File: `include/net/sock.h`

**Changed lines:**
```diff
+static inline bool sk_is_inet(const struct sock *sk)
+{
+	int family = READ_ONCE(sk->sk_family);
+
+	return family == AF_INET || family == AF_INET6;
+}
+
-	return sk->sk_type == SOCK_STREAM && sk->sk_protocol == IPPROTO_TCP;
+	return sk_is_inet(sk) &&
+	       sk->sk_type == SOCK_STREAM &&
+	       sk->sk_protocol == IPPROTO_TCP;
+}
+
+static inline bool sk_is_udp(const struct sock *sk)
+{
+	return sk_is_inet(sk) &&
+	       sk->sk_type == SOCK_DGRAM &&
+	       sk->sk_protocol == IPPROTO_UDP;
```

### File: `net/core/sock.c`

**Changed lines:**
```diff
+#include <linux/udp.h>
-	return !skb_queue_empty_lockless(&sk->sk_receive_queue) ||
-	       sk_busy_loop_timeout(sk, start_time);
+	if (!skb_queue_empty_lockless(&sk->sk_receive_queue))
+		return true;
+
+	if (sk_is_udp(sk) &&
+	    !skb_queue_empty_lockless(&udp_sk(sk)->reader_queue))
+		return true;
+
+	return sk_busy_loop_timeout(sk, start_time);
```

### File: `drivers/net/ethernet/intel/idpf/idpf_lib.c`

**Changed lines:**
```diff
+	netdev->dev_port = idx;
+
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
+	struct netdev_name_node *name_node, *tmp;
+
+		netdev_for_each_altname_safe(dev, name_node, tmp)
+			if (netdev_name_in_use(&init_net, name_node->name)) {
+				netdev_name_node_del(name_node);
+				synchronize_rcu();
+				__netdev_name_node_alt_destroy(name_node);
+			}
+
```

### File: `net/core/dev.h`

**Changed lines:**
```diff
+#define netdev_for_each_altname_safe(dev, namenode, next)		\
+	list_for_each_entry_safe((namenode), (next), &(dev)->name_node->list, \
+				 list)
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
-		if (err)
+		if (err) {
+			dev_core_stats_rx_dropped_inc(tun->dev);
+		}
-		if (err < 0)
+		if (err < 0) {
+			dev_core_stats_rx_dropped_inc(tun->dev);
+		}
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
+		dev_sw_netstats_rx_add(tun->dev, xdp->data_end - xdp->data);
+		dev_sw_netstats_rx_add(tun->dev, xdp->data_end - xdp->data);
```

### File: `drivers/dpll/dpll_core.c`

**Changed lines:**
```diff
-		goto err;
+		goto err_pin_prop;
-		goto err;
+		goto err_xa_alloc;
-err:
+err_xa_alloc:
+err_pin_prop:
```

### File: `drivers/dpll/dpll_core.c`

**Changed lines:**
```diff
+static void dpll_pin_prop_free(struct dpll_pin_properties *prop)
+{
+	kfree(prop->package_label);
+	kfree(prop->panel_label);
+	kfree(prop->board_label);
+	kfree(prop->freq_supported);
+}
+
+static int dpll_pin_prop_dup(const struct dpll_pin_properties *src,
+			     struct dpll_pin_properties *dst)
+{
+	memcpy(dst, src, sizeof(*dst));
+	if (src->freq_supported && src->freq_supported_num) {
+		size_t freq_size = src->freq_supported_num *
+				   sizeof(*src->freq_supported);
+		dst->freq_supported = kmemdup(src->freq_supported,
+					      freq_size, GFP_KERNEL);
+		if (!src->freq_supported)
+			return -ENOMEM;
+	}
+	if (src->board_label) {
+		dst->board_label = kstrdup(src->board_label, GFP_KERNEL);
+		if (!dst->board_label)
+			goto err_board_label;
+	}
+	if (src->panel_label) {
+		dst->panel_label = kstrdup(src->panel_label, GFP_KERNEL);
+		if (!dst->panel_label)
+			goto err_panel_label;
+	}
+	if (src->package_label) {
+		dst->package_label = kstrdup(src->package_label, GFP_KERNEL);
+		if (!dst->package_label)
+			goto err_package_label;
+	}
+
+	return 0;
+
+err_package_label:
+	kfree(dst->panel_label);
+err_panel_label:
+	kfree(dst->board_label);
+err_board_label:
+	kfree(dst->freq_supported);
+	return -ENOMEM;
+}
+
-	pin->prop = prop;
+	ret = dpll_pin_prop_dup(prop, &pin->prop);
+	if (ret)
... (truncated)
```

### File: `drivers/dpll/dpll_core.h`

**Changed lines:**
```diff
- * @prop:		pointer to pin properties given by registerer
+ * @prop:		pin properties copied from the registerer
-	const struct dpll_pin_properties *prop;
+	struct dpll_pin_properties prop;
```

### File: `drivers/dpll/dpll_netlink.c`

**Changed lines:**
```diff
-	for (fs = 0; fs < pin->prop->freq_supported_num; fs++) {
+	for (fs = 0; fs < pin->prop.freq_supported_num; fs++) {
-		freq = pin->prop->freq_supported[fs].min;
+		freq = pin->prop.freq_supported[fs].min;
-		freq = pin->prop->freq_supported[fs].max;
+		freq = pin->prop.freq_supported[fs].max;
-	for (fs = 0; fs < pin->prop->freq_supported_num; fs++)
-		if (freq >= pin->prop->freq_supported[fs].min &&
-		    freq <= pin->prop->freq_supported[fs].max)
+	for (fs = 0; fs < pin->prop.freq_supported_num; fs++)
+		if (freq >= pin->prop.freq_supported[fs].min &&
+		    freq <= pin->prop.freq_supported[fs].max)
-	const struct dpll_pin_properties *prop = pin->prop;
+	const struct dpll_pin_properties *prop = &pin->prop;
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	if (phase_adj > pin->prop->phase_range.max ||
-	    phase_adj < pin->prop->phase_range.min) {
+	if (phase_adj > pin->prop.phase_range.max ||
+	    phase_adj < pin->prop.phase_range.min) {
-		prop = pin->prop;
+		prop = &pin->prop;
```

### File: `drivers/dpll/dpll_netlink.c`

**Changed lines:**
```diff
+static bool dpll_pin_available(struct dpll_pin *pin)
+{
+	struct dpll_pin_ref *par_ref;
+	unsigned long i;
+
+	if (!xa_get_mark(&dpll_pin_xa, pin->id, DPLL_REGISTERED))
+		return false;
+	xa_for_each(&pin->parent_refs, i, par_ref)
+		if (xa_get_mark(&dpll_pin_xa, par_ref->pin->id,
+				DPLL_REGISTERED))
+			return true;
+	xa_for_each(&pin->dpll_refs, i, par_ref)
+		if (xa_get_mark(&dpll_device_xa, par_ref->dpll->id,
+				DPLL_REGISTERED))
+			return true;
+	return false;
+}
+
-	if (WARN_ON(!xa_get_mark(&dpll_pin_xa, pin->id, DPLL_REGISTERED)))
+	if (!dpll_pin_available(pin))
+		if (!dpll_pin_available(pin)) {
+			nlmsg_free(msg);
+			return -ENODEV;
+		}
+		if (!dpll_pin_available(pin))
+			continue;
-	if (!info->user_ptr[0]) {
+	if (!info->user_ptr[0] ||
+	    !dpll_pin_available(info->user_ptr[0])) {
```

### File: `drivers/dpll/dpll_core.c`

**Changed lines:**
```diff
-#define ASSERT_PIN_REGISTERED(p)	\
-	WARN_ON_ONCE(!xa_get_mark(&dpll_pin_xa, (p)->id, DPLL_REGISTERED))
-	if (ASSERT_DPLL_REGISTERED(dpll))
-		return -EINVAL;
-	if (ASSERT_PIN_REGISTERED(parent))
-		return -EINVAL;
```

### File: `drivers/net/phy/micrel.c`

**Changed lines:**
```diff
+#define PTP_RX_VERSION				0x0248
+#define PTP_TX_VERSION				0x0288
+#define PTP_MAX_VERSION(x)			(((x) & GENMASK(7, 0)) << 8)
+#define PTP_MIN_VERSION(x)			((x) & GENMASK(7, 0))
+
+	/* Disable checking for minorVersionPTP field */
+	lanphy_write_page_reg(phydev, 5, PTP_RX_VERSION,
+			      PTP_MAX_VERSION(0xff) | PTP_MIN_VERSION(0x0));
+	lanphy_write_page_reg(phydev, 5, PTP_TX_VERSION,
+			      PTP_MAX_VERSION(0xff) | PTP_MIN_VERSION(0x0));
+
```

### File: `net/rds/af_rds.c`

**Changed lines:**
```diff
-		if (trace.rx_trace_pos[i] > RDS_MSG_RX_DGRAM_TRACE_MAX) {
+		if (trace.rx_trace_pos[i] >= RDS_MSG_RX_DGRAM_TRACE_MAX) {
```

### File: `net/ipv4/tcp.c`

**Changed lines:**
```diff
+			smp_mb__after_atomic();
```

### File: `tools/testing/selftests/net/so_incoming_cpu.c`

**Changed lines:**
```diff
+#include <fcntl.h>
+
-#define CLIENT_PER_SERVER	32 /* More sockets, more reliable */
-#define NR_SERVER		self->nproc
-#define NR_CLIENT		(CLIENT_PER_SERVER * NR_SERVER)
-
-	int nproc;
+static void write_sysctl(struct __test_metadata *_metadata,
+			 char *filename, char *string)
+{
+	int fd, len, ret;
+
+	fd = open(filename, O_WRONLY);
+	ASSERT_NE(fd, -1);
+
+	len = strlen(string);
+	ret = write(fd, string, len);
+	ASSERT_EQ(ret, len);
+}
+
+static void setup_netns(struct __test_metadata *_metadata)
+{
+	ASSERT_EQ(unshare(CLONE_NEWNET), 0);
+	ASSERT_EQ(system("ip link set lo up"), 0);
+
+	write_sysctl(_metadata, "/proc/sys/net/ipv4/ip_local_port_range", "10000 60001");
+	write_sysctl(_metadata, "/proc/sys/net/ipv4/tcp_tw_reuse", "0");
+}
+
+#define NR_PORT				(60001 - 10000 - 1)
+#define NR_CLIENT_PER_SERVER_DEFAULT	32
+static int nr_client_per_server, nr_server, nr_client;
+
-	self->nproc = get_nprocs();
-	ASSERT_LE(2, self->nproc);
+	setup_netns(_metadata);
+
+	nr_server = get_nprocs();
+	ASSERT_LE(2, nr_server);
+
+	if (NR_CLIENT_PER_SERVER_DEFAULT * nr_server < NR_PORT)
+		nr_client_per_server = NR_CLIENT_PER_SERVER_DEFAULT;
+	else
+		nr_client_per_server = NR_PORT / nr_server;
+
+	nr_client = nr_client_per_server * nr_server;
-	self->servers = malloc(sizeof(int) * NR_SERVER);
+	self->servers = malloc(sizeof(int) * nr_server);
-	for (i = 0; i < NR_SERVER; i++)
+	for (i = 0; i < nr_server; i++)
... (truncated)
```

### File: `net/netlink/af_netlink.c`

**Changed lines:**
```diff
-			vfree(skb->head);
+			vfree_atomic(skb->head);
```

### File: `net/ipv6/af_inet6.c`

**Changed lines:**
```diff
+	if (INET_PROTOSW_ICSK & answer_flags)
+		inet_init_csk_locks(sk);
+
```

### File: `arch/riscv/net/bpf_jit_comp64.c`

**Changed lines:**
```diff
+	bool is_struct_ops = flags & BPF_TRAMP_F_INDIRECT;
-	if (func_addr) {
+	if (!is_struct_ops) {
-	if (func_addr) {
+	if (!is_struct_ops) {
```

### File: `drivers/net/macsec.c`

**Changed lines:**
```diff
-	ret = skb_ensure_writable_head_tail(skb, dev);
-	if (unlikely(ret < 0)) {
-		macsec_txsa_put(tx_sa);
-		kfree_skb(skb);
-		return ERR_PTR(ret);
+	if (unlikely(skb_headroom(skb) < MACSEC_NEEDED_HEADROOM ||
+		     skb_tailroom(skb) < MACSEC_NEEDED_TAILROOM)) {
+		struct sk_buff *nskb = skb_copy_expand(skb,
+						       MACSEC_NEEDED_HEADROOM,
+						       MACSEC_NEEDED_TAILROOM,
+						       GFP_ATOMIC);
+		if (likely(nskb)) {
+			consume_skb(skb);
+			skb = nskb;
+		} else {
+			macsec_txsa_put(tx_sa);
+			kfree_skb(skb);
+			return ERR_PTR(-ENOMEM);
+		}
+	} else {
+		skb = skb_unshare(skb, GFP_ATOMIC);
+		if (!skb) {
+			macsec_txsa_put(tx_sa);
+			return ERR_PTR(-ENOMEM);
+		}
```

### File: `drivers/net/hyperv/netvsc_drv.c`

**Changed lines:**
```diff
-MODULE_PARM_DESC(ring_size, "Ring buffer size (# of pages)");
+MODULE_PARM_DESC(ring_size, "Ring buffer size (# of 4K pages)");
-	netvsc_ring_bytes = ring_size * PAGE_SIZE;
+	netvsc_ring_bytes = VMBUS_RING_SIZE(ring_size * 4096);
```

### File: `tools/testing/selftests/net/config`

**Changed lines:**
```diff
+CONFIG_BONDING=m
+CONFIG_BRIDGE_VLAN_FILTERING=y
+CONFIG_CRYPTO_CHACHA20POLY1305=m
+CONFIG_INET_DIAG=y
+CONFIG_IP_GRE=m
+CONFIG_IPV6_GRE=m
+CONFIG_IPV6_SEG6_LWTUNNEL=y
+CONFIG_L2TP_ETH=m
+CONFIG_L2TP_IP=m
+CONFIG_L2TP=m
+CONFIG_L2TP_V3=y
+CONFIG_MACSEC=m
+CONFIG_MACVLAN=y
+CONFIG_MACVTAP=y
+CONFIG_MPLS=y
+CONFIG_MPTCP=y
+CONFIG_NET_ACT_GACT=m
+CONFIG_NET_CLS_BASIC=m
+CONFIG_NET_CLS_U32=m
+CONFIG_NET_IPGRE_DEMUX=m
+CONFIG_NET_IPGRE=m
+CONFIG_NET_SCH_FQ_CODEL=m
+CONFIG_NET_SCH_HTB=m
+CONFIG_PSAMPLE=m
+CONFIG_TCP_MD5SIG=y
+CONFIG_TLS=m
+CONFIG_TUN=y
+CONFIG_XFRM_INTERFACE=m
```

### File: `include/net/sch_generic.h`

**Changed lines:**
```diff
+	void			(*tmplt_reoffload)(struct tcf_chain *chain,
+						   bool add,
+						   flow_setup_cb_t *cb,
+						   void *cb_priv);
```

### File: `net/sched/cls_api.c`

**Changed lines:**
```diff
+		if (chain->tmplt_ops && add)
+			chain->tmplt_ops->tmplt_reoffload(chain, true, cb,
+							  cb_priv);
+		if (chain->tmplt_ops && !add)
+			chain->tmplt_ops->tmplt_reoffload(chain, false, cb,
+							  cb_priv);
-	if (!ops->tmplt_create || !ops->tmplt_destroy || !ops->tmplt_dump) {
+	if (!ops->tmplt_create || !ops->tmplt_destroy || !ops->tmplt_dump ||
+	    !ops->tmplt_reoffload) {
```

### File: `net/sched/cls_flower.c`

**Changed lines:**
```diff
+static void fl_tmplt_reoffload(struct tcf_chain *chain, bool add,
+			       flow_setup_cb_t *cb, void *cb_priv)
+{
+	struct fl_flow_tmplt *tmplt = chain->tmplt_priv;
+	struct flow_cls_offload cls_flower = {};
+
+	cls_flower.rule = flow_rule_alloc(0);
+	if (!cls_flower.rule)
+		return;
+
+	cls_flower.common.chain_index = chain->index;
+	cls_flower.command = add ? FLOW_CLS_TMPLT_CREATE :
+				   FLOW_CLS_TMPLT_DESTROY;
+	cls_flower.cookie = (unsigned long) tmplt;
+	cls_flower.rule->match.dissector = &tmplt->dissector;
+	cls_flower.rule->match.mask = &tmplt->mask;
+	cls_flower.rule->match.key = &tmplt->dummy_key;
+
+	cb(TC_SETUP_CLSFLOWER, &cls_flower, cb_priv);
+	kfree(cls_flower.rule);
+}
+
+	.tmplt_reoffload = fl_tmplt_reoffload,
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en.h`

**Changed lines:**
```diff
-int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev);
+int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev, bool create_tises);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_common.c`

**Changed lines:**
```diff
-	for (i = 0; i < MLX5_MAX_PORTS; i++)
+	for (i = 0; i < mlx5e_get_num_lag_ports(mdev); i++)
-	for (i = 0; i < MLX5_MAX_PORTS; i++) {
+	for (i = 0; i < mlx5e_get_num_lag_ports(mdev); i++) {
-int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev)
+int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev, bool create_tises)
-	err = mlx5e_create_tises(mdev, res->tisn);
-	if (err) {
-		mlx5_core_err(mdev, "alloc tises failed, %d\n", err);
-		goto err_destroy_bfreg;
+	if (create_tises) {
+		err = mlx5e_create_tises(mdev, res->tisn);
+		if (err) {
+			mlx5_core_err(mdev, "alloc tises failed, %d\n", err);
+			goto err_destroy_bfreg;
+		}
+		res->tisn_valid = true;
+
-	mlx5e_destroy_tises(mdev, res->tisn);
+	if (res->tisn_valid)
+		mlx5e_destroy_tises(mdev, res->tisn);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_main.c`

**Changed lines:**
```diff
-	err = mlx5e_create_mdev_resources(mdev);
+	err = mlx5e_create_mdev_resources(mdev, true);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/ipoib/ipoib.c`

**Changed lines:**
```diff
-		err = mlx5e_create_mdev_resources(mdev);
+		err = mlx5e_create_mdev_resources(mdev, false);
```

### File: `include/linux/mlx5/driver.h`

**Changed lines:**
```diff
+		bool			   tisn_valid;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/vport.c`

**Changed lines:**
```diff
+int mlx5_query_nic_vport_sd_group(struct mlx5_core_dev *mdev, u8 *sd_group)
+{
+	int outlen = MLX5_ST_SZ_BYTES(query_nic_vport_context_out);
+	u32 *out;
+	int err;
+
+	out = kvzalloc(outlen, GFP_KERNEL);
+	if (!out)
+		return -ENOMEM;
+
+	err = mlx5_query_nic_vport_context(mdev, 0, out);
+	if (err)
+		goto out;
+
+	*sd_group = MLX5_GET(query_nic_vport_context_out, out,
+			     nic_vport_context.sd_group);
+out:
+	kvfree(out);
+	return err;
+}
+
```

### File: `include/linux/mlx5/mlx5_ifc.h`

**Changed lines:**
```diff
-	u8	   reserved_at_60[0xd0];
+	u8	   reserved_at_60[0xa0];
+	u8	   reserved_at_100[0x1];
+	u8         sd_group[0x3];
+	u8	   reserved_at_104[0x1c];
+
+	u8	   reserved_at_120[0x10];
-	u8         reserved_at_28[0x15];
-	u8         sd_group[0x3];
+	u8         reserved_at_28[0x18];
```

### File: `include/linux/mlx5/vport.h`

**Changed lines:**
```diff
+int mlx5_query_nic_vport_sd_group(struct mlx5_core_dev *mdev, u8 *sd_group);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/ptp.c`

**Changed lines:**
```diff
-	md_buff[*md_buff_sz++] = metadata_id;
+	md_buff[(*md_buff_sz)++] = metadata_id;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tc.c`

**Changed lines:**
```diff
-					  mlx5e_rqt_size(mdev, priv->max_nch));
+					  mlx5e_rqt_size(mdev, hp->num_channels));
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tc.c`

**Changed lines:**
```diff
+
+		list_del(&peer_flow->peer_flows);
-			list_del(&peer_flow->peer_flows);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/cmd.c`

**Changed lines:**
```diff
+	unsigned long flags;
-	spin_lock_irq(&stats->lock);
+	spin_lock_irqsave(&stats->lock, flags);
-	spin_unlock_irq(&stats->lock);
+	spin_unlock_irqrestore(&stats->lock, flags);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/esw/bridge_mcast.c`

**Changed lines:**
```diff
+	rule_spec->flow_context.flags |= FLOW_CONTEXT_UPLINK_HAIRPIN_EN;
+	rule_spec->flow_context.flags |= FLOW_CONTEXT_UPLINK_HAIRPIN_EN;
+	rule_spec->flow_context.flags |= FLOW_CONTEXT_UPLINK_HAIRPIN_EN;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/fs_cmd.c`

**Changed lines:**
```diff
+	MLX5_SET(flow_context, in_flow_context, uplink_hairpin_en,
+		 !!(fte->flow_context.flags & FLOW_CONTEXT_UPLINK_HAIRPIN_EN));
```

### File: `include/linux/mlx5/fs.h`

**Changed lines:**
```diff
+	FLOW_CONTEXT_UPLINK_HAIRPIN_EN = BIT(1),
```

### File: `include/linux/mlx5/mlx5_ifc.h`

**Changed lines:**
```diff
-	u8         reserved_at_81[0x1];
+	u8         uplink_hairpin_en[0x1];
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/dr_action.c`

**Changed lines:**
```diff
+			attr.hit_gvmi = nic_dmn->drop_icm_addr >> 48;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/dr_action.c`

**Changed lines:**
```diff
-			attr.hit_gvmi = action->vport->caps->vhca_gvmi;
-			dest_action = action;
-			attr.final_icm_addr = rx_rule ?
-				action->vport->caps->icm_address_rx :
-				action->vport->caps->icm_address_tx;
+			if (unlikely(rx_rule && action->vport->caps->num == MLX5_VPORT_UPLINK)) {
+				/* can't go to uplink on RX rule - dropping instead */
+				attr.final_icm_addr = nic_dmn->drop_icm_addr;
+				attr.hit_gvmi = nic_dmn->drop_icm_addr >> 48;
+			} else {
+				attr.hit_gvmi = action->vport->caps->vhca_gvmi;
+				dest_action = action;
+				attr.final_icm_addr = rx_rule ?
+						      action->vport->caps->icm_address_rx :
+						      action->vport->caps->icm_address_tx;
+			}
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/lib/aso.c`

**Changed lines:**
```diff
-	MLX5_SET(cqc,   cqc, cq_period_mode, DIM_CQ_PERIOD_MODE_START_FROM_EQE);
+	MLX5_SET(cqc,   cqc, cq_period_mode, MLX5_CQ_PERIOD_MODE_START_FROM_EQE);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/params.c`

**Changed lines:**
```diff
-	allow_swp =
-		mlx5_geneve_tx_allowed(mdev) || !!mlx5_ipsec_device_caps(mdev);
+	allow_swp = mlx5_geneve_tx_allowed(mdev) ||
+		    (mlx5_ipsec_device_caps(mdev) & MLX5_IPSEC_CAP_CRYPTO);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_accel/ipsec.c`

**Changed lines:**
```diff
+	attrs->dir = x->xso.dir;
+
+		if (attrs->dir == XFRM_DEV_OFFLOAD_OUT)
+			goto skip_replay_window;
+
-	attrs->dir = x->xso.dir;
+skip_replay_window:
-		if (x->replay_esn && x->replay_esn->replay_window != 32 &&
+		if (x->replay_esn && x->xso.dir == XFRM_DEV_OFFLOAD_IN &&
+		    x->replay_esn->replay_window != 32 &&
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_arfs.c`

**Changed lines:**
```diff
-	in = kvzalloc(inlen, GFP_KERNEL);
-	if  (!in || !ft->g) {
-		kfree(ft->g);
-		kvfree(in);
+	if (!ft->g)
+
+	in = kvzalloc(inlen, GFP_KERNEL);
+	if (!in) {
+		err = -ENOMEM;
+		goto err_free_g;
-		goto out;
+		goto err_free_in;
-		goto out;
+		goto err_free_in;
-		goto err;
+		goto err_clean_group;
-		goto err;
+		goto err_clean_group;
-err:
+err_clean_group:
-out:
+err_free_in:
-
+err_free_g:
+	kfree(ft->g);
+	ft->g = NULL;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/fs_tt_redirect.c`

**Changed lines:**
```diff
+		ft->g = NULL;
- Correct comments for nlpid, family, udlen and udata in struct nft_table,
- Add comment for data in struct nft_set_elem.
- Add comment for flags in struct nft_ctx.
- Add comments for timeout in struct nft_set_iter, and flags is not a
- Add comments for commit, abort, estimate and gc_init in struct
- Add comments for pending_update, num_exprs, exprs and catchall_list
- Add comment for ext_len in struct nft_set_ext_tmpl.
- Add comment for inner_ops in struct nft_expr_type.
- Add comments for clone, destroy_clone, reduce, gc, offload,
- Add comments for blob_gen_0, blob_gen_1, bound, genmask, udlen, udata,
- Add comment for flags in struct nft_base_chain.
- Add comments for udlen, udata in struct nft_object.
- Add comment for type in struct nft_object_ops.
- Add comment for hook_list in struct nft_flowtable, and remove comments
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
+ *	@flags: modifiers to new request
+ *	@data: element data
- *	@flags: flags
+ *	@timeout: element timeout
- *	@NFT_LOOKUP_O_1: constant, O(1)
- *	@NFT_LOOKUP_O_LOG_N: logarithmic, O(log N)
- *	@NFT_LOOKUP_O_N: linear, O(N)
+ *	@NFT_SET_CLASS_O_1: constant, O(1)
+ *	@NFT_SET_CLASS_O_LOG_N: logarithmic, O(log N)
+ *	@NFT_SET_CLASS_O_N: linear, O(N)
+ *	@commit: commit set elements
+ *	@abort: abort set elements
+ *	@estimate: estimate the required memory size and the lookup complexity class
+ *	@gc_init: initialize garbage collection
- *	@expr: stateful expression
+ *	@pending_update: list of pending update set element
+ *	@num_exprs: numbers of exprs
+ *	@exprs: stateful expression
+ *	@catchall_list: list of catch-all set element
+ *	@ext_len: length of the expected extension(used to sanity check)
+ *	@inner_ops: inner ops, used for inner packet operation
+ *	@clone: Expression clone function
+ *	@destroy_clone: destruction clone function
- *	@type: expression type
+ *	@reduce: reduce expression
+ *	@gc: garbage collection expression
+ *	@offload: hardware offload expression
+ *	@offload_action: function to report true/false to allocate one slot or not in the flow
+ *			 offload array
+ *	@offload_stats: function to synchronize hardware stats via updating the counter expression
+ *	@type: expression type
+ *	@blob_gen_0: rule blob pointer to the current generation
+ *	@blob_gen_1: rule blob pointer to the future generation
- *	@flags: bitmask of enum nft_chain_flags
+ *	@flags: bitmask of enum NFTA_CHAIN_FLAGS
+ *	@bound: bind or not
+ *	@genmask: generation mask
+ *	@udlen: user data length
+ *	@udata: user data in the chain
+ *	@blob_next: rule blob pointer to the next in the chain
+ *	@flags: indicate the base chain disabled or not
- *	@key:  keys that identify this object
+ *	@key: keys that identify this object
+ *	@udlen: length of user data
+ *	@udata: user data
+ *	@type: pointer to object type
- *	@dev_name: array of device names
+ *	@hook_list: hook list for hooks per net_device in flowtables
- * 	@ops: array of hooks
```

### File: `net/netfilter/nft_chain_filter.c`

**Changed lines:**
```diff
+	struct nft_base_chain *basechain;
-	struct nft_table *table;
+	struct nft_table *table;
-		if (table->family != NFPROTO_NETDEV)
+		if (table->family != NFPROTO_NETDEV &&
+		    table->family != NFPROTO_INET)
+			basechain = nft_base_chain(chain);
+			if (table->family == NFPROTO_INET &&
+			    basechain->ops.hooknum != NF_INET_INGRESS)
+				continue;
+
```

### File: `net/netfilter/nft_limit.c`

**Changed lines:**
```diff
+	u64 unit, tokens, rate_with_burst;
-	u64 unit, tokens;
+	if (priv->rate == 0)
+		return -EINVAL;
+
-	priv->nsecs = unit * NSEC_PER_SEC;
-	if (priv->rate == 0 || priv->nsecs < unit)
+	if (check_mul_overflow(unit, NSEC_PER_SEC, &priv->nsecs))
-	if (priv->rate + priv->burst < priv->rate)
+	if (check_add_overflow(priv->rate, priv->burst, &rate_with_burst))
-		tokens = div64_u64(priv->nsecs, priv->rate) * priv->burst;
+		u64 tmp = div64_u64(priv->nsecs, priv->rate);
+
+		if (check_mul_overflow(tmp, priv->burst, &tokens))
+			return -EOVERFLOW;
+		u64 tmp;
+
-		tokens = div64_u64(priv->nsecs * (priv->rate + priv->burst),
-				 priv->rate);
+		if (check_mul_overflow(priv->nsecs, rate_with_burst, &tmp))
+			return -EOVERFLOW;
+
+		tokens = div64_u64(tmp, priv->rate);
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
+#define NFT_SET_MAX_ANONLEN 16
+		if (strnlen(name, NFT_SET_MAX_ANONLEN) >= NFT_SET_MAX_ANONLEN)
+			return -EINVAL;
+
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-	default:
-		switch (data->verdict.code & NF_VERDICT_MASK) {
-		case NF_ACCEPT:
-		case NF_DROP:
-		case NF_QUEUE:
-			break;
-		default:
-			return -EINVAL;
-		}
-		fallthrough;
+	case NF_ACCEPT:
+	case NF_DROP:
+	case NF_QUEUE:
+		break;
+	default:
+		return -EINVAL;
```

### File: `net/netfilter/nft_compat.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_BRIDGE &&
+	    ctx->family != NFPROTO_ARP)
+		return -EOPNOTSUPP;
+
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_BRIDGE &&
+	    ctx->family != NFPROTO_ARP)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_flow_offload.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_nat.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_rt.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_socket.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_synproxy.c`

**Changed lines:**
```diff
-	case NFPROTO_BRIDGE:
-	case NFPROTO_BRIDGE:
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_tproxy.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_xfrm.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
+	/* Wait a bit for the reset to take effect */
+	udelay(10);
+
```

### File: `drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c`

**Changed lines:**
```diff
+/* Cleanup pool before actual initialization in the OS */
+static void mvpp2_bm_pool_cleanup(struct mvpp2 *priv, int pool_id)
+{
+	unsigned int thread = mvpp2_cpu_to_thread(priv, get_cpu());
+	u32 val;
+	int i;
+
+	/* Drain the BM from all possible residues left by firmware */
+	for (i = 0; i < MVPP2_BM_POOL_SIZE_MAX; i++)
+		mvpp2_thread_read(priv, thread, MVPP2_BM_PHY_ALLOC_REG(pool_id));
+
+	put_cpu();
+
+	/* Stop the BM pool */
+	val = mvpp2_read(priv, MVPP2_BM_POOL_CTRL_REG(pool_id));
+	val |= MVPP2_BM_STOP_MASK;
+	mvpp2_write(priv, MVPP2_BM_POOL_CTRL_REG(pool_id), val);
+}
+
+	if (priv->percpu_pools)
+		poolnum = mvpp2_get_nrxqs(priv) * 2;
+
+	/* Clean up the pool state in case it contains stale state */
+	for (i = 0; i < poolnum; i++)
+		mvpp2_bm_pool_cleanup(priv, i);
+
-		poolnum = mvpp2_get_nrxqs(priv) * 2;
```

### File: `tools/testing/selftests/net/rps_default_mask.sh`

**Changed lines:**
```diff
-#!/bin/sh
+#!/bin/bash
+
+	# In case there is more than 32 CPUs we need to remove commas from masks
+	rps_mask=${rps_mask//,}
+	expected_rps_mask=${expected_rps_mask//,}
```

### File: `tools/testing/selftests/drivers/net/netdevsim/udp_tunnel_nic.sh`

**Changed lines:**
```diff
+    ifconfig $NSIM_NETDEV up
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+NSIM_NETDEV=`get_netdev_name old_netdevs`
```

### File: `drivers/net/ethernet/8390/8390.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor 8390 core driver");
```

### File: `drivers/net/ethernet/8390/8390p.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor 8390 core for ISA driver");
```

### File: `drivers/net/ethernet/8390/apne.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor 8390 Amiga PCMCIA ethernet driver");
```

### File: `drivers/net/ethernet/8390/hydra.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Zorro-II Hydra 8390 ethernet driver");
```

### File: `drivers/net/ethernet/8390/stnic.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor DP83902AV ethernet driver");
```

### File: `drivers/net/ethernet/8390/zorro8390.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Zorro NS8390-based ethernet driver");
```

### File: `drivers/net/ethernet/broadcom/bcm4908_enet.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom BCM4908 Gigabit Ethernet driver");
```

### File: `drivers/net/ethernet/broadcom/bgmac-bcma-mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit BCMA MDIO helpers");
```

### File: `drivers/net/ethernet/broadcom/bgmac-bcma.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit BCMA interface driver");
```

### File: `drivers/net/ethernet/broadcom/bgmac-platform.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit platform interface driver");
```

### File: `drivers/net/ethernet/broadcom/bgmac.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit driver");
```

### File: `drivers/net/ethernet/cavium/liquidio/lio_core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Cavium LiquidIO Intelligent Server Adapter Core");
```

### File: `drivers/net/ethernet/cirrus/ep93xx_eth.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Cirrus EP93xx Ethernet driver");
```

### File: `drivers/net/ethernet/ezchip/nps_enet.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("EZchip NPS Ethernet driver");
```

### File: `drivers/net/ethernet/freescale/enetc/enetc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NXP ENETC Ethernet driver");
```

### File: `drivers/net/ethernet/freescale/fec_main.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NXP Fast Ethernet Controller (FEC) driver");
```

### File: `drivers/net/ethernet/freescale/fsl_pq_mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Freescale PQ MDIO helpers");
```

### File: `drivers/net/ethernet/litex/litex_liteeth.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("LiteX Liteeth Ethernet driver");
```

### File: `drivers/net/ethernet/marvell/octeontx2/af/mbox.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Marvell RVU NIC Mbox helpers");
```

### File: `net/xdp/xsk.c`

**Changed lines:**
```diff
-	if (err || likely(!frags))
-		goto out;
+	if (err)
+		goto err;
+	if (likely(!frags))
+		return 0;
-			return err;
+			goto err;
-out:
+	return 0;
+err:
+	xsk_buff_free(xdp);
```

### File: `drivers/net/ethernet/intel/i40e/i40e_xsk.c`

**Changed lines:**
```diff
-		first->flags = 0;
```

### File: `drivers/net/ethernet/intel/ice/ice_xsk.c`

**Changed lines:**
```diff
-			xdp_buff_clear_frags_flag(first);
```

### File: `include/net/xdp_sock_drv.h`

**Changed lines:**
```diff
+	xdp->flags = 0;
```

### File: `net/xdp/xsk_buff_pool.c`

**Changed lines:**
```diff
+	xskb->xdp.flags = 0;
```

### File: `include/net/xdp_sock_drv.h`

**Changed lines:**
```diff
+static inline void xsk_buff_del_tail(struct xdp_buff *tail)
+{
+	struct xdp_buff_xsk *xskb = container_of(tail, struct xdp_buff_xsk, xdp);
+
+	list_del(&xskb->xskb_list_node);
+}
+
+static inline struct xdp_buff *xsk_buff_get_tail(struct xdp_buff *first)
+{
+	struct xdp_buff_xsk *xskb = container_of(first, struct xdp_buff_xsk, xdp);
+	struct xdp_buff_xsk *frag;
+
+	frag = list_last_entry(&xskb->pool->xskb_list, struct xdp_buff_xsk,
+			       xskb_list_node);
+	return &frag->xdp;
+}
+
+static inline void xsk_buff_del_tail(struct xdp_buff *tail)
+{
+}
+
+static inline struct xdp_buff *xsk_buff_get_tail(struct xdp_buff *first)
+{
+	return NULL;
+}
+
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
+#include <net/xdp_sock_drv.h>
+static void bpf_xdp_shrink_data_zc(struct xdp_buff *xdp, int shrink,
+				   struct xdp_mem_info *mem_info, bool release)
+{
+	struct xdp_buff *zc_frag = xsk_buff_get_tail(xdp);
+
+	if (release) {
+		xsk_buff_del_tail(zc_frag);
+		__xdp_return(NULL, mem_info, false, zc_frag);
+	} else {
+		zc_frag->data_end -= shrink;
+	}
+}
+
+static bool bpf_xdp_shrink_data(struct xdp_buff *xdp, skb_frag_t *frag,
+				int shrink)
+{
+	struct xdp_mem_info *mem_info = &xdp->rxq->mem;
+	bool release = skb_frag_size(frag) == shrink;
+
+	if (mem_info->type == MEM_TYPE_XSK_BUFF_POOL) {
+		bpf_xdp_shrink_data_zc(xdp, shrink, mem_info, release);
+		goto out;
+	}
+
+	if (release) {
+		struct page *page = skb_frag_page(frag);
+
+		__xdp_return(page_address(page), mem_info, false, NULL);
+	}
+
+out:
+	return release;
+}
+
-
-		if (skb_frag_size(frag) == shrink) {
-			struct page *page = skb_frag_page(frag);
-
-			__xdp_return(page_address(page), &xdp->rxq->mem,
-				     false, NULL);
+		if (bpf_xdp_shrink_data(xdp, frag, shrink)) {
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx.c`

**Changed lines:**
```diff
-	rx_buf->act = ret;
-	if (unlikely(xdp_buff_has_frags(xdp)))
-		ice_set_rx_bufs_act(xdp, rx_ring, ret);
+	ice_set_rx_bufs_act(xdp, rx_ring, ret);
-		if (unlikely(xdp_buff_has_frags(xdp)))
-			ice_set_rx_bufs_act(xdp, rx_ring, ICE_XDP_CONSUMED);
+		ice_set_rx_bufs_act(xdp, rx_ring, ICE_XDP_CONSUMED);
+	/* remember frag count before XDP prog execution; bpf_xdp_adjust_tail()
+	 * can pop off frags but driver has to handle it on its own
+	 */
+	rx_ring->nr_frags = sinfo->nr_frags;
+		rx_ring->nr_frags = 0;
+			rx_ring->nr_frags = 0;
+		rx_ring->nr_frags = 0;
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx.h`

**Changed lines:**
```diff
+	u32 nr_frags;
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx_lib.h`

**Changed lines:**
```diff
- * to one before last. Last one is handled by caller of this function as it
- * is the EOP frag that is currently being processed. This function is
- * supposed to be called only when XDP buffer contains frags.
+ * to the last.
-	const struct skb_shared_info *sinfo = xdp_get_shared_info_from_buff(xdp);
-	u32 first = rx_ring->first_desc;
-	u32 nr_frags = sinfo->nr_frags;
+	u32 sinfo_frags = xdp_get_shared_info_from_buff(xdp)->nr_frags;
+	u32 nr_frags = rx_ring->nr_frags + 1;
+	u32 idx = rx_ring->first_desc;
-		buf = &rx_ring->rx_buf[first];
+		buf = &rx_ring->rx_buf[idx];
-		if (++first == cnt)
-			first = 0;
+		if (++idx == cnt)
+			idx = 0;
+	}
+
+	/* adjust pagecnt_bias on frags freed by XDP prog */
+	if (sinfo_frags < rx_ring->nr_frags && act == ICE_XDP_CONSUMED) {
+		u32 delta = rx_ring->nr_frags - sinfo_frags;
+
+		while (delta) {
+			if (idx == 0)
+				idx = cnt - 1;
+			else
+				idx--;
+			buf = &rx_ring->rx_buf[idx];
+			buf->pagecnt_bias--;
+			delta--;
+		}
```

### File: `drivers/net/ethernet/intel/i40e/i40e_txrx.c`

**Changed lines:**
```diff
-	u32 next = rx_ring->next_to_clean;
+	u32 nr_frags = xdp_get_shared_info_from_buff(xdp)->nr_frags;
+	u32 next = rx_ring->next_to_clean, i = 0;
-		if (xdp_res == I40E_XDP_CONSUMED)
-			rx_buffer->pagecnt_bias++;
-		else
+		if (xdp_res != I40E_XDP_CONSUMED)
+		else if (i++ <= nr_frags)
+			rx_buffer->pagecnt_bias++;
- * @nr_frags: number of buffers for the packet
-					  struct xdp_buff *xdp,
-					  u32 nr_frags)
+					  struct xdp_buff *xdp)
+	struct skb_shared_info *sinfo;
+	u32 nr_frags = 0;
+	if (unlikely(xdp_buff_has_frags(xdp))) {
+		sinfo = xdp_get_shared_info_from_buff(xdp);
+		nr_frags = sinfo->nr_frags;
+	}
-		struct skb_shared_info *sinfo, *skinfo = skb_shinfo(skb);
+		struct skb_shared_info *skinfo = skb_shinfo(skb);
-		sinfo = xdp_get_shared_info_from_buff(xdp);
- * @nr_frags: number of buffers for the packet
-				      struct xdp_buff *xdp,
-				      u32 nr_frags)
+				      struct xdp_buff *xdp)
+	struct skb_shared_info *sinfo;
+	u32 nr_frags;
+	if (unlikely(xdp_buff_has_frags(xdp))) {
+		sinfo = xdp_get_shared_info_from_buff(xdp);
+		nr_frags = sinfo->nr_frags;
+	}
+
-		struct skb_shared_info *sinfo;
-
-		sinfo = xdp_get_shared_info_from_buff(xdp);
-				skb = i40e_build_skb(rx_ring, xdp, nfrags);
+				skb = i40e_build_skb(rx_ring, xdp);
-				skb = i40e_construct_skb(rx_ring, xdp, nfrags);
+				skb = i40e_construct_skb(rx_ring, xdp);
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx.c`

**Changed lines:**
```diff
-	if (rx_ring->vsi->type == ICE_VSI_PF &&
-	    !xdp_rxq_info_is_reg(&rx_ring->xdp_rxq))
-		if (xdp_rxq_info_reg(&rx_ring->xdp_rxq, rx_ring->netdev,
-				     rx_ring->q_index, rx_ring->q_vector->napi.napi_id))
-			goto err;
```

### File: `drivers/net/ethernet/intel/i40e/i40e_xsk.c`

**Changed lines:**
```diff
-				   virt_to_page(xdp->data_hard_start), 0, size);
+				   virt_to_page(xdp->data_hard_start),
+				   XDP_PACKET_HEADROOM, size);
```

### File: `drivers/net/ethernet/intel/ice/ice_xsk.c`

**Changed lines:**
```diff
-				   virt_to_page(xdp->data_hard_start), 0, size);
+				   virt_to_page(xdp->data_hard_start),
+				   XDP_PACKET_HEADROOM, size);
```

### File: `drivers/net/ethernet/intel/ice/ice_base.c`

**Changed lines:**
```diff
-		if (!xdp_rxq_info_is_reg(&ring->xdp_rxq))
-			/* coverity[check_return] */
-			__xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
-					   ring->q_index,
-					   ring->q_vector->napi.napi_id,
-					   ring->vsi->rx_buf_len);
+		if (!xdp_rxq_info_is_reg(&ring->xdp_rxq)) {
+			err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+						 ring->q_index,
+						 ring->q_vector->napi.napi_id,
+						 ring->rx_buf_len);
+			if (err)
+				return err;
+		}
-			xdp_rxq_info_unreg_mem_model(&ring->xdp_rxq);
+			xdp_rxq_info_unreg(&ring->xdp_rxq);
+			err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+						 ring->q_index,
+						 ring->q_vector->napi.napi_id,
+						 ring->rx_buf_len);
+			if (err)
+				return err;
-			if (!xdp_rxq_info_is_reg(&ring->xdp_rxq))
-				/* coverity[check_return] */
-				__xdp_rxq_info_reg(&ring->xdp_rxq,
-						   ring->netdev,
-						   ring->q_index,
-						   ring->q_vector->napi.napi_id,
-						   ring->vsi->rx_buf_len);
+			if (!xdp_rxq_info_is_reg(&ring->xdp_rxq)) {
+				err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+							 ring->q_index,
+							 ring->q_vector->napi.napi_id,
+							 ring->rx_buf_len);
+				if (err)
+					return err;
+			}
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
+	if (rxq->mem.type == MEM_TYPE_XSK_BUFF_POOL)
+		xsk_buff_get_tail(xdp)->data_end += offset;
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
-	int ret;
-	if (ring->vsi->type == I40E_VSI_MAIN)
-		xdp_rxq_info_unreg_mem_model(&ring->xdp_rxq);
+	ring->rx_buf_len = vsi->rx_buf_len;
+
+	/* XDP RX-queue info only needed for RX rings exposed to XDP */
+	if (ring->vsi->type != I40E_VSI_MAIN)
+		goto skip;
+
+	if (!xdp_rxq_info_is_reg(&ring->xdp_rxq)) {
+		err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+					 ring->queue_index,
+					 ring->q_vector->napi.napi_id,
+					 ring->rx_buf_len);
+		if (err)
+			return err;
+	}
-		ring->rx_buf_len =
-		  xsk_pool_get_rx_frame_size(ring->xsk_pool);
-		ret = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
+		ring->rx_buf_len = xsk_pool_get_rx_frame_size(ring->xsk_pool);
+		err = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
-		if (ret)
-			return ret;
+		if (err)
+			return err;
-		ring->rx_buf_len = vsi->rx_buf_len;
-		if (ring->vsi->type == I40E_VSI_MAIN) {
-			ret = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
-							 MEM_TYPE_PAGE_SHARED,
-							 NULL);
-			if (ret)
-				return ret;
-		}
+		err = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
+						 MEM_TYPE_PAGE_SHARED,
+						 NULL);
+		if (err)
+			return err;
+skip:
```

### File: `drivers/net/ethernet/intel/i40e/i40e_txrx.c`

**Changed lines:**
```diff
-	int err;
-	/* XDP RX-queue info only needed for RX rings exposed to XDP */
-	if (rx_ring->vsi->type == I40E_VSI_MAIN) {
-		err = xdp_rxq_info_reg(&rx_ring->xdp_rxq, rx_ring->netdev,
-				       rx_ring->queue_index, rx_ring->q_vector->napi.napi_id);
-		if (err < 0)
-			return err;
-	}
-
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
+		xdp_rxq_info_unreg(&ring->xdp_rxq);
+		err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+					 ring->queue_index,
+					 ring->q_vector->napi.napi_id,
+					 ring->rx_buf_len);
+		if (err)
+			return err;
```

### File: `drivers/net/fjes/fjes_hw.c`

**Changed lines:**
```diff
-	if (!(hw->hw_info.req_buf))
-		return -ENOMEM;
+	if (!(hw->hw_info.req_buf)) {
+		result = -ENOMEM;
+		goto free_ep_info;
+	}
-	if (!(hw->hw_info.res_buf))
-		return -ENOMEM;
+	if (!(hw->hw_info.res_buf)) {
+		result = -ENOMEM;
+		goto free_req_buf;
+	}
-		return result;
+		goto free_res_buf;
-				return result;
+				goto free_epbuf;
-				return result;
+				goto free_epbuf;
+
+free_epbuf:
+	for (epidx = 0; epidx < hw->max_epid ; epidx++) {
+		if (epidx == hw->my_epid)
+			continue;
+		fjes_hw_free_epbuf(&hw->ep_shm_info[epidx].tx);
+		fjes_hw_free_epbuf(&hw->ep_shm_info[epidx].rx);
+	}
+	fjes_hw_free_shared_status_region(hw);
+free_res_buf:
+	kfree(hw->hw_info.res_buf);
+	hw->hw_info.res_buf = NULL;
+free_req_buf:
+	kfree(hw->hw_info.req_buf);
+	hw->hw_info.req_buf = NULL;
+free_ep_info:
+	kfree(hw->ep_shm_info);
+	hw->ep_shm_info = NULL;
+	return result;
```

### File: `tools/testing/selftests/drivers/net/bonding/bond_options.sh`

**Changed lines:**
```diff
-		prio_test "mode active-backup arp_interval 100 arp_ip_target ${g_ip4} primary eth1 primary_reselect $primary_reselect"
+		prio_test "mode $mode arp_interval 100 arp_ip_target ${g_ip4} primary eth1 primary_reselect $primary_reselect"
-		prio_test "mode active-backup arp_interval 100 ns_ip6_target ${g_ip6} primary eth1 primary_reselect $primary_reselect"
+		prio_test "mode $mode arp_interval 100 ns_ip6_target ${g_ip6} primary eth1 primary_reselect $primary_reselect"
-		prio_arp $mode
-		prio_ns $mode
+	prio_arp "active-backup"
+	prio_ns "active-backup"
```

### File: `drivers/net/ethernet/freescale/fec_main.c`

**Changed lines:**
```diff
+			netif_stop_queue(ndev);
+			netif_stop_queue(ndev);
```

### File: `drivers/net/ethernet/engleder/tsnep_main.c`

**Changed lines:**
```diff
-					 length, false);
+					 length - ETH_FCS_LEN, false);
-		xsk_buff_set_size(entry->xdp, length);
+		xsk_buff_set_size(entry->xdp, length - ETH_FCS_LEN);
```

### File: `drivers/net/ethernet/engleder/tsnep_main.c`

**Changed lines:**
```diff
+
+	/* set need wakeup flag immediately if ring is not filled completely,
+	 * first polling would be too late as need wakeup signalisation would
+	 * be delayed for an indefinite time
+	 */
+	if (xsk_uses_need_wakeup(rx->xsk_pool)) {
+		int desc_available = tsnep_rx_desc_available(rx);
+
+		if (desc_available)
+			xsk_set_rx_need_wakeup(rx->xsk_pool);
+		else
+			xsk_clear_rx_need_wakeup(rx->xsk_pool);
+	}
```

## Section 20
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=0196be12aab2dc3a3e44824045229b0e539be8fd

### Commit Message
```
[PATCH 01/15] ext2: set proper errno in error case of
 ext2_fill_super()

Set proper errno in the case of failure of
initializing percpu variables.

Link: https://lore.kernel.org/r/20191129013636.7624-1-cgxu519@mykernel.net
Signed-off-by: Chengguang Xu <cgxu519@mykernel.net>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/ext2/super.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `fs/ext2/super.c`

**Changed lines:**
```diff
+		ret = err;
```

### File: `fs/reiserfs/super.c`

**Changed lines:**
```diff
+	kfree(REISERFS_SB(s)->s_jdev);
+	kfree(sbi->s_jdev);
```

### File: `fs/reiserfs/super.c`

**Changed lines:**
```diff
-			goto error;
+			goto error_unlocked;
```

### File: `fs/quota/quotaio_v1.h`

**Changed lines:**
```diff
-	time_t dqb_btime;	/* time limit for excessive disk use */
-	time_t dqb_itime;	/* time limit for excessive inode use */
+
+	/* below fields differ in length on 32-bit vs 64-bit architectures */
+	unsigned long dqb_btime; /* time limit for excessive disk use */
+	unsigned long dqb_itime; /* time limit for excessive inode use */
```

### File: `fs/ext2/super.c`

**Changed lines:**
```diff
- 	sbi->s_groups_count = ((le32_to_cpu(es->s_blocks_count) -
- 				le32_to_cpu(es->s_first_data_block) - 1)
- 					/ EXT2_BLOCKS_PER_GROUP(sb)) + 1;
+	sbi->s_groups_count = ((le32_to_cpu(es->s_blocks_count) -
+				le32_to_cpu(es->s_first_data_block) - 1)
+					/ EXT2_BLOCKS_PER_GROUP(sb)) + 1;
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
-#define EXT_NEXT_EXTENT_ALLOCDECS	0xC0000000
+#define EXT_NEXT_EXTENT_ALLOCDESCS	0xC0000000
```

### File: `fs/udf/inode.c`

**Changed lines:**
```diff
-			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDECS, 0);
+			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDESCS, 0);
-			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDECS, 0);
+			       sb->s_blocksize | EXT_NEXT_EXTENT_ALLOCDESCS, 0);
-	       (EXT_NEXT_EXTENT_ALLOCDECS >> 30)) {
+	       (EXT_NEXT_EXTENT_ALLOCDESCS >> 30)) {
```

### File: `fs/udf/truncate.c`

**Changed lines:**
```diff
-		if (etype == (EXT_NEXT_EXTENT_ALLOCDECS >> 30)) {
+		if (etype == (EXT_NEXT_EXTENT_ALLOCDESCS >> 30)) {
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
-/* OSTA UDF 2.1.5.2 */
-#define UDF_ID_COMPLIANT "*OSTA UDF Compliant"
-
-/* OSTA UDF 2.1.5.3 */
-struct domainEntityIDSuffix {
-	uint16_t	revision;
-	uint8_t		flags;
-	uint8_t		reserved[5];
-};
-
-/* OSTA UDF 2.1.5.3 */
-#define ENTITYIDSUFFIX_FLAGS_HARDWRITEPROTECT 0
-#define ENTITYIDSUFFIX_FLAGS_SOFTWRITEPROTECT 1
-
```

### File: `fs/udf/osta_udf.h`

**Changed lines:**
```diff
-#define IS_DF_HARD_WRITE_PROTECT	0x01
-#define IS_DF_SOFT_WRITE_PROTECT	0x02
+#define DOMAIN_FLAGS_HARD_WRITE_PROTECT	0x01
+#define DOMAIN_FLAGS_SOFT_WRITE_PROTECT	0x02
+
+struct domainIdentSuffix {
+	__le16		UDFRevision;
+	uint8_t		domainFlags;
+	uint8_t		reserved[5];
+} __packed;
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	struct domainEntityIDSuffix *suffix;
+	struct domainIdentSuffix *suffix;
-	suffix = (struct domainEntityIDSuffix *)ident->identSuffix;
-	if (suffix->flags & (1 << ENTITYIDSUFFIX_FLAGS_HARDWRITEPROTECT) ||
-	    suffix->flags & (1 << ENTITYIDSUFFIX_FLAGS_SOFTWRITEPROTECT)) {
+	suffix = (struct domainIdentSuffix *)ident->identSuffix;
+	if ((suffix->domainFlags & DOMAIN_FLAGS_HARD_WRITE_PROTECT) ||
+	    (suffix->domainFlags & DOMAIN_FLAGS_SOFT_WRITE_PROTECT)) {
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
- * Copyright (c) 2001-2002  Ben Fennema <bfennema@falcon.csc.calpoly.edu>
+ * Copyright (c) 2001-2002  Ben Fennema
+ * Copyright (c) 2017-2019  Pali Rohár <pali.rohar@gmail.com>
+/**
+ * @file
+ * ECMA-167r3 defines and structure definitions
+ */
+
+/* Character sets and coding - d-characters (ECMA 167r3 1/7.2) */
+typedef uint8_t		dchars;
+
+/* Fixed-length character fields - d-string (EMCA 167r3 1/7.2.12) */
+/* Generic Descriptor */
+struct genericDesc {
+	struct tag	descTag;
+	__le32		volDescSeqNum;
+	uint8_t		reserved[492];
+} __packed;
+
-#define GP_PARTIITON_MAP_TYPE_1		0x01
+#define GP_PARTITION_MAP_TYPE_1		0x01
+#define EXTATTR_SUBTYPE			1
+#define EXT_LENGTH_MASK			0x3FFFFFFF
+#define EXT_TYPE_MASK			0xC0000000
-	dstring		componentIdent[0];
+	dchars		componentIdent[0];
```

### File: `fs/udf/osta_udf.h`

**Changed lines:**
```diff
- * This file is based on OSTA UDF(tm) 2.50 (April 30, 2003)
+ * This file is based on OSTA UDF(tm) 2.60 (March 1, 2005)
- * Copyright (c) 2001-2004  Ben Fennema <bfennema@falcon.csc.calpoly.edu>
+ * Copyright (c) 2001-2004  Ben Fennema
+ * Copyright (c) 2017-2019  Pali Rohár <pali.rohar@gmail.com>
+/**
+ * @file
+ * OSTA-UDF defines and structure definitions
+ */
+
-/* OSTA CS0 Charspec (UDF 2.50 2.1.2) */
+/* OSTA CS0 Charspec (UDF 2.60 2.1.2) */
-/* Entity Identifier (UDF 2.50 2.1.5) */
-/* Identifiers (UDF 2.50 2.1.5.2) */
+/* Entity Identifier (UDF 2.60 2.1.5) */
+/* Identifiers (UDF 2.60 2.1.5.2) */
+/* Implementation Use Extended Attribute (UDF 2.60 3.3.4.5) */
+/* Virtual Allocation Table (UDF 1.50 2.2.10) */
+/* Logical Volume Extended Information (UDF 1.50 Errata, DCN 5003, 3.3.4.5.1.3) */
+/* OS2EA (UDF 1.50 3.3.4.5.3.1) */
+/* MacUniqueIDTable (UDF 1.50 3.3.4.5.4.3) */
+/* MacResourceFork (UDF 1.50 3.3.4.5.4.4) */
+#define UDF_ID_VAT_LVEXTENSION		"*UDF VAT LVExtension"
+#define UDF_ID_OS400_DIRINFO		"*UDF OS/400 DirInfo"
-/* Identifier Suffix (UDF 2.50 2.1.5.3) */
+/* Identifier Suffix (UDF 2.60 2.1.5.3) */
-	uint8_t		reserved[6];
+	uint8_t		impUse[6];
-/* Logical Volume Integrity Descriptor (UDF 2.50 2.2.6) */
-/* Implementation Use (UDF 2.50 2.2.6.4) */
+/* Logical Volume Integrity Descriptor (UDF 2.60 2.2.6) */
+/* Implementation Use (UDF 2.60 2.2.6.4) */
-/* Implementation Use Volume Descriptor (UDF 2.50 2.2.7) */
-/* Implementation Use (UDF 2.50 2.2.7.2) */
+/* Implementation Use Volume Descriptor (UDF 2.60 2.2.7) */
+/* Implementation Use (UDF 2.60 2.2.7.2) */
-/* Virtual Partition Map (UDF 2.50 2.2.8) */
+/* Virtual Partition Map (UDF 2.60 2.2.8) */
-/* Sparable Partition Map (UDF 2.50 2.2.9) */
+/* Sparable Partition Map (UDF 2.60 2.2.9) */
-/* Metadata Partition Map (UDF 2.4.0 2.2.10) */
+/* Metadata Partition Map (UDF 2.60 2.2.10) */
-	__le32		VirtualSector[0];
+	__le32		vatEntry[0];
-/* Virtual Allocation Table (UDF 2.50 2.2.11) */
+/* Virtual Allocation Table (UDF 2.60 2.2.11) */
-	__le16		minReadRevision;
-	__le16		minWriteRevision;
-	__le16		maxWriteRevision;
+	__le16		minUDFReadRev;
... (truncated)
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	struct udf_sb_info *sbi;
+	struct udf_sb_info *sbi = UDF_SB(sb);
+	unsigned int part = sbi->s_partition;
+	int ptype = sbi->s_partmaps[part].s_partition_type;
+
+	if (ptype == UDF_METADATA_MAP25) {
+		part = sbi->s_partmaps[part].s_type_specific.s_metadata.
+							s_phys_partition_ref;
+	} else if (ptype == UDF_VIRTUAL_MAP15 || ptype == UDF_VIRTUAL_MAP20) {
+		/*
+		 * Filesystems with VAT are append-only and we cannot write to
+ 		 * them. Let's just report 0 here.
+		 */
+		return 0;
+	}
-	sbi = UDF_SB(sb);
-		if (le32_to_cpu(lvid->numOfPartitions) > sbi->s_partition) {
+		if (le32_to_cpu(lvid->numOfPartitions) > part) {
-					lvid->freeSpaceTable[sbi->s_partition]);
+					lvid->freeSpaceTable[part]);
-	map = &sbi->s_partmaps[sbi->s_partition];
+	map = &sbi->s_partmaps[part];
```

### File: `fs/udf/ecma_167.h`

**Changed lines:**
```diff
-#define ENTITYID_FLAGS_DIRTY		0x00
-#define ENTITYID_FLAGS_PROTECTED	0x01
+#define ENTITYID_FLAGS_DIRTY		0x01
+#define ENTITYID_FLAGS_PROTECTED	0x02
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	if (ident->flags & (1 << ENTITYID_FLAGS_DIRTY)) {
+	if (ident->flags & ENTITYID_FLAGS_DIRTY) {
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	    map->s_partition_type == UDF_VIRTUAL_MAP20)
+	    map->s_partition_type == UDF_VIRTUAL_MAP20 ||
+	    map->s_partition_type == UDF_METADATA_MAP25)
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	case PD_ACCESS_TYPE_REWRITABLE:
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
+	/*
+	 * Let's pretend each free block is also a free 'inode' since UDF does
+	 * not have separate preallocated table of inodes.
+	 */
```

### File: `fs/quota/quota_v2.c`

**Changed lines:**
```diff
-#define __QUOTA_V2_PARANOIA
-
```

### File: `fs/reiserfs/journal.c`

**Changed lines:**
```diff
-#define JOURNAL_WORK_ENTRY(h) (list_entry((h), struct reiserfs_journal_list, \
-                               j_working_list))
```

### File: `fs/reiserfs/procfs.c`

**Changed lines:**
```diff
-#define DJV( x ) le32_to_cpu( s_v1 -> x )
```

### File: `fs/reiserfs/stree.c`

**Changed lines:**
```diff
-/* unformatted nodes are not logged anymore, ever.  This is safe now */
-#define held_by_others(bh) (atomic_read(&(bh)->b_count) > 1)
-
-/* block can not be forgotten as it is in I/O or held by someone */
-#define block_in_use(bh) (buffer_locked(bh) || (held_by_others(bh)))
-
```

## Section 21
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=15fb05fd286ac57a0802d71624daeb5c1c2d5b07

### Commit Message
```
[PATCH] udf: Allow writing to 'Rewritable' partitions
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

UDF 2.60 standard states in section 2.2.14.2:

    A partition with Access Type 3 (rewritable) shall define a Freed
    Space Bitmap or a Freed Space Table, see 2.3.3. All other partitions
    shall not define a Freed Space Bitmap or a Freed Space Table.

    Rewritable partitions are used on media that require some form of
    preprocessing before re-writing data (for example legacy MO). Such
    partitions shall use Access Type 3.

    Overwritable partitions are used on media that do not require
    preprocessing before overwriting data (for example: CD-RW, DVD-RW,
    DVD+RW, DVD-RAM, BD-RE, HD DVD-Rewritable). Such partitions shall
    use Access Type 4.

however older versions of the standard didn't have this wording and
there are tools out there that create UDF filesystems with rewritable
partitions but that don't contain a Freed Space Bitmap or a Freed Space
Table on media that does not require pre-processing before overwriting a
block. So instead of forcing media with rewritable partition read-only,
base this decision on presence of a Freed Space Bitmap or a Freed Space
Table.

Reported-by: Pali Rohár <pali.rohar@gmail.com>
Reviewed-by: Pali Rohár <pali.rohar@gmail.com>
Fixes: b085fbe2ef7f ("udf: Fix crash during mount")
Link: https://lore.kernel.org/linux-fsdevel/20200112144735.hj2emsoy4uwsouxz@pali
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/super.c | 1 -
 1 file changed, 1 deletion(-)
```

### File: `fs/udf/super.c`

**Changed lines:**
```diff
-	case PD_ACCESS_TYPE_REWRITABLE:
```

## Section 22
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ed21c58eefa7a2f95c87c37677b51d5b480759b6

### Commit Message
```
[PATCH] fs/quota: remove unused macro

__QUOTA_V2_PARANOIA  macro is never used. better to remove it.

Link: https://lore.kernel.org/r/1579602334-57039-1-git-send-email-alex.shi@linux.alibaba.com
Signed-off-by: Alex Shi <alex.shi@linux.alibaba.com>
Cc: Jan Kara <jack@suse.com>
Cc: linux-kernel@vger.kernel.org
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/quota/quota_v2.c | 2 --
 1 file changed, 2 deletions(-)
```

### File: `fs/quota/quota_v2.c`

**Changed lines:**
```diff
-#define __QUOTA_V2_PARANOIA
-
```
