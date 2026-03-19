# Patch Context: SYZBOT-f91c29a5d5a01ada

## Section 1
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

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ab57716449b3438c0136f6f412a2e59e0cf037a9

### Commit Message
```
[PATCH] Add linux-next specific files for 20231102

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   371 ++
 Next/Trees        |   373 ++
 Next/merge.log    | 15385 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16130 insertions(+)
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
+origin		ca995ce438cc641c47d4b8e4abeb1878a3d07c5f
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	61d400771a4613be23e0946bb64ada660ac6d64a
+kbuild-current	8a749fd1a8720d4619c91c8b6e7528c0a355c0aa
+arc-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+arm-current	2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+arm64-fixes	4785aa8028536c2be656d22c74ec1995b97056f3
+arm-soc-fixes	736a4aad8a9fdcf577ffa33b33df240c67557af8
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	03191fb3db3d2585725bcffe0356d12fcfd27c4c
+powerpc-fixes	47b8def9358c5eb888e78b24b7e5b7f2e2e97b8e
+s390-fixes	c1ae1c59c8c6e0b66a718308c623e0cb394dab6b
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		55c900477f5b3897d9038446f72a281cae0efd86
+bpf		c17cda15cc86e65e9725641daddcd7a63cc9ad01
+ipsec		de5724ca38fd5e442bae9c1fab31942b6544012d
+netfilter	53798666648af3aa0dd512c2380576627237a800
+ipvs		a63b6622120cd03a304796dbccb80655b3a21798
+wireless	55c900477f5b3897d9038446f72a281cae0efd86
+wpan		2d1c882d4434a27a026b98b602f232c7919849c5
+rdma-fixes	94f6f0550c625fab1f373bb86a6669b45e9748b3
+sound-current	dc6e08b1a2ae262c23e14f5c259b4ca63a554e4f
+sound-asoc-fixes	ed2232d49187cebc007ecf4e6374069b11ab3219
+regmap-fixes	0ec7731655de196bc1e4af99e495b38778109d22
+regulator-fixes	bc00d9f3813a40bc2d854ae0edab14c6b43a3219
+spi-fixes	c3aa5cb264a38ae9bbcce32abca4c155af0456df
+pci-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+driver-core.current	8a749fd1a8720d4619c91c8b6e7528c0a355c0aa
+tty.current	58720809f52779dc0f08e53e54b014209d13eebb
+usb.current	05d3ef8bba77c1b5f98d941d8b2d4aeab8118ef1
+usb-serial-fixes	52480e1f1a259c93d749ba3961af0bffedfe7a7a
+phy		05d3ef8bba77c1b5f98d941d8b2d4aeab8118ef1
+staging.current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+iio-fixes	bce3ab29a6c0ce0071d06d99bd8dc943cd3d1e8e
+counter-current	58720809f52779dc0f08e53e54b014209d13eebb
+char-misc.current	2af9b20dbb39f6ebf9b9b6c090271594627d818e
+soundwire-fixes	58720809f52779dc0f08e53e54b014209d13eebb
+thunderbolt-fixes	ec4405ed92036f5bb487b5c2f9a28f9e36a3e3d5
+input-current	5c15c60e7be615f05a45cd905093a54b11f461bc
+crypto-current	a312e07a65fb598ed239b940434392721385c722
+vfio-fixes	c777b11d34e0f47dbbc4b018ef65ad030f2b283a
+kselftest-fixes	cf5a103c98a6fb9ee3164334cb5502df6360749b
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	58720809f52779dc0f08e53e54b014209d13eebb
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
+Thu, 02 Nov 2023 08:14:10 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  50% (5815/11434)
+HEAD is now at 5a6a09e97199 Merge tag 'cgroup-for-6.7' of git://git.kernel.org/pub/scm/linux/kernel/git/tj/cgroup
+Merging origin/master (ca995ce438cc Merge tag 'for-linus-6.7-rc1-tag' of git://git.kernel.org/pub/scm/linux/kernel/git/xen/tip)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 5a6a09e97199..ca995ce438cc
+Fast-forward (no commit created; -m option ignored)
+ .../ABI/testing/debugfs-driver-habanalabs          |    82 +-
+ .../ABI/testing/sysfs-class-firmware-attributes    |    30 +
+ Documentation/ABI/testing/sysfs-driver-habanalabs  |    64 +-
+ Documentation/accel/qaic/qaic.rst                  |    10 +
+ .../admin-guide/laptops/thinkpad-acpi.rst          |    20 +
+ Documentation/admin-guide/perf/ampere_cspmu.rst    |    29 +
+ Documentation/admin-guide/perf/index.rst           |     1 +
+ Documentation/admin-guide/sysctl/net.rst           |     1 +
+ Documentation/arch/arm64/cpu-feature-registers.rst |     2 +
+ Documentation/arch/arm64/elf_hwcaps.rst            |     9 +
+ Documentation/arch/x86/amd_hsmp.rst                |    18 +
+ Documentation/bpf/libbpf/program_types.rst         |    10 +
+ Documentation/bpf/prog_flow_dissector.rst          |     2 +-
+ .../bpf/standardization/instruction-set.rst        |     8 +
+ Documentation/devicetree/bindings/Makefile         |     2 +-
+ .../devicetree/bindings/arm/arm,coresight-cti.yaml |    34 +-
+ Documentation/devicetree/bindings/arm/cpus.yaml    |     1 +
+ .../bindings/arm/mediatek/mediatek,mt7622-wed.yaml |     1 +
+ Documentation/devicetree/bindings/arm/psci.yaml    |     1 +
+ .../clock/amlogic,s4-peripherals-clkc.yaml         |    96 +
+ .../bindings/clock/amlogic,s4-pll-clkc.yaml        |    49 +
+ .../devicetree/bindings/clock/qcom,hfpll.txt       |     3 +
+ .../devicetree/bindings/clock/qcom,rpmhcc.yaml     |     1 +
+ .../devicetree/bindings/clock/qcom,sm4450-gcc.yaml |    55 +
+ .../bindings/clock/qcom,sm8450-camcc.yaml          |     8 +-
+ .../bindings/clock/renesas,rzg2l-cpg.yaml          |     1 +
+ .../bindings/cpufreq/cpufreq-qcom-hw.yaml          |     4 +
+ .../bindings/cpufreq/qcom-cpufreq-nvmem.yaml       |     8 +-
+ .../bindings/devfreq/event/rockchip,dfi.yaml       |    74 +
+ .../bindings/devfreq/event/rockchip-dfi.txt        |    18 -
+ .../bindings/display/bridge/analogix,anx7814.yaml  |     1 +
+ .../display/bridge/fsl,imx93-mipi-dsi.yaml         |   115 +
+ .../bindings/display/ilitek,ili9486.yaml           |     4 -
+ .../bindings/display/lvds-data-mapping.yaml        |    84 +
+ .../devicetree/bindings/display/lvds.yaml          |    77 +-
+ .../bindings/display/mediatek/mediatek,dp.yaml     |     2 +
+ .../bindings/display/mediatek/mediatek,dsi.yaml    |     1 +
+ .../bindings/display/msm/dp-controller.yaml        |     1 +
+ .../devicetree/bindings/display/msm/gmu.yaml       |    47 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20231102
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0bb80ecc33a8fb5a682236443c1e740d5c917d1d

### Commit Message
```
[PATCH] Linux 6.6-rc1

