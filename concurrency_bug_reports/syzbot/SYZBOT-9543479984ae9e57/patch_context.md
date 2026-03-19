# Patch Context: SYZBOT-9543479984ae9e57

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=62913ae96de747091c4dacd06d158e7729c1a76d

### Commit Message
```
[PATCH] ext4, jbd2: add an optimized bmap for the journal inode

The generic bmap() function exported by the VFS takes locks and does
checks that are not necessary for the journal inode.  So allow the
file system to set a journal-optimized bmap function in
journal->j_bmap.

Reported-by: syzbot+9543479984ae9e576000@syzkaller.appspotmail.com
Link: https://syzkaller.appspot.com/bug?id=e4aaa78795e490421c79f76ec3679006c8ff4cf0
Signed-off-by: Theodore Ts'o <tytso@mit.edu>
---
 fs/ext4/super.c      | 23 +++++++++++++++++++++++
 fs/jbd2/journal.c    |  9 ++++++---
 include/linux/jbd2.h |  8 ++++++++
 3 files changed, 37 insertions(+), 3 deletions(-)
```

### File: `fs/ext4/super.c`

**Changed lines:**
```diff
+static int ext4_journal_bmap(journal_t *journal, sector_t *block)
+{
+	struct ext4_map_blocks map;
+	int ret;
+
+	if (journal->j_inode == NULL)
+		return 0;
+
+	map.m_lblk = *block;
+	map.m_len = 1;
+	ret = ext4_map_blocks(NULL, journal->j_inode, &map, 0);
+	if (ret <= 0) {
+		ext4_msg(journal->j_inode->i_sb, KERN_CRIT,
+			 "journal bmap failed: block %llu ret %d\n",
+			 *block, ret);
+		jbd2_journal_abort(journal, ret ? ret : -EIO);
+		return ret;
+	}
+	*block = map.m_pblk;
+	return 0;
+}
+
+	journal->j_bmap = ext4_journal_bmap;
```

### File: `fs/jbd2/journal.c`

**Changed lines:**
```diff
-	sector_t block = 0;
+	sector_t block = blocknr;
-	if (journal->j_inode) {
-		block = blocknr;
+	if (journal->j_bmap) {
+		err = journal->j_bmap(journal, &block);
+		if (err == 0)
+			*retp = block;
+	} else if (journal->j_inode) {
```

### File: `include/linux/jbd2.h`

**Changed lines:**
```diff
+
+	/**
+	 * @j_bmap:
+	 *
+	 * Bmap function that should be used instead of the generic
+	 * VFS bmap function.
+	 */
+	int (*j_bmap)(struct journal_s *journal, sector_t *block);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git/commit/?id=b2e40d36d351b6bc36b0e1834b415120b60bd97e

### Commit Message
```
[PATCH] ext4, jbd2: add an optimized bmap for the journal inode

The generic bmap() function exported by the VFS takes locks and does
checks that are not necessary for the journal inode.  So allow the
file system to set a journal-optimized bmap function in
journal->j_bmap.

The also has the benefit of avoiding some false positives by DEPT.

Signed-off-by: Theodore Ts'o <tytso@mit.edu>
---
 fs/ext4/super.c      | 23 +++++++++++++++++++++++
 fs/jbd2/journal.c    |  9 ++++++---
 include/linux/jbd2.h |  8 ++++++++
 3 files changed, 37 insertions(+), 3 deletions(-)
