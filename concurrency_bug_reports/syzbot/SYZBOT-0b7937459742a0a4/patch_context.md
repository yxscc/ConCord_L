# Patch Context: SYZBOT-0b7937459742a0a4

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
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c

### Commit Message
```
[PATCH] Linux 6.5

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc7
+EXTRAVERSION =
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=e27090b1413ff236ca1aec26d6b022149115de2c

### Commit Message
```
[PATCH] Add linux-next specific files for 20231103

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   371 ++
 Next/Trees        |   373 ++
 Next/merge.log    | 10554 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11299 insertions(+)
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
+origin		4652b8e4f3ffa48c706ec334f048c217a7d9750d
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	586b9dcd583b6b9c0f07a9d986421e999efeb211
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
+net		efa5f1311c4998e9e6317c52bc5ee93b3a0f36df
+bpf		d84b139f53e8fa8048f16814c6b2a53d7bc15c3d
+ipsec		de5724ca38fd5e442bae9c1fab31942b6544012d
+netfilter	61e4a86600029e6e8d468d1fad6b6c749bebed19
+ipvs		a63b6622120cd03a304796dbccb80655b3a21798
+wireless	55c900477f5b3897d9038446f72a281cae0efd86
+wpan		2d1c882d4434a27a026b98b602f232c7919849c5
+rdma-fixes	94f6f0550c625fab1f373bb86a6669b45e9748b3
+sound-current	dc6e08b1a2ae262c23e14f5c259b4ca63a554e4f
+sound-asoc-fixes	5c81f752c95313e0d7e7ab148b61c7152d1a824c
+regmap-fixes	f33804f1597d750eee723170af93dac35e84b8fc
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
+Fri, 03 Nov 2023 08:10:59 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  75% (5498/7242)
+HEAD is now at ca995ce438cc Merge tag 'for-linus-6.7-rc1-tag' of git://git.kernel.org/pub/scm/linux/kernel/git/xen/tip
+Merging origin/master (4652b8e4f3ff Merge tag '6.7-rc-ksmbd-server-fixes' of git://git.samba.org/ksmbd)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating ca995ce438cc..4652b8e4f3ff
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-bus-papr-pmem      |    2 +-
+ Documentation/ABI/testing/sysfs-devices-system-cpu |    3 -
+ .../ABI/testing/sysfs-firmware-dmi-entries         |    2 +-
+ Documentation/PCI/pci-error-recovery.rst           |    4 +-
+ Documentation/admin-guide/cgroup-v2.rst            |   10 +-
+ Documentation/admin-guide/dynamic-debug-howto.rst  |    2 +-
+ Documentation/admin-guide/efi-stub.rst             |    2 +-
+ Documentation/admin-guide/hw-vuln/mds.rst          |   32 +-
+ .../hw-vuln/processor_mmio_stale_data.rst          |   13 +-
+ .../admin-guide/hw-vuln/tsx_async_abort.rst        |   33 +-
+ Documentation/admin-guide/kdump/kdump.rst          |   37 +-
+ Documentation/admin-guide/kdump/vmcoreinfo.rst     |   30 -
+ Documentation/admin-guide/kernel-parameters.txt    |    8 +-
+ Documentation/admin-guide/mm/memory-hotplug.rst    |   12 +-
+ Documentation/admin-guide/spkguide.txt             |   11 +-
+ Documentation/admin-guide/sysctl/fs.rst            |   16 +-
+ Documentation/admin-guide/sysctl/kernel.rst        |   23 +-
+ Documentation/admin-guide/sysctl/vm.rst            |    4 +-
+ Documentation/arch/ia64/aliasing.rst               |  246 ---
+ Documentation/arch/ia64/efirtc.rst                 |  144 --
+ Documentation/arch/ia64/err_inject.rst             | 1067 ---------
+ Documentation/arch/ia64/features.rst               |    3 -
+ Documentation/arch/ia64/fsys.rst                   |  303 ---
+ Documentation/arch/ia64/ia64.rst                   |   49 -
+ Documentation/arch/ia64/index.rst                  |   19 -
+ Documentation/arch/ia64/irq-redir.rst              |   80 -
+ Documentation/arch/ia64/mca.rst                    |  198 --
+ Documentation/arch/ia64/serial.rst                 |  165 --
+ Documentation/arch/index.rst                       |    5 +-
+ Documentation/{ => arch}/powerpc/associativity.rst |    0
+ Documentation/{ => arch}/powerpc/booting.rst       |    0
+ Documentation/{ => arch}/powerpc/bootwrapper.rst   |    0
+ Documentation/{ => arch}/powerpc/cpu_families.rst  |    0
+ Documentation/{ => arch}/powerpc/cpu_features.rst  |    0
+ Documentation/{ => arch}/powerpc/cxl.rst           |    0
+ Documentation/{ => arch}/powerpc/cxlflash.rst      |    2 +-
+ Documentation/{ => arch}/powerpc/dawr-power9.rst   |    0
+ Documentation/{ => arch}/powerpc/dexcr.rst         |    0
+ Documentation/{ => arch}/powerpc/dscr.rst          |    0
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20231103
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=36273e5b4e3a934c6d346c8f0b16b97e018094af

### Commit Message
```
[PATCH] udf: remove ->writepage

->writepage is a very inefficient method to write back data, and only
used through write_cache_pages or as a fallback when no ->migrate_folio
method is present.

Set ->migrate_folio to the generic buffer_head based helper, and remove
the ->writepage implementation in extfat.

Signed-off-by: Christoph Hellwig <hch@lst.de>
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/inode.c | 7 +------
 1 file changed, 1 insertion(+), 6 deletions(-)
```

### File: `fs/udf/inode.c`

**Changed lines:**
```diff
-static int udf_writepage(struct page *page, struct writeback_control *wbc)
-{
-	return block_write_full_page(page, udf_get_block, wbc);
-}
-
-	.writepage	= udf_writepage,
+	.migrate_folio	= buffer_migrate_folio,
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=6269320850097903b30be8f07a5c61d9f7592393

### Commit Message
```
[PATCH] Add linux-next specific files for 20230825

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   367 +
 Next/Trees        |   369 +
 Next/merge.log    | 17815 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 18552 insertions(+)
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
+origin		b5cc3833f13ace75e26e3f7b51cd7b6da5e9cf17
+fixes		d528014517f2b0531862c02865b9d4c908019dc4
+mm-hotfixes	1ae8f58d745fe462f87e7eaa51e3f284c14fc800
+kbuild-current	6ccbd7fd474674654019a20177c943359469103a
+arc-current	c40cad3b0aa47d6d0995637178fb6607ac3d45c1
+arm-current	6995e2de6891c724bfeb2db33d7b87775f913ad1
+arm64-fixes	2f43f549cd0b3164ea0345e59aa3958c0d243383
+arm-soc-fixes	3c78dbf251350fdf3a9dab3b9c3391fb89df208d
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	faafd6ca7e6e7100d21d3f43ec17674f36c9f843
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	922a9bd138101e3e5718f0f4d40dba68ef89bb43
+powerpc-fixes	4f3175979e62de3b929bfa54a0db4b87d36257a7
+s390-fixes	388acb471662c273d94163a8502f09668f380686
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		b5cc3833f13ace75e26e3f7b51cd7b6da5e9cf17
+bpf		23d775f12dcd23d052a4927195f15e970e27ab26
+ipsec		f3ec2b5d879ef5bbcb24678914641343cb6399a2
+netfilter	8938fc0c7e16e0868a1083deadc91b95b72ca0da
+ipvs		bfedba3b2c7793ce127680bc8f70711e05ec7a17
+wireless	b98c16107cc1647242abbd11f234c05a3a5864f6
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+sound-current	a4a6eed851bb661477654d772807d0e5aee5629c
+sound-asoc-fixes	487f7e93e349e6cae53645e32e287d009c58dc9f
+regmap-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+regulator-fixes	88a1aec4c640df73e7b0e5d50d2c6698c7ac407f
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
+crypto-current	080aa61e370b9c5cafe71cacadbfe0e72db4d6df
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
+Fri, 25 Aug 2023 08:36:27 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  47% (6210/13132)
+HEAD is now at 93f5de5f648d Merge tag 'acpi-6.5-rc8' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm
+Merging origin/master (b5cc3833f13a Merge tag 'net-6.5-rc8' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 93f5de5f648d..b5cc3833f13a
+Fast-forward (no commit created; -m option ignored)
+ .../ABI/testing/sysfs-class-led-trigger-netdev     |  20 +--
+ MAINTAINERS                                        |  10 ++
+ drivers/leds/trigger/ledtrig-netdev.c              |   8 +-
+ drivers/net/bonding/bond_alb.c                     |   6 +-
+ drivers/net/can/vxcan.c                            |   7 +-
+ drivers/net/dsa/mt7530.c                           |   4 +
+ drivers/net/dsa/mt7530.h                           |   2 +
+ drivers/net/dsa/ocelot/felix_vsc9959.c             |   3 +
+ drivers/net/ethernet/broadcom/bgmac.c              |   2 +-
+ drivers/net/ethernet/broadcom/bnx2x/bnx2x.h        |   2 +
+ drivers/net/ethernet/broadcom/bnx2x/bnx2x_cmn.c    |  21 +--
+ drivers/net/ethernet/broadcom/bnx2x/bnx2x_main.c   |  32 +++--
+ drivers/net/ethernet/broadcom/bnx2x/bnx2x_vfpf.c   |  15 +-
+ drivers/net/ethernet/broadcom/genet/bcmmii.c       |   2 +-
+ drivers/net/ethernet/broadcom/tg3.c                |   5 +-
+ .../chelsio/inline_crypto/chtls/chtls_cm.c         |   2 +-
+ drivers/net/ethernet/ibm/ibmveth.c                 |   2 +-
+ drivers/net/ethernet/intel/i40e/i40e_main.c        |   5 +-
+ drivers/net/ethernet/intel/ice/ice_base.c          |   3 +-
+ drivers/net/ethernet/intel/ice/ice_sriov.c         |   8 +-
+ drivers/net/ethernet/intel/ice/ice_vf_lib.c        |  34 ++---
+ drivers/net/ethernet/intel/ice/ice_vf_lib.h        |   1 -
+ drivers/net/ethernet/intel/ice/ice_virtchnl.c      |   1 -
+ drivers/net/ethernet/intel/igb/igb_ptp.c           |  24 ++--
+ drivers/net/ethernet/intel/igc/igc_defines.h       |   2 +-
+ .../net/ethernet/marvell/octeontx2/af/rvu_nix.c    |   3 +-
+ drivers/net/ethernet/mediatek/mtk_wed.c            |  12 +-
+ .../ethernet/mellanox/mlxsw/core_acl_flex_keys.c   |   4 +-
+ drivers/net/ethernet/mellanox/mlxsw/pci.c          |   8 +-
+ drivers/net/ethernet/mellanox/mlxsw/reg.h          |   9 --
+ .../ethernet/mellanox/mlxsw/spectrum2_mr_tcam.c    |   2 +-
+ .../mellanox/mlxsw/spectrum_acl_flex_keys.c        |   4 +-
+ drivers/net/ethernet/sfc/falcon/selftest.c         |   2 +-
+ drivers/net/ethernet/sfc/selftest.c                |   2 +-
+ drivers/net/ethernet/sfc/siena/selftest.c          |   2 +-
+ drivers/net/ipvlan/ipvlan_main.c                   |   3 +-
+ drivers/net/mdio/mdio-bitbang.c                    |   4 +-
+ drivers/net/phy/phy.c                              |  11 +-
+ drivers/net/phy/sfp-bus.c                          |  10 ++
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230825
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=123212f53f3e394c1ae69a58c05dfdda56fec8c6

### Commit Message
```
[PATCH] Add linux-next specific files for 20230707

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  365 ++++++
 Next/Trees        |  367 ++++++
 Next/merge.log    | 2779 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 3512 insertions(+)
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
+origin		a452483508d7b70b0f6c69e249ec0b3ea2330b5c
+fixes		d528014517f2b0531862c02865b9d4c908019dc4
+mm-hotfixes	6a0cd1a3b0aac0ad6d4323655637f815b246388c
+kbuild-current	c17414a273b81fe4e34e11d69fc30cc8b1431614
+arc-current	30a0b95b1335e12efef89dd78518ed3e4a71a763
+arm-current	2b951b0efbaa6c805854b60c11f08811054d50cd
+arm64-fixes	0e2aba694866b451db0932a6706683c48379134c
+arm-soc-fixes	6722e46513e0af8e2fff4698f7cb78bc50a9f13f
+davinci-current	ac9a78681b921877518763ba0e89202254349d1b
+drivers-memory-fixes	ac9a78681b921877518763ba0e89202254349d1b
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	4055eabe04a26f5d113b5a02588b20b5e166a753
+powerpc-fixes	6995e2de6891c724bfeb2db33d7b87775f913ad1
+s390-fixes	ad3d770b83afffd10abf624ec80c408254343a20
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		ceb20a3cc52611cb84d164f03e466f64b4ed9fb4
+bpf		496720b7cfb6574a8f6f4d434f23e3d1e6cfaeb9
+ipsec		d1e0e61d617ba17aa516db707aa871387566bbf7
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		1a7d09a737a09297e77d9cd575cfe7d1bd14aad9
+wireless	f1a0898b5d6a77d332d036da03bad6fa9770de5b
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	45a3e24f65e90a047bef86f927ebdc4c710edaa1
+sound-current	89dbb335cb6a627a4067bc42caa09c8bc3326d40
+sound-asoc-fixes	f186c31c04a04730bac6a986933542011294b2b0
+regmap-fixes	c8e796895e2310b6130e7577248da1d771431a77
+regulator-fixes	701c1cef8e02ec910fede638b02a7506608450a4
+spi-fixes	d0e1c60318ac4ab2c5e275773696a9937ffe98a6
+pci-current	ac9a78681b921877518763ba0e89202254349d1b
+driver-core.current	fe1de55167963a1c0ebe1579e37a8a41495f0a81
+tty.current	fe1de55167963a1c0ebe1579e37a8a41495f0a81
+usb.current	fe1de55167963a1c0ebe1579e37a8a41495f0a81
+usb-serial-fixes	45a3e24f65e90a047bef86f927ebdc4c710edaa1
+phy		9561de3a55bed6bdd44a12820ba81ec416e705a7
+staging.current	fe1de55167963a1c0ebe1579e37a8a41495f0a81
+iio-fixes	c57fa0037024c92c2ca34243e79e857da5d2c0a9
+counter-current	9b53a13422162feac7c7ee58e5bc0e0a80a41963
+char-misc.current	fe1de55167963a1c0ebe1579e37a8a41495f0a81
+soundwire-fixes	858fd168a95c5b9669aac8db6c14a9aeab446375
+thunderbolt-fixes	6995e2de6891c724bfeb2db33d7b87775f913ad1
+input-current	2479191c30fe90c368fd6c8842e9846959466ccd
+crypto-current	d3dccb0a487d065ce097e565d9ca8ae85d892a55
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	dbcf76390eb9a65d5d0c37b0cd57335218564e37
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	e14fd2af7a1d621c167dad761f729135a7a76ff4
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
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf.git#master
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
+Fri, 07 Jul 2023 08:33:18 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 73a3fcdaa732 Merge tag 'f2fs-for-6.5-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs
+Merging origin/master (a452483508d7 Merge tag 's390-6.5-2' of git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 73a3fcdaa732..a452483508d7
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-class-net-qmi      |   2 +-
+ .../devicetree/bindings/dma/stericsson,dma40.yaml  |  36 +-
+ .../devicetree/bindings/dma/ti/k3-bcdma.yaml       |  30 +-
+ .../bindings/dma/xilinx/xlnx,zynqmp-dpdma.yaml     |   6 +
+ .../bindings/phy/brcm,brcmstb-usb-phy.yaml         |   4 +-
+ .../devicetree/bindings/phy/brcm,kona-usb2-phy.txt |  15 -
+ .../bindings/phy/brcm,kona-usb2-phy.yaml           |  36 ++
+ .../devicetree/bindings/phy/cdns,salvo-phy.yaml    |   6 +
+ .../bindings/phy/fsl,imx8mq-usb-phy.yaml           |  47 ++
+ .../devicetree/bindings/phy/fsl,mxs-usbphy.yaml    | 128 ++++
+ .../devicetree/bindings/phy/intel,combo-phy.yaml   |   2 +-
+ .../bindings/phy/mixel,mipi-dsi-phy.yaml           |   9 -
+ .../devicetree/bindings/phy/mxs-usb-phy.txt        |  33 -
+ .../devicetree/bindings/phy/qcom,edp-phy.yaml      |   3 +
+ .../bindings/phy/qcom,ipq8074-qmp-pcie-phy.yaml    |   2 +-
+ .../bindings/phy/qcom,msm8996-qmp-ufs-phy.yaml     |  18 +-
+ .../bindings/phy/qcom,msm8996-qmp-usb3-phy.yaml    |  27 -
+ .../devicetree/bindings/phy/qcom,qusb2-phy.yaml    |   3 +-
+ .../bindings/phy/qcom,sa8775p-dwmac-sgmii-phy.yaml |  55 ++
+ .../bindings/phy/qcom,sc8280xp-qmp-ufs-phy.yaml    |   4 +-
+ .../phy/qcom,sc8280xp-qmp-usb3-uni-phy.yaml        |  65 +-
+ .../phy/qcom,sc8280xp-qmp-usb43dp-phy.yaml         |  51 ++
+ .../devicetree/bindings/phy/qcom,usb-hs-phy.yaml   |   5 +-
+ .../bindings/phy/qcom,usb-snps-femto-v2.yaml       |   1 +
+ .../devicetree/bindings/usb/qcom,dwc3.yaml         |  21 +
+ .../bindings/watchdog/xlnx,versal-wwdt.yaml        |  50 ++
+ Documentation/networking/af_xdp.rst                |   9 +
+ .../device_drivers/cellular/qualcomm/rmnet.rst     |   7 +-
+ Documentation/process/maintainer-netdev.rst        |   7 +-
+ MAINTAINERS                                        |   6 +-
+ arch/arc/mm/init.c                                 |   2 +-
+ arch/arm/boot/dts/st/spear1310.dtsi                |   2 +-
+ arch/arm/boot/dts/st/spear1340.dtsi                |   2 +-
+ arch/arm/boot/dts/st/stih407-family.dtsi           |   2 +-
+ arch/arm/boot/dts/st/stih407-pinctrl.dtsi          |  10 +-
+ arch/arm/boot/dts/st/stm32f429-disco.dts           |   2 +-
+ arch/arm/boot/dts/st/stm32f746-pinctrl.dtsi        |   2 +-
+ arch/arm/boot/dts/st/stm32f769-pinctrl.dtsi        |   2 +-
+ arch/arm/boot/dts/st/stm32h7-pinctrl.dtsi          |   6 +-
+ arch/arm/boot/dts/st/stm32mp15-pinctrl.dtsi        |   4 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230707
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8dba31b0a826e691949cd4fdfa5c30defaac8c5

### Commit Message
```
[PATCH] KEYS: asymmetric: Copy sig and digest in
 public_key_verify_signature()

Commit ac4e97abce9b8 ("scatterlist: sg_set_buf() argument must be in linear
mapping") checks that both the signature and the digest reside in the
linear mapping area.

However, more recently commit ba14a194a434c ("fork: Add generic vmalloced
stack support") made it possible to move the stack in the vmalloc area,
which is not contiguous, and thus not suitable for sg_set_buf() which needs
adjacent pages.

Always make a copy of the signature and digest in the same buffer used to
store the key and its parameters, and pass them to sg_init_one(). Prefer it
to conditionally doing the copy if necessary, to keep the code simple. The
buffer allocated with kmalloc() is in the linear mapping area.

Cc: stable@vger.kernel.org # 4.9.x
Fixes: ba14a194a434 ("fork: Add generic vmalloced stack support")
Link: https://lore.kernel.org/linux-integrity/Y4pIpxbjBdajymBJ@sol.localdomain/
Suggested-by: Eric Biggers <ebiggers@kernel.org>
Signed-off-by: Roberto Sassu <roberto.sassu@huawei.com>
Reviewed-by: Eric Biggers <ebiggers@google.com>
Tested-by: Stefan Berger <stefanb@linux.ibm.com>
---
 crypto/asymmetric_keys/public_key.c | 38 ++++++++++++++++-------------
 1 file changed, 21 insertions(+), 17 deletions(-)
```

### File: `crypto/asymmetric_keys/public_key.c`

**Changed lines:**
```diff
-	struct scatterlist src_sg[2];
+	struct scatterlist src_sg;
-	char *key, *ptr;
+	char *buf, *ptr;
+	size_t buf_len;
-	key = kmalloc(pkey->keylen + sizeof(u32) * 2 + pkey->paramlen,
-		      GFP_KERNEL);
-	if (!key)
+	buf_len = max_t(size_t, pkey->keylen + sizeof(u32) * 2 + pkey->paramlen,
+			sig->s_size + sig->digest_size);
+
+	buf = kmalloc(buf_len, GFP_KERNEL);
+	if (!buf)
-	memcpy(key, pkey->key, pkey->keylen);
-	ptr = key + pkey->keylen;
+	memcpy(buf, pkey->key, pkey->keylen);
+	ptr = buf + pkey->keylen;
-		ret = crypto_akcipher_set_priv_key(tfm, key, pkey->keylen);
+		ret = crypto_akcipher_set_priv_key(tfm, buf, pkey->keylen);
-		ret = crypto_akcipher_set_pub_key(tfm, key, pkey->keylen);
+		ret = crypto_akcipher_set_pub_key(tfm, buf, pkey->keylen);
-		goto error_free_key;
+		goto error_free_buf;
-			goto error_free_key;
+			goto error_free_buf;
-	sg_init_table(src_sg, 2);
-	sg_set_buf(&src_sg[0], sig->s, sig->s_size);
-	sg_set_buf(&src_sg[1], sig->digest, sig->digest_size);
-	akcipher_request_set_crypt(req, src_sg, NULL, sig->s_size,
+	memcpy(buf, sig->s, sig->s_size);
+	memcpy(buf + sig->s_size, sig->digest, sig->digest_size);
+
+	sg_init_one(&src_sg, buf, sig->s_size + sig->digest_size);
+	akcipher_request_set_crypt(req, &src_sg, NULL, sig->s_size,
-error_free_key:
-	kfree(key);
+error_free_buf:
+	kfree(buf);
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ad5c60d66016e544c51ed98635a74073f761f45d

### Commit Message
```
[PATCH] Add linux-next specific files for 20240119

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  373 ++++
 Next/Trees        |  375 ++++
 Next/merge.log    | 4917 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5666 insertions(+)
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
+origin		b0d326da462e20285236e11e4cbc32085de9f363
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	da864b7c9eb39fe4468f5cdb001df350e2a03cb6
+kbuild-current	753547de0daecbdbd1af3618987ddade325d9aaa
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	3c0696076aad60a2f04c019761921954579e1b0e
+arm-soc-fixes	643fe70e7bcdcc9e2d96952f7fc2bab56385cce5
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	d2441d3e8c0c076d0a2e705fa235c76869a85140
+s390-fixes	3d940bb1818325142e6764bff788cbf95b9afb54
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		925781a471d8156011e8f8c1baf61bbe020dac55
+bpf		35ac085a94efe82d906d3a812612d432aa267cbe
+ipsec		1982a2a02c9197436d4a8ea12f66bafab53f16a0
+netfilter	d6938c1c76c64f42363d0d1f051e1b4641c2ad40
+ipvs		b29be0ca8e816119ccdf95cc7d7c7be9bde005f1
+wireless	bcbc84af1183c8cf3d1ca9b78540c2185cd85e7f
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	a39b6ac3781d46ba18193c9dbb2110f31e9bffe9
+sound-current	fb3c007fde80d9d3b4207943e74c150c9116cead
+sound-asoc-fixes	6db342158dbd819be53f6955109fa67f399526b8
+regmap-fixes	fea88064445a59584460f7f67d102b6e5fc1ca1d
+regulator-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+spi-fixes	fc70d643a2f6678cbe0f5c86433c1aeb4d613fcc
+pci-current	0ee2030af4e3e0a9cd26dfaa8c2f935beffa91d1
+driver-core.current	2cc14f52aeb78ce3f29677c2de1f06c0e91471ab
+tty.current	a39b6ac3781d46ba18193c9dbb2110f31e9bffe9
+usb.current	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+usb-serial-fixes	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+phy		2a9c713825b3127ece11984abf973672c9779518
+staging.current	98b1cc82c4affc16f5598d4fa14b1858671b2263
+iio-fixes	45ad6eb5f557edda196d79f536b4cc4e5705f0f5
+counter-current	a39b6ac3781d46ba18193c9dbb2110f31e9bffe9
+char-misc.current	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+soundwire-fixes	393cae5f32d640b9798903702018a48c7a45e59f
+thunderbolt-fixes	0dd3ee31125508cd67f7e7172247f05b7fd1753a
+input-current	58f65f9db7e0de366a5a115c2e2c0703858bba69
+crypto-current	9aedd10fe38418319bd8ed55dc68a40ec04aaa05
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	4ee632c82d2dbb9e2dcc816890ef182a151cbd99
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
+Fri, 19 Jan 2024 08:46:50 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 82fd5ee9d8a5 Merge tag 'for-linus-6.8-rc1-tag' of git://git.kernel.org/pub/scm/linux/kernel/git/xen/tip
+Merging origin/master (b0d326da462e Merge tag 'sched-urgent-2024-01-18' of git://git.kernel.org/pub/scm/linux/kernel/git/tip/tip)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 82fd5ee9d8a5..b0d326da462e
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |    7 +-
+ CREDITS                                            |    8 +
+ Documentation/ABI/testing/sysfs-bus-cdx            |    7 +
+ .../ABI/testing/sysfs-bus-coresight-devices-tmc    |   16 +
+ .../ABI/testing/sysfs-bus-coresight-devices-tpdm   |  159 ++
+ Documentation/ABI/testing/sysfs-bus-i3c            |   15 +
+ Documentation/ABI/testing/sysfs-bus-iio            |   42 +-
+ .../ABI/testing/sysfs-class-led-trigger-netdev     |   39 +
+ .../ABI/testing/sysfs-class-led-trigger-tty        |   56 +
+ Documentation/ABI/testing/sysfs-firmware-initrd    |    8 +
+ Documentation/ABI/testing/sysfs-nvmem-cells        |   21 +
+ Documentation/PCI/boot-interrupts.rst              |    2 +-
+ Documentation/PCI/msi-howto.rst                    |    2 +-
+ Documentation/admin-guide/acpi/cppc_sysfs.rst      |    2 +-
+ Documentation/admin-guide/devices.txt              |    3 +
+ Documentation/admin-guide/kernel-parameters.txt    |    8 +-
+ Documentation/admin-guide/pm/amd-pstate.rst        |    2 +-
+ Documentation/admin-guide/sysrq.rst                |   11 +-
+ Documentation/arch/arm64/silicon-errata.rst        |   10 +
+ .../bindings/arm/qcom,coresight-tpdm.yaml          |   20 +
+ .../bindings/connector/usb-connector.yaml          |  124 +-
+ .../devicetree/bindings/iio/adc/adi,ad7091r5.yaml  |   82 +-
+ .../bindings/iio/adc/maxim,max34408.yaml           |  139 ++
+ .../bindings/iio/adc/qcom,spmi-iadc.yaml           |    8 +-
+ .../bindings/iio/adc/qcom,spmi-rradc.yaml          |    2 +-
+ .../bindings/iio/adc/qcom,spmi-vadc.yaml           |    9 +-
+ .../bindings/iio/adc/ti,palmas-gpadc.yaml          |   15 -
+ .../bindings/iio/amplifiers/adi,hmc425a.yaml       |    4 +
+ .../bindings/iio/chemical/aosong,ags02ma.yaml      |   47 +
+ .../devicetree/bindings/iio/dac/adi,ad5791.yaml    |    5 +
+ .../bindings/iio/dac/microchip,mcp4821.yaml        |   86 +
+ .../bindings/iio/humidity/ti,hdc3020.yaml          |   55 +
+ .../devicetree/bindings/iio/imu/adi,adis16460.yaml |    4 +
+ .../devicetree/bindings/iio/imu/adi,adis16475.yaml |    4 +
+ .../devicetree/bindings/iio/imu/bosch,bmi323.yaml  |   77 +
+ .../bindings/iio/light/liteon,ltr390.yaml          |   56 +
+ .../bindings/iio/light/vishay,veml6075.yaml        |   39 +
+ .../bindings/iio/pressure/honeywell,hsc030pa.yaml  |  142 ++
+ .../iio/pressure/honeywell,mprls0025pa.yaml        |    2 -
+ .../bindings/iio/temperature/melexis,mlx90632.yaml |   19 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240119
```