---
 Makefile | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-PATCHLEVEL = 5
+PATCHLEVEL = 6
-EXTRAVERSION =
+EXTRAVERSION = -rc1
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=21e80f3841c01aeaf32d7aee7bbc87b3db1aa0c6

### Commit Message
```
[PATCH 1/7] module: Clarify documentation of module_param_call()

Commit 9bbb9e5a3310 ("param: use ops in struct kernel_param, rather than
get and set fns directly") added the comment that module_param_call()
was deprecated, during a large scale refactoring to bring sanity to type
casting back then. In 2017 following more cleanups, it became useful
again as it wraps a common pattern of creating an ops struct for a
given get/set pair:

  b2f270e87473 ("module: Prepare to convert all module_param_call() prototypes")
  ece1996a21ee ("module: Do not paper over type mismatches in module_param_call()")

        static const struct kernel_param_ops __param_ops_##name = \
                { .flags = 0, .set = _set, .get = _get }; \
        __module_param_call(MODULE_PARAM_PREFIX, \
                            name, &__param_ops_##name, arg, perm, -1, 0)

        __module_param_call(MODULE_PARAM_PREFIX, name, ops, arg, perm, -1, 0)

Many users of module_param_cb() appear to be almost universally
open-coding the same thing that module_param_call() does now. Don't
discourage[1] people from using module_param_call(): clarify the comment
to show that module_param_cb() is useful if you repeatedly use the same
pair of get/set functions.

[1] https://lore.kernel.org/lkml/202308301546.5C789E5EC@keescook/

Cc: Luis Chamberlain <mcgrof@kernel.org>
Cc: Johan Hovold <johan@kernel.org>
Cc: Jessica Yu <jeyu@kernel.org>
Cc: Sagi Grimberg <sagi@grimberg.me>
Cc: Nick Desaulniers <ndesaulniers@gooogle.com>
Cc: Miguel Ojeda <ojeda@kernel.org>
Cc: Joe Perches <joe@perches.com>
Cc: linux-modules@vger.kernel.org
Reviewed-by: Miguel Ojeda <ojeda@kernel.org>
Signed-off-by: Kees Cook <keescook@chromium.org>
Signed-off-by: Luis Chamberlain <mcgrof@kernel.org>
---
 include/linux/moduleparam.h | 6 +++++-
 1 file changed, 5 insertions(+), 1 deletion(-)
```

### File: `include/linux/moduleparam.h`

**Changed lines:**
```diff
-/* Obsolete - use module_param_cb() */
+/*
+ * Useful for describing a set/get pair used only once (i.e. for this
+ * parameter). For repeated set/get pairs (i.e. the same struct
+ * kernel_param_ops), use module_param_cb() instead.
+ */
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-F:	include/linux/module.h
+F:	include/linux/module*.h
```