```

### File: `fs/ext4/super.c`

**Changed lines:**
```diff
+static int ext4_journal_bmap(journal_t *journal, sector_t *block)
+{
+	struct ext4_map_blocks map;
+	int ret;
+
+	if (journal->j_inode == NULL)
+		return 0;
+
+	map.m_lblk = *block;
+	map.m_len = 1;
+	ret = ext4_map_blocks(NULL, journal->j_inode, &map, 0);
+	if (ret <= 0) {
+		ext4_msg(journal->j_inode->i_sb, KERN_CRIT,
+			 "journal bmap failed: block %llu ret %d\n",
+			 *block, ret);
+		jbd2_journal_abort(journal, ret ? ret : -EIO);
+		return ret;
+	}
+	*block = map.m_pblk;
+	return 0;
+}
+
+	journal->j_bmap = ext4_journal_bmap;
```

### File: `fs/jbd2/journal.c`

**Changed lines:**
```diff
-	sector_t block = 0;
+	sector_t block = blocknr;
-	if (journal->j_inode) {
-		block = blocknr;
+	if (journal->j_bmap) {
+		err = journal->j_bmap(journal, &block);
+		if (err == 0)
+			*retp = block;
+	} else if (journal->j_inode) {
```

### File: `include/linux/jbd2.h`

**Changed lines:**
```diff
+
+	/**
+	 * @j_bmap:
+	 *
+	 * Bmap function that should be used instead of the generic
+	 * VFS bmap function.
+	 */
+	int (*j_bmap)(struct journal_s *journal, sector_t *block);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ca688bff68bc6ae3257c304e8f721d8ff9cb599d

### Commit Message
```
[PATCH] Add linux-next specific files for 20220808

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  358 +++
 Next/Trees        |  360 +++
 Next/merge.log    | 6112 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 6831 insertions(+)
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
+origin		3bc1bc0b59d04e997db25b84babf459ca1cd80b7
+fixes		4a57a8400075bc5287c5c877702c68aeae2a033d
+mm-hotfixes	b2f4c6e295317a2fe8ec73a50131cf29171fe37f
+kbuild-current	32346491ddf24599decca06190ebca03ff9de7f8
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	ec85bd369fd2bfaed6f45dd678706429d4f75b48
+arm64-fixes	410982303772993a86bb7a9cfa7ece34522b2636
+arm-soc-fixes	879bcfc4e5369c39f3199e13a188424d4fae8aa4
+drivers-memory-fixes	1332661e09304b7b8e84e5edc11811ba08d12abe
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	3d7cb6b04c3f3115719235cc6866b10326de34cd
+s390-fixes	918e75f77af7d2e049bb70469ec0a2c12782d96a
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		ac0dbed9ba4c38ed9b5fd3a43ee4bc1f48901a34
+bpf		62d468e5e10012e8b67d066ba7bac0a8afdc3cee
+ipsec		6aa811acdb76facca0b705f4e4c1d948ccb6af8b
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		677fb7525331375ba2f90f4bc94a80b9b6e697a3
+wireless	11052589cf5c0bab3b4884d423d5f60c38fcf25d
+rdma-fixes	cc0315564d6eec91c716d314b743321be24c70b3
+sound-current	666d3b612f91dab4a6616586dc99d2e43f07f52d
+sound-asoc-fixes	f16e5a31c0a9c3196c6809302f9b5254f307b4d9
+regmap-fixes	3f05010f243be06478a9b11cfce0ce994f5a0890
+regulator-fixes	b0de7fa706506bf0591037908376351beda8c5d6
+spi-fixes	4188e495dd660f21ab4fc316ae313d22f089820e
+pci-current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+driver-core.current	b2a88c212e652e94f1e4b635910972ac57ba4e97
+tty.current	ff6992735ade75aae3e35d16b17da1008d753d28
+usb.current	b2a88c212e652e94f1e4b635910972ac57ba4e97
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	ff6992735ade75aae3e35d16b17da1008d753d28
+phy		f2906aa863381afb0015a9eb7fefad885d4e5a56
+staging.current	b2a88c212e652e94f1e4b635910972ac57ba4e97
+iio-fixes	b3e6b165f59fe4d84c2a790027d5442393f1871b
+counter-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+char-misc.current	1612c382ffbdf1f673caec76502b1c00e6d35363
+soundwire-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+thunderbolt-fixes	3d7cb6b04c3f3115719235cc6866b10326de34cd
+input-current	8bb5e7f4dcd9b9ef22a3ea25c9066a8a968f12dd
+crypto-current	af5d35b83f642399c719ea9a8599a13b8a0c4167
+vfio-fixes	afe4e376ac5d568367b447ca90c12858d0935b86
+kselftest-fixes	9b4d5c01eb234f66a15a746b1c73e10209edb199
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	607a48c78e6b427b0b684d24e61c19e846ad65d6
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	0fddf9ad06fd9f439f137139861556671673e31c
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
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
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
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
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
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+counter-fixes	git	https://gitlab.com/vilhelmgray/counter.git#fixes-togreg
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
+Mon, 08 Aug 2022 08:18:30 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at b2a88c212e65 Merge tag 'xfs-5.20-merge-6' of git://git.kernel.org/pub/scm/fs/xfs/xfs-linux
+Merging origin/master (3bc1bc0b59d0 Merge tag '5.20-rc-smb3-client-fixes-part1' of git://git.samba.org/sfrench/cifs-2.6)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating b2a88c212e65..3bc1bc0b59d0
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |     3 +-
+ Documentation/ABI/testing/procfs-smaps_rollup      |     1 +
+ .../testing/sysfs-bus-event_source-devices-caps    |    18 +
+ Documentation/ABI/testing/sysfs-kernel-mm-ksm      |     2 +-
+ Documentation/ABI/testing/sysfs-kernel-slab        |     4 +-
+ Documentation/admin-guide/cgroup-v2.rst            |    31 +-
+ Documentation/admin-guide/kernel-parameters.txt    |    90 +-
+ Documentation/admin-guide/mm/concepts.rst          |     2 +-
+ Documentation/admin-guide/mm/damon/index.rst       |     3 +-
+ Documentation/admin-guide/mm/damon/lru_sort.rst    |   294 +
+ Documentation/admin-guide/mm/damon/reclaim.rst     |     8 +-
+ Documentation/admin-guide/mm/damon/usage.rst       |    10 +-
+ Documentation/admin-guide/mm/index.rst             |     1 +
+ Documentation/admin-guide/mm/shrinker_debugfs.rst  |   135 +
+ Documentation/admin-guide/sysctl/kernel.rst        |    12 +
+ Documentation/admin-guide/sysctl/vm.rst            |     7 +-
+ Documentation/core-api/bus-virt-phys-mapping.rst   |   220 -
+ Documentation/core-api/dma-api-howto.rst           |    14 -
+ Documentation/core-api/dma-api.rst                 |    14 +
+ Documentation/core-api/index.rst                   |     3 +-
+ Documentation/dev-tools/kmemleak.rst               |     1 -
+ .../bindings/dsp/mediatek,mt8186-dsp.yaml          |    91 +
+ .../bindings/dsp/mediatek,mt8195-dsp.yaml          |    10 +-
+ .../devicetree/bindings/iommu/arm,smmu.yaml        |     1 +
+ .../devicetree/bindings/iommu/mediatek,iommu.yaml  |    17 +
+ .../devicetree/bindings/leds/backlight/common.yaml |     2 +-
+ .../bindings/leds/backlight/gpio-backlight.yaml    |     2 +-
+ .../bindings/leds/backlight/led-backlight.yaml     |     2 +-
+ .../bindings/leds/backlight/lm3630a-backlight.yaml |     2 +-
+ .../bindings/leds/backlight/pwm-backlight.yaml     |     2 +-
+ .../leds/backlight/richtek,rt4831-backlight.yaml   |     5 +
+ Documentation/devicetree/bindings/mfd/da9063.txt   |   114 -
+ .../devicetree/bindings/mfd/dlg,da9063.yaml        |   132 +
+ .../devicetree/bindings/mfd/mps,mp2629.yaml        |     4 +-
+ Documentation/devicetree/bindings/mfd/mt6397.txt   |     8 +-
+ .../devicetree/bindings/mfd/qcom,tcsr.txt          |    24 -
+ .../devicetree/bindings/mfd/qcom,tcsr.yaml         |    50 +
+ .../devicetree/bindings/mfd/qcom-pm8xxx.yaml       |     2 +-
+ .../devicetree/bindings/mfd/st,stm32-lptimer.yaml  |    28 +-
+ .../devicetree/bindings/mfd/st,stm32-timers.yaml   |    37 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220808
```
