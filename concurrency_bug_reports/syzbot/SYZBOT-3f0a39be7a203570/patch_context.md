# Patch Context: SYZBOT-3f0a39be7a203570

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=67908bf6954b7635d33760ff6dfc189fc26ccc89

### Commit Message
```
[PATCH] Add linux-next specific files for 20240304

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   371 ++
 Next/Trees        |   373 ++
 Next/merge.log    | 13749 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14494 insertions(+)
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
+origin		90d35da658da8cff0d4ecbb5113f5fac9d00eb72
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	dc8c3f1a099d8224f067c4ff3054b86394ee97c9
+kbuild-current	b401b621758e46812da61fa58a67c3fd8d91de0d
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	6613476e225e090cc9aad49be7fa504e290dd33d
+arm64-fixes	d7b77a0d565b048cb0808fa8a4fb031352b22a01
+arm-soc-fixes	dcb8e53e339e534eecfd86fb21674d7eef7380eb
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+sophgo-fixes	41bccc98fb7931d63d03f326a746ac4d429c1dd3
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	e8a7824856def1c8608401b0d7d05566d6e81c95
+powerpc-fixes	380cb2f4df78433f64847cbc655fad2650e4769c
+s390-fixes	5ef1dc40ffa6a6cb968b0fdc43c3a61727a9e950
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		1c61728be22c1cb49c1be88693e72d8c06b1c81e
+bpf		dced881ead78e4d6add3735d02a9186ba2415630
+ipsec		1a807e46aa93ebad1dfbed4f82dc3bf779423a6e
+netfilter	6523cf516c55db164f8f73306027b1caebb5628e
+ipvs		6523cf516c55db164f8f73306027b1caebb5628e
+wireless	413dafc8170fcb925fb17af8842f06af305f8e0b
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	eb5c7465c3240151cd42a55c7ace9da0026308a1
+sound-current	642b02b45de51a36f2f3ec9a3584a4df6212b315
+sound-asoc-fixes	f8b0127aca8c60826e7354e504a12d4a46b1c3bb
+regmap-fixes	2f0dbb24f78a333433a2b875c0b76bf55c119cd4
+regulator-fixes	e5d40e9afd84cec01cdbbbfe62d52f89959ab3ee
+spi-fixes	6415c7fe7cf420fa469095a34d9153f991391116
+pci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+driver-core.current	b401b621758e46812da61fa58a67c3fd8d91de0d
+tty.current	1581dafaf0d34bc9c428a794a22110d7046d186d
+usb.current	014bcf41d946b36a8f0b8e9b5d9529efbb822f49
+usb-serial-fixes	54be6c6c5ae8e0d93a6c4641cb7528eb0b6ba478
+phy		d4c08d8b23b22807c712208cd05cb047e92e7672
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	11dadb631007324c7a8bcb2650eda88ed2b9eed0
+counter-current	c83ccdc9586b3e9882da9e27507c046751999d59
+char-misc.current	da85c25cdb6780b9bb5585c443272d3cd5920981
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	d3d17e23d1a0d1f959b4fa55b35f1802d9c584fa
+input-current	4255447ad34c5c3785fcdcf76cfa0271d6e5ed39
+crypto-current	c0afb6b88fbbc177fa322a835f874be217bffe45
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b54761f6e9773350c0d1fb8e1e5aacaba7769d0f
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	df2515a17914ecfc2a0594509deaf7fcb8d191ac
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
+arm-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/rmk/linux.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 04 Mar 2024 08:53:51 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  57% (5418/9472)
+HEAD is now at 87adedeba51a Merge tag 'net-6.8-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net
+Merging origin/master (90d35da658da Linux 6.8-rc7)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 87adedeba51a..90d35da658da
+Fast-forward (no commit created; -m option ignored)
+ MAINTAINERS                                        |  31 +--
+ Makefile                                           |   2 +-
+ arch/powerpc/include/asm/rtas.h                    |   4 +-
+ arch/powerpc/kernel/rtas.c                         |   9 +-
+ arch/powerpc/platforms/pseries/iommu.c             | 156 ++++++++++-----
+ arch/riscv/Kconfig                                 |   1 -
+ arch/riscv/include/asm/csr.h                       |   2 +
+ arch/riscv/include/asm/ftrace.h                    |   5 +
+ arch/riscv/include/asm/hugetlb.h                   |   2 +
+ arch/riscv/include/asm/hwcap.h                     |   2 +
+ arch/riscv/include/asm/pgalloc.h                   |  20 +-
+ arch/riscv/include/asm/pgtable-64.h                |   2 +-
+ arch/riscv/include/asm/pgtable.h                   |   6 +-
+ arch/riscv/include/asm/suspend.h                   |   1 +
+ arch/riscv/include/asm/vmalloc.h                   |  61 +-----
+ arch/riscv/kernel/Makefile                         |   2 +
+ arch/riscv/kernel/cpufeature.c                     |  31 ++-
+ arch/riscv/kernel/return_address.c                 |  48 +++++
+ arch/riscv/kernel/suspend.c                        |   4 +
+ arch/riscv/mm/hugetlbpage.c                        |   2 +
+ arch/x86/kernel/cpu/common.c                       |   4 +-
+ arch/x86/kernel/cpu/intel.c                        | 178 +++++++++--------
+ arch/x86/kernel/e820.c                             |   8 +-
+ drivers/dma/dw-edma/dw-edma-v0-core.c              |  17 ++
+ drivers/dma/dw-edma/dw-hdma-v0-core.c              |  39 ++--
+ drivers/dma/dw-edma/dw-hdma-v0-regs.h              |   2 +-
+ drivers/dma/fsl-edma-common.c                      |   2 +-
+ drivers/dma/fsl-edma-common.h                      |   5 +-
+ drivers/dma/fsl-edma-main.c                        |   4 +-
+ drivers/dma/fsl-qdma.c                             |  40 ++--
+ drivers/dma/idxd/cdev.c                            |   2 +-
+ drivers/dma/idxd/debugfs.c                         |   2 +-
+ drivers/dma/idxd/idxd.h                            |   1 -
+ drivers/dma/idxd/init.c                            |  15 +-
+ drivers/dma/idxd/irq.c                             |   3 +-
+ drivers/dma/ptdma/ptdma-dmaengine.c                |   2 -
+ drivers/firewire/core-card.c                       |  14 +-
+ drivers/firmware/efi/capsule-loader.c              |   2 +-
+ drivers/gpio/gpio-74x164.c                         |   4 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240304
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=445a555e0623387fa9b94e68e61681717e70200a

### Commit Message
```
[PATCH] Add linux-next specific files for 20240209

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  370 ++
 Next/Trees        |  372 ++
 Next/merge.log    | 8281 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9024 insertions(+)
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
+origin		047371968ffc470769f541d6933e262dc7085456
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	3a3ea018991ae4488b5252e03ffc9cae78cd59f5
+kbuild-current	41b9fb381a486360b2daaec0c7480f8e3ff72bc7
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	c7767f5c43df2c453af4651d1f58f489e3eb4ac1
+arm-soc-fixes	1b5af823d703ee183ffdde188aaf584ab93eea19
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+sophgo-fixes	41bccc98fb7931d63d03f326a746ac4d429c1dd3
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	1c57b9f63ab34f01b8c73731cc0efacb5a9a2f16
+s390-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		63e4b9d693e0f8c28359c7ea81e1ee510864c37b
+bpf		577e4432f3ac810049cb7e6b71f4d96ec7c6e894
+ipsec		983a73da1f996faee9997149eb05b12fa7bd8cbf
+netfilter	5a8cdf6fd860ac5e6d08d72edbcecee049a7fec4
+ipvs		5a8cdf6fd860ac5e6d08d72edbcecee049a7fec4
+wireless	b7198383ef2debe748118996f627452281cf27d7
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	fdfa083549de5d50ebf7f6811f33757781e838c0
+sound-current	fddab35fd064414c677e9488c4fb3a1f67725d37
+sound-asoc-fixes	d7332c4a4f1a7d16f054c6357fb65c597b6a86a7
+regmap-fixes	7011b51f13b391ee06708bb1f82653a2953f8cfc
+regulator-fixes	46d5baf046abeffcb3754321fbc2551027fe7de9
+spi-fixes	c712c05e46c8ce550842951e9e2606e24dbf0475
+pci-current	67057f48df79a3d73683385f521215146861684b
+driver-core.current	3ca8fbabcceb8bfe44f7f50640092fd8f1de375c
+tty.current	7be50f2e8f20fc2299069b28dea59a28e3abe20a
+usb.current	b55fe36efc22f1f1c8f69e1cdf12c9f5d6ca371e
+usb-serial-fixes	54be6c6c5ae8e0d93a6c4641cb7528eb0b6ba478
+phy		734550d60cdf634299f0eac7f7fe15763ed990bb
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	4cb81840d8f29b66d9d05c6d7f360c9560f7e2f4
+counter-current	6613476e225e090cc9aad49be7fa504e290dd33d
+char-misc.current	51c161008e0429eb40f78eff703bc5b8bfd572db
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	ec4d82f855ce332de26fe080892483de98cc1a19
+input-current	4255447ad34c5c3785fcdcf76cfa0271d6e5ed39
+crypto-current	24c890dd712f6345e382256cae8c97abb0406b70
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b54761f6e9773350c0d1fb8e1e5aacaba7769d0f
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	9ba17defd9edd87970b701085402bc8ecc3a11d4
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
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 09 Feb 2024 08:27:16 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  81% (4247/5238)
+HEAD is now at 547ab8fc4cb0 Merge tag 'loongarch-fixes-6.8-2' of git://git.kernel.org/pub/scm/linux/kernel/git/chenhuacai/linux-loongson
+Merging origin/master (047371968ffc Merge tag 'v6.8-p3' of git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 547ab8fc4cb0..047371968ffc
+Fast-forward (no commit created; -m option ignored)
+ arch/riscv/mm/tlbflush.c     |  2 +-
+ crypto/algif_hash.c          |  5 +++--
+ crypto/cbc.c                 |  3 +++
+ drivers/crypto/ccp/sev-dev.c | 10 ++++++++--
+ 4 files changed, 15 insertions(+), 5 deletions(-)
+Merging fixes/fixes (2dde18cd1d8f Linux 6.5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (3a3ea018991a mm/swap: fix race when skipping swapcache)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ .mailmap                                        |  2 +
+ MAINTAINERS                                     |  2 +-
+ arch/arm/mm/fault.c                             |  2 +
+ fs/hugetlbfs/inode.c                            | 19 +++++--
+ fs/nilfs2/file.c                                |  8 ++-
+ fs/nilfs2/recovery.c                            |  7 +--
+ fs/nilfs2/segment.c                             |  8 +--
+ fs/proc/array.c                                 | 66 ++++++++++++++-----------
+ fs/xfs/scrub/xfile.c                            |  5 ++
+ include/linux/pagemap.h                         | 14 ++++++
+ include/linux/swap.h                            |  5 ++
+ kernel/exit.c                                   | 10 ++--
+ kernel/sys.c                                    | 54 ++++++++++++--------
+ mm/damon/core.c                                 | 15 ++++--
+ mm/damon/sysfs-schemes.c                        |  2 +-
+ mm/madvise.c                                    |  1 +
+ mm/memcontrol.c                                 | 56 +++++++++++++--------
+ mm/memory-failure.c                             |  3 ++
+ mm/memory.c                                     | 15 ++++++
+ mm/swap.h                                       |  5 ++
+ mm/swap_state.c                                 | 10 ++--
+ mm/swapfile.c                                   | 13 +++++
+ mm/userfaultfd.c                                | 14 +++---
+ mm/zswap.c                                      | 19 +++----
+ tools/testing/selftests/core/close_range_test.c |  1 +
+ tools/testing/selftests/mm/uffd-unit-tests.c    |  6 +++
+ 26 files changed, 247 insertions(+), 115 deletions(-)
+Merging kbuild-current/fixes (41b9fb381a48 Merge tag 'net-6.8-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240209
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=456561ba8e495e9320c1f304bf1cd3d1043cbe7b

### Commit Message
```
[PATCH] Bluetooth: hci_conn: Only do ACL connections sequentially
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Pretty much all bluetooth chipsets only support paging a single device at
a time, and if they don't reject a secondary "Create Connection" request
while another is still ongoing, they'll most likely serialize those
requests in the firware.

With commit 4c67bc74f016 ("[Bluetooth] Support concurrent connect
requests") we started adding some serialization of our own in case the
adapter returns "Command Disallowed" HCI error.

This commit was using the BT_CONNECT2 state for the serialization, this
state is also used for a few more things (most notably to indicate we're
waiting for an inquiry to cancel) and therefore a bit unreliable. Also
not all BT firwares would respond with "Command Disallowed" on too many
connection requests, some will also respond with "Hardware Failure"
(BCM4378), and others will error out later and send a "Connect Complete"
event with error "Rejected Limited Resources" (Marvell 88W8897).

We can clean things up a bit and also make the serialization more reliable
by using our hci_sync machinery to always do "Create Connection" requests
in a sequential manner.

This is very similar to what we're already doing for establishing LE
connections, and it works well there.

Note that this causes a test failure in mgmt-tester (test "Pair Device
- Power off 1") because the hci_abort_conn_sync() changes the error we
return on timeout of the "Create Connection". We'll fix this on the
mgmt-tester side by adjusting the expected error for the test.

Signed-off-by: Jonas Dreßler <verdre@v0yd.nl>
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 include/net/bluetooth/hci.h      |  1 +
 include/net/bluetooth/hci_sync.h |  3 ++
 net/bluetooth/hci_conn.c         | 69 ++++---------------------------
 net/bluetooth/hci_sync.c         | 70 ++++++++++++++++++++++++++++++++
 4 files changed, 83 ins
```

### File: `include/net/bluetooth/hci.h`

**Changed lines:**
```diff
+#define HCI_ACL_CONN_TIMEOUT	msecs_to_jiffies(20000)	/* 20 seconds */
```

### File: `include/net/bluetooth/hci_sync.h`

**Changed lines:**
```diff
+
+int hci_acl_create_connection_sync(struct hci_dev *hdev,
+				   struct hci_conn *conn);
```

### File: `net/bluetooth/hci_conn.c`

**Changed lines:**
```diff
-static void hci_acl_create_connection(struct hci_conn *conn)
-{
-	struct hci_dev *hdev = conn->hdev;
-	struct inquiry_entry *ie;
-	struct hci_cp_create_conn cp;
-
-	BT_DBG("hcon %p", conn);
-
-	/* Many controllers disallow HCI Create Connection while it is doing
-	 * HCI Inquiry. So we cancel the Inquiry first before issuing HCI Create
-	 * Connection. This may cause the MGMT discovering state to become false
-	 * without user space's request but it is okay since the MGMT Discovery
-	 * APIs do not promise that discovery should be done forever. Instead,
-	 * the user space monitors the status of MGMT discovering and it may
-	 * request for discovery again when this flag becomes false.
-	 */
-	if (test_bit(HCI_INQUIRY, &hdev->flags)) {
-		/* Put this connection to "pending" state so that it will be
-		 * executed after the inquiry cancel command complete event.
-		 */
-		conn->state = BT_CONNECT2;
-		hci_send_cmd(hdev, HCI_OP_INQUIRY_CANCEL, 0, NULL);
-		return;
-	}
-
-	conn->state = BT_CONNECT;
-	conn->out = true;
-	conn->role = HCI_ROLE_MASTER;
-
-	conn->attempt++;
-
-	conn->link_policy = hdev->link_policy;
-
-	memset(&cp, 0, sizeof(cp));
-	bacpy(&cp.bdaddr, &conn->dst);
-	cp.pscan_rep_mode = 0x02;
-
-	ie = hci_inquiry_cache_lookup(hdev, &conn->dst);
-	if (ie) {
-		if (inquiry_entry_age(ie) <= INQUIRY_ENTRY_AGE_MAX) {
-			cp.pscan_rep_mode = ie->data.pscan_rep_mode;
-			cp.pscan_mode     = ie->data.pscan_mode;
-			cp.clock_offset   = ie->data.clock_offset |
-					    cpu_to_le16(0x8000);
-		}
-
-		memcpy(conn->dev_class, ie->data.dev_class, 3);
-	}
-
-	cp.pkt_type = cpu_to_le16(conn->pkt_type);
... (truncated)
```

### File: `net/bluetooth/hci_sync.c`

**Changed lines:**
```diff
+
+static int __hci_acl_create_connection_sync(struct hci_dev *hdev, void *data)
+{
+	struct hci_conn *conn = data;
+	struct inquiry_entry *ie;
+	struct hci_cp_create_conn cp;
+	int err;
+
+	/* Many controllers disallow HCI Create Connection while it is doing
+	 * HCI Inquiry. So we cancel the Inquiry first before issuing HCI Create
+	 * Connection. This may cause the MGMT discovering state to become false
+	 * without user space's request but it is okay since the MGMT Discovery
+	 * APIs do not promise that discovery should be done forever. Instead,
+	 * the user space monitors the status of MGMT discovering and it may
+	 * request for discovery again when this flag becomes false.
+	 */
+	if (test_bit(HCI_INQUIRY, &hdev->flags)) {
+		err = __hci_cmd_sync_status(hdev, HCI_OP_INQUIRY_CANCEL, 0,
+					    NULL, HCI_CMD_TIMEOUT);
+		if (err)
+			bt_dev_warn(hdev, "Failed to cancel inquiry %d", err);
+	}
+
+	conn->state = BT_CONNECT;
+	conn->out = true;
+	conn->role = HCI_ROLE_MASTER;
+
+	conn->attempt++;
+
+	conn->link_policy = hdev->link_policy;
+
+	memset(&cp, 0, sizeof(cp));
+	bacpy(&cp.bdaddr, &conn->dst);
+	cp.pscan_rep_mode = 0x02;
+
+	ie = hci_inquiry_cache_lookup(hdev, &conn->dst);
+	if (ie) {
+		if (inquiry_entry_age(ie) <= INQUIRY_ENTRY_AGE_MAX) {
+			cp.pscan_rep_mode = ie->data.pscan_rep_mode;
+			cp.pscan_mode     = ie->data.pscan_mode;
+			cp.clock_offset   = ie->data.clock_offset |
+					    cpu_to_le16(0x8000);
+		}
+
+		memcpy(conn->dev_class, ie->data.dev_class, 3);
+	}
+
+	cp.pkt_type = cpu_to_le16(conn->pkt_type);
+	if (lmp_rswitch_capable(hdev) && !(hdev->link_mode & HCI_LM_MASTER))
+		cp.role_switch = 0x01;
... (truncated)
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5f641f03abccddd1a37233ff1b8e774b9ff1f4e8

### Commit Message
```
[PATCH] Bluetooth: hci_conn: Fix UAF Write in
 __hci_acl_create_connection_sync

This fixes the UAF on __hci_acl_create_connection_sync caused by
connection abortion, it uses the same logic as to LE_LINK which uses
hci_cmd_sync_cancel to prevent the callback to run if the connection is
abort prematurely.

Reported-by: syzbot+3f0a39be7a2035700868@syzkaller.appspotmail.com
Fixes: 45340097ce6e ("Bluetooth: hci_conn: Only do ACL connections sequentially")
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 include/net/bluetooth/hci_sync.h |  3 +--
 net/bluetooth/hci_conn.c         |  3 ++-
 net/bluetooth/hci_sync.c         | 16 ++++++++++------
 3 files changed, 13 insertions(+), 9 deletions(-)
```

### File: `include/net/bluetooth/hci_sync.h`

**Changed lines:**
```diff
-int hci_acl_create_connection_sync(struct hci_dev *hdev,
-				   struct hci_conn *conn);
+int hci_connect_acl_sync(struct hci_dev *hdev, struct hci_conn *conn);
```

### File: `net/bluetooth/hci_conn.c`

**Changed lines:**
```diff
-		err = hci_acl_create_connection_sync(hdev, acl);
+		err = hci_connect_acl_sync(hdev, acl);
+		case HCI_EV_CONN_COMPLETE:
```

### File: `net/bluetooth/hci_sync.c`

**Changed lines:**
```diff
-static int __hci_acl_create_connection_sync(struct hci_dev *hdev, void *data)
+static int hci_acl_create_conn_sync(struct hci_dev *hdev, void *data)
-	struct hci_conn *conn = data;
+	struct hci_conn *conn;
+	u16 handle = PTR_UINT(data);
+	conn = hci_conn_hash_lookup_handle(hdev, handle);
+	if (!conn)
+		return 0;
+
-int hci_acl_create_connection_sync(struct hci_dev *hdev,
-				   struct hci_conn *conn)
+int hci_connect_acl_sync(struct hci_dev *hdev, struct hci_conn *conn)
-	return hci_cmd_sync_queue(hdev, __hci_acl_create_connection_sync,
-				  conn, NULL);
+	return hci_cmd_sync_queue(hdev, hci_acl_create_conn_sync,
+				  UINT_PTR(conn->handle), NULL);
```