### File: `kernel/module/decompress.c`

**Changed lines:**
```diff
-	s.workspace = kmalloc(zlib_inflate_workspacesize(), GFP_KERNEL);
+	s.workspace = vmalloc(zlib_inflate_workspacesize());
-	kfree(s.workspace);
+	vfree(s.workspace);
```

### File: `include/linux/module_symbol.h`

**Changed lines:**
```diff
-static inline int is_mapping_symbol(const char *str)
+static inline bool is_mapping_symbol(const char *str)
```

### File: `scripts/mod/modpost.c`

**Changed lines:**
```diff
-static inline int is_valid_name(struct elf_info *elf, Elf_Sym *sym)
+static inline bool is_valid_name(struct elf_info *elf, Elf_Sym *sym)
-		return 0;
+		return false;
```

### File: `kernel/module/stats.c`

**Changed lines:**
```diff
- *     used to read the kernel module userspace wants us to read before we
+ *     to read the kernel module userspace wants us to read before we
```

### File: `kernel/module/sysfs.c`

**Changed lines:**
```diff
-	struct bin_attribute attrs[];
+	struct bin_attribute attrs[] __counted_by(notes);
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d9a434fa0c12ed5f7afe1e9dd30003ab5d059b85

### Commit Message
```
[PATCH] scsi: core: Fix warning in scsi_alloc_sgtables()

As explained in SG_IO howto[1]:

"If iovec_count is non-zero then 'dxfer_len' should be equal to the sum of
iov_len lengths. If not, the minimum of the two is the transfer length."

When iovec_count is non-zero and dxfer_len is zero, the sg_io() just
genarated a null bio, and finally caused a warning below. To fix it, skip
generating a bio for this request if dxfer_len is zero.

[1] https://tldp.org/HOWTO/SCSI-Generic-HOWTO/x198.html

WARNING: CPU: 2 PID: 3643 at drivers/scsi/scsi_lib.c:1032 scsi_alloc_sgtables+0xc7d/0xf70 drivers/scsi/scsi_lib.c:1032
Modules linked in:

CPU: 2 PID: 3643 Comm: syz-executor397 Not tainted
5.17.0-rc3-syzkaller-00316-gb81b1829e7e3 #0
Hardware name: QEMU Standard PC (Q35 + ICH9, 2009), BIOS 1.14.0-204/01/2014
RIP: 0010:scsi_alloc_sgtables+0xc7d/0xf70 drivers/scsi/scsi_lib.c:1032
Code: e7 fc 31 ff 44 89 f6 e8 c1 4e e7 fc 45 85 f6 0f 84 1a f5 ff ff e8
93 4c e7 fc 83 c5 01 0f b7 ed e9 0f f5 ff ff e8 83 4c e7 fc <0f> 0b 41
   bc 0a 00 00 00 e9 2b fb ff ff 41 bc 09 00 00 00 e9 20 fb
RSP: 0018:ffffc90000d07558 EFLAGS: 00010293
RAX: 0000000000000000 RBX: ffff88801bfc96a0 RCX: 0000000000000000
RDX: ffff88801c876000 RSI: ffffffff849060bd RDI: 0000000000000003
RBP: 0000000000000000 R08: 0000000000000000 R09: 0000000000000000
R10: ffffffff849055b9 R11: 0000000000000000 R12: ffff888012b8c000
R13: ffff88801bfc9580 R14: 0000000000000000 R15: ffff88801432c000
FS:  00007effdec8e700(0000) GS:ffff88802cc00000(0000)
knlGS:0000000000000000
CS:  0010 DS: 0000 ES: 0000 CR0: 0000000080050033
CR2: 00007effdec6d718 CR3: 00000000206d6000 CR4: 0000000000150ee0
DR0: 0000000000000000 DR1: 0000000000000000 DR2: 0000000000000000
DR3: 0000000000000000 DR6: 00000000fffe0ff0 DR7: 0000000000000400
Call Trace:
 <TASK>
 scsi_setup_scsi_cmnd drivers/scsi/scsi_lib.c:1219 [inline]
 scsi_prepare_cmd drivers/scsi/scsi_lib.c:1614 [inline]
 scsi_queue_rq+0x283e/0x3630 drivers/scsi/scsi_lib.c:1730
 blk_mq_dispatch_rq_list+0
```

### File: `drivers/scsi/scsi_ioctl.c`

**Changed lines:**
```diff
-	if (hdr->iovec_count) {
+	if (hdr->iovec_count && hdr->dxfer_len) {
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5bd7ef53ffe5ca580e93e74eb8c81ed191ddc4bd

### Commit Message
```
[PATCH] fix ufs_get_locked_folio() breakage

filemap_lock_folio() returns ERR_PTR(-ENOENT) if the thing is not
in cache - not NULL like find_lock_page() used to.

Fixes: 5fb7bd50b351 "ufs: add ufs_get_locked_folio and ufs_put_locked_folio"
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 fs/ufs/util.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/ufs/util.c`

**Changed lines:**
```diff
-	if (!folio) {
+	if (IS_ERR(folio)) {
```
