# Patch Context: SYZBOT-4c882a4a0697c4a2

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=3fe121b622825ff8cc995a1e6b026181c48188db

### Commit Message
```
[PATCH] Add linux-next specific files for 20240712

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   380 +
 Next/Trees        |   382 +
 Next/merge.log    | 17028 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 17791 insertions(+)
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
+origin		43db1e03c086ed20cc75808d3f45e780ec4ca26e
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	a13252049629a8225f38a9be7d8d4fc4ff5350e8
+vfs-brauner-fixes	0570730c16307a72f8241df12363f76600baf57d
+fscrypt-current	256abd8e550ce977b728be79a74e1729438b4948
+fsverity-current	256abd8e550ce977b728be79a74e1729438b4948
+btrfs-fixes	c27ee729aea5e01f255fce4667cd3054ed127ed4
+vfs-fixes	bba1f6758a9ec90c1adac5dcf78f8a15f1bad65b
+erofs-fixes	9b32b063be1001e322c5f6e01f2a649636947851
+nfsd-fixes	ac03629b1612ad008ea6603a3d142e291e3de9bb
+v9fs-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+fs-current	5c15d1516b9dc8d268de7141b4e3bbff5c99871f
+kbuild-current	22a40d14b572deb80c0648557f4bd502d7e83826
+arc-current	e67572cd2204894179d89bd7b984072f19313b03
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	ecc54006f158ae0245a13e59026da2f0239c1b86
+arm-soc-fixes	f3a6a54104b889909c09faf52d649ec42a9c0a7c
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+sophgo-fixes	90f6cc7f8e07b926f60e3a37944c428e7809bed1
+m68k-current	ec8c8266373f6283a3e99b036aea7b9428480625
+powerpc-fixes	8b7f59de92ac65aa21c7d779274dbfa577ae2d2c
+s390-fixes	b3a58f3b90f564f42a5c35778d8c5107b2c2150b
+net		51df8e0cbaefd432f7029dde94e6c7e4e5b19465
+bpf		d7c199e77ef2fe259ad5b1beca5ddd6c951fcba2
+ipsec		89a2aefe4b084686c2ffc1ee939585111ea4fc0f
+netfilter	cff3bd012a9512ac5ed858d38e6ed65f6391008c
+ipvs		9f6958ba2e902f9820c594869bd710ba74b7c4c0
+wireless	4130c67cd123a36c902cbe9ce5a2efbc33eb18c0
+wpan		b8ec0dc3845f6c9089573cb5c2c4b05f7fc10728
+rdma-fixes	f2661062f16b2de5d7b6a5c42a9a5c96326b8454
+sound-current	f19e1027f6c0f5fae18b2f2ed88b55a6a637f76e
+sound-asoc-fixes	680e126ec0400f6daecf0510c5bb97a55779ff03
+regmap-fixes	76f19626bd35a1791faeb75264d358256ebc544c
+regulator-fixes	f2661062f16b2de5d7b6a5c42a9a5c96326b8454
+spi-fixes	c8bd922d924bb4ab6c6c488310157d1a27996f31
+pci-current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+driver-core.current	6ba59ff4227927d3a8530fc2973b80e94b54d58f
+tty.current	2ac33975abda6921896e52372aec2be2cf51ab37
+usb.current	70c8e3944063a83b7fae1996db7971e9b858c635
+usb-serial-fixes	c15a688e49987385baa8804bf65d570e362f8576
+phy		f2661062f16b2de5d7b6a5c42a9a5c96326b8454
+staging.current	22a40d14b572deb80c0648557f4bd502d7e83826
+iio-fixes	1d7cfde11d498e5f3f7610bf5b52b065dfd3063e
+counter-current	22a40d14b572deb80c0648557f4bd502d7e83826
+char-misc.current	389637d4fb5fee40e8a0f2bfd31583f6768ef792
+soundwire-fixes	f2661062f16b2de5d7b6a5c42a9a5c96326b8454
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
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+fs-current	git	linux-next
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/rmk/linux.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 12 Jul 2024 08:58:18 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  45% (5471/11913)
+HEAD is now at 9d9a2f29aefd Merge tag 'mm-hotfixes-stable-2024-07-10-13-19' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm
+Merging origin/master (43db1e03c086 Merge tag 'for-6.10/dm-fixes-2' of git://git.kernel.org/pub/scm/linux/kernel/git/device-mapper/linux-dm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 9d9a2f29aefd..43db1e03c086
+Fast-forward (no commit created; -m option ignored)
+ .../networking/devlink/devlink-region.rst          |   2 +-
+ drivers/md/dm-vdo/dm-vdo-target.c                  |   2 +-
+ drivers/net/dsa/lan9303-core.c                     |  23 ++-
+ drivers/net/ethernet/broadcom/asp2/bcmasp.c        |   1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |  15 ++
+ drivers/net/ethernet/broadcom/bnxt/bnxt.h          |   1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ethtool.c  |   6 +
+ drivers/net/ethernet/intel/e1000e/ich8lan.c        |  73 +++++++---
+ drivers/net/ethernet/intel/i40e/i40e_main.c        |   9 +-
+ drivers/net/ethernet/lantiq_etop.c                 |   4 +-
+ drivers/net/ethernet/marvell/octeontx2/af/rvu.c    |   2 +-
+ drivers/net/ethernet/mediatek/mtk_star_emac.c      |   7 +
+ drivers/net/ethernet/micrel/ks8851_common.c        |  10 +-
+ drivers/net/ethernet/micrel/ks8851_spi.c           |   4 +-
+ drivers/net/phy/microchip_t1.c                     |   2 +-
+ drivers/net/ppp/ppp_generic.c                      |  15 ++
+ drivers/net/wireguard/allowedips.c                 |   4 +-
+ drivers/net/wireguard/queueing.h                   |   4 +-
+ drivers/net/wireguard/send.c                       |   2 +-
+ drivers/spi/spi-axi-spi-engine.c                   |  26 ++--
+ drivers/spi/spi-davinci.c                          |   6 +
+ drivers/spi/spi-imx.c                              |   2 +-
+ drivers/spi/spi-mux.c                              |   2 +
+ drivers/spi/spi-omap2-mcspi.c                      |  15 +-
+ drivers/spi/spi.c                                  |  20 ++-
+ fs/cachefiles/cache.c                              |  45 +++++-
+ fs/cachefiles/daemon.c                             |   4 +-
+ fs/cachefiles/internal.h                           |   3 +
+ fs/cachefiles/ondemand.c                           |  52 ++++++-
+ fs/cachefiles/volume.c                             |   1 -
+ fs/cachefiles/xattr.c                              |   5 +-
+ fs/dcache.c                                        |  12 +-
+ fs/hfsplus/xattr.c                                 |   2 +-
+ fs/locks.c                                         |   2 +-
+ fs/minix/namei.c                                   |   3 +-
+ fs/netfs/buffered_read.c                           |  14 +-
+ fs/netfs/buffered_write.c                          |  12 +-
+ fs/netfs/direct_read.c                             |   2 +-
+ fs/netfs/direct_write.c                            |   8 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240712
```
