# Patch Context: SYZBOT-193f9cee8638750b

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d1221cea11fca0f6946bdd032a45b22cecfc0f99

### Commit Message
```
[PATCH] nfsd_splice_actor(): handle compound pages

pipe_buffer might refer to a compound page (and contain more than a PAGE_SIZE
worth of data).  Theoretically it had been possible since way back, but
nfsd_splice_actor() hadn't run into that until copy_page_to_iter() change.
Fortunately, the only thing that changes for compound pages is that we
need to stuff each relevant subpage in and convert the offset into offset
in the first subpage.

Acked-by: Chuck Lever <chuck.lever@oracle.com>
Tested-by: Benjamin Coddington <bcodding@redhat.com>
Fixes: f0f6b614f83d "copy_page_to_iter(): don't split high-order page in case of ITER_PIPE"
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 fs/nfsd/vfs.c | 12 ++++++++----
 1 file changed, 8 insertions(+), 4 deletions(-)
```

### File: `fs/nfsd/vfs.c`

**Changed lines:**
```diff
-
-	svc_rqst_replace_page(rqstp, buf->page);
-	if (rqstp->rq_res.page_len == 0)
-		rqstp->rq_res.page_base = buf->offset;
+	struct page *page = buf->page;	// may be a compound one
+	unsigned offset = buf->offset;
+
+	page += offset / PAGE_SIZE;
+	for (int i = sd->len; i > 0; i -= PAGE_SIZE)
+		svc_rqst_replace_page(rqstp, page++);
+	if (rqstp->rq_res.page_len == 0)	// first call
+		rqstp->rq_res.page_base = offset % PAGE_SIZE;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9a82ccda91ed2b40619cb3c10d446ae1f97bab6e

### Commit Message
```
[PATCH] Add linux-next specific files for 20220909

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   359 ++
 Next/Trees        |   361 ++
 Next/merge.log    | 10809 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11530 insertions(+)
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
+origin		506357871c18e06565840d71c2ef9f818e19f460
+fixes		1c23f9e627a7b412978b4e852793c5e3c3efc555
+mm-hotfixes	2138f76bd3ba5bc350bb1a312fd7a8d5c6412fd7
+kbuild-current	1b620d539ccc18a1aca1613d9ff078115a7891a1
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	25af7406df5915f04d5f1c8f081dabb0ead1cdcc
+arm64-fixes	d105d6920ec758125b69c0b097bf498348888a9d
+arm-soc-fixes	02181e68275d28cab3c3f755852770367f1bc229
+drivers-memory-fixes	c941e6305958fb85e0e4d6c632c8a7a489c76f88
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	6cf07810e9ef8535d60160d13bf0fd05f2af38e7
+s390-fixes	8d96bba75a43ba564bf8732e955d9f519d2bbaec
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		26b1224903b3fb66e8aa564868d0d57648c32b15
+bpf		8a7d61bdc2fac2c460a2f32a062f5c6dbd21a764
+ipsec		26dbd66eab8080be51759e48280da04015221e22
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	4d8421f2dd88583cc7a4d6c2a5532c35e816a52a
+rdma-fixes	a261786fdc0a5bed2e5f994dcc0ffeeeb0d662c7
+sound-current	09e3e3159cd4d3c9f3a1f025cb8e635d93c67c9a
+sound-asoc-fixes	b1cd3fd42db7593a2d24c06f1c53b8c886592080
+regmap-fixes	f5723cfc01932c7a8d5c78dbf7e067e537c91439
+regulator-fixes	475043fabe8c58fb18c32c7942d8754897bd11fa
+spi-fixes	9c9c9da7aa108e6bf952c18289527a5234e4fc59
+pci-current	0e1fa5155a364de7d3de770eb382980933376699
+driver-core.current	5ac251c8a05ce074e5efac779debf82a15d870a3
+tty.current	1d10cd4da593bc0196a239dcc54dac24b6b0a74e
+usb.current	91062e663b261815573ce00967b1895a99e668df
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	7e18e42e4b280c85b76967a9106a13ca61c16179
+phy		0a6fc70d76bddf98278af2ac000379c82aec8f11
+staging.current	7e18e42e4b280c85b76967a9106a13ca61c16179
+iio-fixes	0096fc879358ad6b82ee7e790c07b118c515c980
+counter-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+char-misc.current	ab0b4b575b46d29bf49dc86047dc2964125db722
+soundwire-fixes	4ef3f2aff1267bfa6d5a90c42a30b927b8aa239b
+thunderbolt-fixes	7e18e42e4b280c85b76967a9106a13ca61c16179
+input-current	9c9c71168f7979f3798b61c65b4530fbfbcf19d1
+crypto-current	874b301985ef2f89b8b592ad255e03fb6fbfe605
+vfio-fixes	873aefb376bbc0ed1dd2381ea1d6ec88106fdbd4
+kselftest-fixes	bdbf0617bbc3641af158d1aeffeebb1505f76263
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	e0f1b21c504f050de83922dd49e6a425dad2d518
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
+Fri, 09 Sep 2022 08:03:42 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  86% (6391/7412)
+HEAD is now at 0066f1b0e275 afs: Return -EAGAIN, not -EREMOTEIO, when a file already locked
+Merging origin/master (506357871c18 Merge tag 'spi-fix-v6.0-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 0066f1b0e275..506357871c18
+Fast-forward (no commit created; -m option ignored)
+ .../bindings/regulator/qcom,spmi-regulator.yaml    |   3 +-
+ Documentation/networking/rxrpc.rst                 |  11 -
+ drivers/base/regmap/regmap-spi.c                   |   8 +
+ drivers/firmware/efi/capsule-loader.c              |  31 +--
+ drivers/firmware/efi/libstub/Makefile              |   7 +
+ drivers/firmware/efi/libstub/x86-stub.c            |   1 -
+ drivers/net/bonding/bond_main.c                    |  20 +-
+ drivers/net/dsa/microchip/ksz_common.c             |  30 ++-
+ drivers/net/dsa/ocelot/felix_vsc9959.c             | 161 +++++++----
+ drivers/net/dsa/qca/qca8k-8xxx.c                   |   2 +-
+ drivers/net/ethernet/freescale/fec.h               |   6 +-
+ drivers/net/ethernet/freescale/fec_main.c          |  26 +-
+ drivers/net/ethernet/freescale/fec_ptp.c           |  28 +-
+ drivers/net/ethernet/intel/i40e/i40e_client.c      |   5 +-
+ drivers/net/ethernet/intel/i40e/i40e_main.c        |   3 +
+ drivers/net/ethernet/intel/i40e/i40e_txrx.c        |   3 +-
+ drivers/net/ethernet/intel/iavf/iavf_main.c        |  14 +-
+ drivers/net/ethernet/intel/ice/ice_base.c          |  17 --
+ drivers/net/ethernet/intel/ice/ice_main.c          |  10 +-
+ drivers/net/ethernet/intel/ice/ice_xsk.c           |  63 +++++
+ drivers/net/ethernet/intel/ice/ice_xsk.h           |   8 +
+ drivers/net/ethernet/marvell/mvpp2/mvpp2_debugfs.c |   4 +-
+ drivers/net/ethernet/mediatek/mtk_ppe.c            |   2 +-
+ drivers/net/ethernet/mediatek/mtk_ppe.h            |   3 +
+ drivers/net/ethernet/stmicro/stmmac/dwmac-intel.c  |   2 -
+ drivers/net/phy/meson-gxl.c                        |   8 +-
+ drivers/net/phy/microchip_t1.c                     |  58 +++-
+ drivers/net/usb/qmi_wwan.c                         |   1 +
+ drivers/net/wireless/intel/iwlegacy/4965-rs.c      |   5 +-
+ drivers/net/wireless/mac80211_hwsim.c              |   7 +-
+ .../net/wireless/mediatek/mt76/mt7921/pci_mac.c    |   2 +-
+ drivers/net/wireless/microchip/wilc1000/netdev.h   |   1 +
+ drivers/net/wireless/microchip/wilc1000/sdio.c     |  39 ++-
+ drivers/net/wireless/microchip/wilc1000/wlan.c     |  15 +-
+ drivers/net/xen-netback/xenbus.c                   |   2 +-
+ drivers/regulator/core.c                           |   9 +-
+ drivers/regulator/pfuze100-regulator.c             |   2 +-
+ drivers/spi/spi-bitbang-txrx.h                     |   6 +-
+ drivers/spi/spi-cadence-quadspi.c                  |  38 ++-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220909
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=e47eb90a0a9ae20b82635b9b99a8d0979b757ad8

### Commit Message
```
[PATCH] Add linux-next specific files for 20220901

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  360 ++
 Next/Trees        |  362 ++
 Next/merge.log    | 9168 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9891 insertions(+)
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
+origin		c5e4d5e99162ba8025d58a3af7ad103f155d2df7
+fixes		1c23f9e627a7b412978b4e852793c5e3c3efc555
+mm-hotfixes	d3f7b994fe8b847ad62083a78071f3d07dbeb0ee
+kbuild-current	c11efc57d4ccca47c5cf89341c4500acbb2c7599
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	25af7406df5915f04d5f1c8f081dabb0ead1cdcc
+arm64-fixes	714f3cbd70a4db9f9b7fe5b8a032896ed33fb824
+arm-soc-fixes	251e5d715e4bf6f286734b84de63c0eec210127c
+drivers-memory-fixes	c941e6305958fb85e0e4d6c632c8a7a489c76f88
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	91926d8b7e71aaf5f84f0cf208fc5a8b7a761050
+s390-fixes	7c8d42fdf1a84b1a0dd60d6528309c8ec127e87c
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		90fabae8a2c225c4e4936723c38857887edde5cc
+bpf		8a7d61bdc2fac2c460a2f32a062f5c6dbd21a764
+ipsec		26dbd66eab8080be51759e48280da04015221e22
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	6d0ef7241553f3553a0a2764c69b07892705924c
+rdma-fixes	27cfde795a96aef1e859a5480489944b95421e46
+sound-current	5f3d9e8161bb8cb23ab3b4678cd13f6e90a06186
+sound-asoc-fixes	b1cd3fd42db7593a2d24c06f1c53b8c886592080
+regmap-fixes	f5723cfc01932c7a8d5c78dbf7e067e537c91439
+regulator-fixes	475043fabe8c58fb18c32c7942d8754897bd11fa
+spi-fixes	9ee5b6d53b8c99d13a47227e3b7052a1365556c9
+pci-current	0e1fa5155a364de7d3de770eb382980933376699
+driver-core.current	a4f124908617553ea3929a17293cea4960c92ba3
+tty.current	902e02ea9385373ce4b142576eef41c642703955
+usb.current	58bfe7d8e31014d7ce246788df99c56e3cfe6c68
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	41ca302a697b64a3dab4676e01d0d11bb184737d
+phy		0a6fc70d76bddf98278af2ac000379c82aec8f11
+staging.current	e230a4455ac3e9b112f0367d1b8e255e141afae0
+iio-fixes	0096fc879358ad6b82ee7e790c07b118c515c980
+counter-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+char-misc.current	5ef251b9b73ff9f62aa5ac60427af05b2b594a55
+soundwire-fixes	c6e50787889c8d55db65c769dccee98c7fcd1732
+thunderbolt-fixes	93a3c0d4e8bfbb15145e5dd7da68a3de4b904aba
+input-current	9c9c71168f7979f3798b61c65b4530fbfbcf19d1
+crypto-current	874b301985ef2f89b8b592ad255e03fb6fbfe605
+vfio-fixes	afe4e376ac5d568367b447ca90c12858d0935b86
+kselftest-fixes	bdbf0617bbc3641af158d1aeffeebb1505f76263
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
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
+Thu, 01 Sep 2022 08:53:11 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at dcf8e5633e2e tracing: Define the is_signed_type() macro once
+Merging origin/master (c5e4d5e99162 Merge tag 'fscache-fixes-20220831' of git://git.kernel.org/pub/scm/linux/kernel/git/dhowells/linux-fs)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating dcf8e5633e2e..c5e4d5e99162
+Fast-forward (no commit created; -m option ignored)
+ drivers/char/mem.c                       |  6 +++
+ drivers/hid/amd-sfh-hid/amd_sfh_pcie.c   | 18 +++++++++
+ drivers/hid/hid-asus.c                   |  7 ++++
+ drivers/hid/hid-ids.h                    |  3 ++
+ drivers/hid/hid-input.c                  |  7 +++-
+ drivers/hid/hid-nintendo.c               |  6 ++-
+ drivers/hid/hid-quirks.c                 |  2 +
+ drivers/hid/hid-steam.c                  | 10 +++++
+ drivers/hid/hid-thrustmaster.c           |  3 +-
+ drivers/hid/hidraw.c                     |  2 +
+ drivers/hid/intel-ish-hid/ipc/hw-ish.h   |  1 +
+ drivers/hid/intel-ish-hid/ipc/pci-ish.c  |  1 +
+ drivers/hid/intel-ish-hid/ishtp-hid.h    |  2 +-
+ drivers/hid/intel-ish-hid/ishtp/client.c | 68 ++++++++++++++++++--------------
+ fs/cachefiles/internal.h                 |  1 +
+ fs/cachefiles/ondemand.c                 | 22 ++++++++---
+ include/linux/fscache.h                  |  4 +-
+ include/linux/lsm_hook_defs.h            |  1 +
+ include/linux/lsm_hooks.h                |  3 ++
+ include/linux/security.h                 |  5 +++
+ io_uring/uring_cmd.c                     |  5 +++
+ lib/crypto/Kconfig                       |  1 -
+ security/security.c                      |  4 ++
+ security/selinux/hooks.c                 | 24 +++++++++++
+ security/selinux/include/classmap.h      |  2 +-
+ security/smack/smack_lsm.c               | 32 +++++++++++++++
+ 26 files changed, 196 insertions(+), 44 deletions(-)
+Merging fixes/fixes (1c23f9e627a7 Linux 6.0-rc2)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (d3f7b994fe8b x86/mm: disable instrumentations of mm/pgprot.c)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ arch/x86/mm/Makefile        |  3 +++
+ fs/ntfs/super.c             |  3 ++-
+ fs/xfs/xfs_notify_failure.c |  6 ++---
+ include/linux/memremap.h    |  5 +++++
+ mm/memory-failure.c         | 24 ++++++++++----------
+ mm/page_alloc.c             | 53 ++++++++++++++++++++++++++++++++++++---------
+ mm/vmscan.c                 | 10 ++++-----
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220901
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git//commit/?id=f117c01187301a087412bd6697fcf5463cb427d8

### Commit Message
```
[PATCH] Add linux-next specific files for 20220914

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   361 ++
 Next/Trees        |   363 ++
 Next/merge.log    | 11557 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12282 insertions(+)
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
+origin		d1221cea11fca0f6946bdd032a45b22cecfc0f99
+fixes		1c23f9e627a7b412978b4e852793c5e3c3efc555
+mm-hotfixes	d28f1fba337a51e34b4a5c4fb7264f154e046d72
+kbuild-current	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	25af7406df5915f04d5f1c8f081dabb0ead1cdcc
+arm64-fixes	3fe3fd5f30720b4afd3345cc186808125e7f5848
+arm-soc-fixes	96c9b511fc0fd40880cd944b87c099e88db1a71d
+drivers-memory-fixes	c941e6305958fb85e0e4d6c632c8a7a489c76f88
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	a66de5283e16602b74658289360505ceeb308c90
+s390-fixes	8d96bba75a43ba564bf8732e955d9f519d2bbaec
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		0727a9a5fbc1151fcaebfa9772e9f68f5e38ba9e
+bpf		a37a32583e282d8d815e22add29bc1e91e19951a
+ipsec		26dbd66eab8080be51759e48280da04015221e22
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	781b80f452fcc1cfc16ee41f12556626a9ced049
+rdma-fixes	a261786fdc0a5bed2e5f994dcc0ffeeeb0d662c7
+sound-current	f89e409402e2aeb3bc3aa44d2b7a597959e4e6af
+sound-asoc-fixes	d56ba9a04d7548d4149c46ec86a0e3cc41a70f4a
+regmap-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+regulator-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+spi-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+pci-current	0e1fa5155a364de7d3de770eb382980933376699
+driver-core.current	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+tty.current	1d10cd4da593bc0196a239dcc54dac24b6b0a74e
+usb.current	91062e663b261815573ce00967b1895a99e668df
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	d640c4cb8f2f933c0ca896541f9de7fb1ae245f4
+phy		0a6fc70d76bddf98278af2ac000379c82aec8f11
+staging.current	7e18e42e4b280c85b76967a9106a13ca61c16179
+iio-fixes	f57f4fb09850eeff7c70992eb0d2f6f0ce86ab04
+counter-current	8294b04153c33602e9c3dd21ac90c1e99bd0fdaf
+char-misc.current	ab0b4b575b46d29bf49dc86047dc2964125db722
+soundwire-fixes	4ef3f2aff1267bfa6d5a90c42a30b927b8aa239b
+thunderbolt-fixes	14c7d905283744809e6b82efae2f490660a11cda
+input-current	9c9c71168f7979f3798b61c65b4530fbfbcf19d1
+crypto-current	874b301985ef2f89b8b592ad255e03fb6fbfe605
+vfio-fixes	873aefb376bbc0ed1dd2381ea1d6ec88106fdbd4
+kselftest-fixes	bdbf0617bbc3641af158d1aeffeebb1505f76263
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	e0f1b21c504f050de83922dd49e6a425dad2d518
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
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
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
+Wed, 14 Sep 2022 07:18:45 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  76% (6145/8025)
+HEAD is now at e839a756012b Merge tag 'hyperv-fixes-signed-20220912' of git://git.kernel.org/pub/scm/linux/kernel/git/hyperv/linux
+Merging origin/master (d1221cea11fc Merge tag 'pull-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating e839a756012b..d1221cea11fc
+Fast-forward (no commit created; -m option ignored)
+ fs/nfsd/vfs.c | 12 ++++++++----
+ 1 file changed, 8 insertions(+), 4 deletions(-)
+Merging fixes/fixes (1c23f9e627a7 Linux 6.0-rc2)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (d28f1fba337a mm: prevent page_frag_alloc() from corrupting the memory)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ arch/powerpc/mm/book3s64/radix_pgtable.c |  9 -----
+ arch/x86/mm/Makefile                     |  3 ++
+ fs/ntfs/super.c                          |  3 +-
+ fs/xfs/xfs_notify_failure.c              |  6 +--
+ include/linux/hugetlb.h                  |  8 ++--
+ include/linux/memremap.h                 |  5 +++
+ mm/damon/dbgfs.c                         | 19 +++++++---
+ mm/frontswap.c                           |  3 ++
+ mm/gup.c                                 | 48 +++++++++++++++++++----
+ mm/huge_memory.c                         |  6 +--
+ mm/hugetlb.c                             | 27 +++++++------
+ mm/khugepaged.c                          | 10 +++--
+ mm/madvise.c                             |  7 +++-
+ mm/memory-failure.c                      | 24 ++++++------
+ mm/memory.c                              | 14 +++++--
+ mm/migrate_device.c                      | 16 +++++---
+ mm/page_alloc.c                          | 65 +++++++++++++++++++++++++++-----
+ mm/secretmem.c                           |  2 +-
+ mm/swap_state.c                          |  2 +-
+ mm/vmscan.c                              | 14 +++----
+ tools/include/linux/gfp.h                | 21 +----------
+ tools/include/linux/gfp_types.h          |  1 +
+ 22 files changed, 200 insertions(+), 113 deletions(-)
+ create mode 100644 tools/include/linux/gfp_types.h
+Merging kbuild-current/fixes (80e78fcce86d Linux 6.0-rc5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (952deecb065e arc: dts: Harmonize EHCI/OHCI DT nodes name)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Auto-merging arch/arc/kernel/smp.c
+Merge made by the 'ort' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220914
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=958f32ce832ba781ac20e11bb2d12a9352ea28fc

### Commit Message
```
[PATCH] mm: hugetlb: fix UAF in hugetlb_handle_userfault

The vma_lock and hugetlb_fault_mutex are dropped before handling userfault
and reacquire them again after handle_userfault(), but reacquire the
vma_lock could lead to UAF[1,2] due to the following race,

hugetlb_fault
  hugetlb_no_page
    /*unlock vma_lock */
    hugetlb_handle_userfault
      handle_userfault
        /* unlock mm->mmap_lock*/
                                           vm_mmap_pgoff
                                             do_mmap
                                               mmap_region
                                                 munmap_vma_range
                                                   /* clean old vma */
        /* lock vma_lock again  <--- UAF */
    /* unlock vma_lock */

Since the vma_lock will unlock immediately after
hugetlb_handle_userfault(), let's drop the unneeded lock and unlock in
hugetlb_handle_userfault() to fix the issue.

[1] https://lore.kernel.org/linux-mm/000000000000d5e00a05e834962e@google.com/
[2] https://lore.kernel.org/linux-mm/20220921014457.1668-1-liuzixian4@huawei.com/
Link: https://lkml.kernel.org/r/20220923042113.137273-1-liushixin2@huawei.com
Fixes: 1a1aad8a9b7b ("userfaultfd: hugetlbfs: add userfaultfd hugetlb hook")
Signed-off-by: Liu Shixin <liushixin2@huawei.com>
Signed-off-by: Kefeng Wang <wangkefeng.wang@huawei.com>
Reported-by: syzbot+193f9cee8638750b23cf@syzkaller.appspotmail.com
Reported-by: Liu Zixian <liuzixian4@huawei.com>
Reviewed-by: Mike Kravetz <mike.kravetz@oracle.com>
Cc: David Hildenbrand <david@redhat.com>
Cc: John Hubbard <jhubbard@nvidia.com>
Cc: Muchun Song <songmuchun@bytedance.com>
Cc: Sidhartha Kumar <sidhartha.kumar@oracle.com>
Cc: <stable@vger.kernel.org>	[4.14+]
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 mm/hugetlb.c | 37 +++++++++++++++++--------------------
 1 file changed, 17 insertions(+), 20 deletions(-)
```

### File: `mm/hugetlb.c`

**Changed lines:**
```diff
-	vm_fault_t ret;
-	 * vma_lock and hugetlb_fault_mutex must be
-	 * dropped before handling userfault.  Reacquire
-	 * after handling fault to make calling code simpler.
+	 * vma_lock and hugetlb_fault_mutex must be dropped before handling
+	 * userfault. Also mmap_lock could be dropped due to handling
+	 * userfault, any vma operation should be careful from here.
-	ret = handle_userfault(&vmf, reason);
-	mutex_lock(&hugetlb_fault_mutex_table[hash]);
-	hugetlb_vma_lock_read(vma);
-
-	return ret;
+	return handle_userfault(&vmf, reason);
+	u32 hash = hugetlb_fault_mutex_hash(mapping, idx);
-		return ret;
+		goto out;
-		if (userfaultfd_missing(vma)) {
-			ret = hugetlb_handle_userfault(vma, mapping, idx,
+		if (userfaultfd_missing(vma))
+			return hugetlb_handle_userfault(vma, mapping, idx,
-			goto out;
-		}
-			ret = hugetlb_handle_userfault(vma, mapping, idx,
+			return hugetlb_handle_userfault(vma, mapping, idx,
-			goto out;
+	hugetlb_vma_unlock_read(vma);
+	mutex_unlock(&hugetlb_fault_mutex_table[hash]);
-	if (huge_pte_none_mostly(entry)) {
-		ret = hugetlb_no_page(mm, vma, mapping, idx, address, ptep,
+	if (huge_pte_none_mostly(entry))
+		/*
+		 * hugetlb_no_page will drop vma lock and hugetlb fault
+		 * mutex internally, which make us return immediately.
+		 */
+		return hugetlb_no_page(mm, vma, mapping, idx, address, ptep,
-		goto out_mutex;
-	}
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ef08d387bbbc20df740ced8caee0ffac835869ac

### Commit Message
```
[PATCH] Add linux-next specific files for 20220920

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   361 ++
 Next/Trees        |   363 ++
 Next/merge.log    | 12691 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 13416 insertions(+)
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
+origin		521a547ced6477c54b4b0cc206000406c221b4d6
+fixes		1c23f9e627a7b412978b4e852793c5e3c3efc555
+mm-hotfixes	f423339dba30f4247ba1a9eafbb1bcd0505776ff
+kbuild-current	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	25af7406df5915f04d5f1c8f081dabb0ead1cdcc
+arm64-fixes	3fe3fd5f30720b4afd3345cc186808125e7f5848
+arm-soc-fixes	aaa58141a5d7647b14d812dde92b8d680e0985db
+drivers-memory-fixes	c941e6305958fb85e0e4d6c632c8a7a489c76f88
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	a66de5283e16602b74658289360505ceeb308c90
+s390-fixes	8d96bba75a43ba564bf8732e955d9f519d2bbaec
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		182447b12144b7be9b63a273d27c5a11bd54960a
+bpf		83c10cc362d91c0d8d25e60779ee52fdbbf3894d
+ipsec		26dbd66eab8080be51759e48280da04015221e22
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	781b80f452fcc1cfc16ee41f12556626a9ced049
+rdma-fixes	a261786fdc0a5bed2e5f994dcc0ffeeeb0d662c7
+sound-current	c3afa2a402d1ecefa59f88d55d9e765f52f75bd9
+sound-asoc-fixes	d56ba9a04d7548d4149c46ec86a0e3cc41a70f4a
+regmap-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+regulator-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+spi-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+pci-current	0e1fa5155a364de7d3de770eb382980933376699
+driver-core.current	d8ab4685adc1f78aef5ece1334a47ca1a8181745
+tty.current	1d10cd4da593bc0196a239dcc54dac24b6b0a74e
+usb.current	ce001778dfc34804f2b1fa6faaad7ac888326afb
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	d640c4cb8f2f933c0ca896541f9de7fb1ae245f4
+phy		0a6fc70d76bddf98278af2ac000379c82aec8f11
+staging.current	7e18e42e4b280c85b76967a9106a13ca61c16179
+iio-fixes	f57f4fb09850eeff7c70992eb0d2f6f0ce86ab04
+counter-current	8294b04153c33602e9c3dd21ac90c1e99bd0fdaf
+char-misc.current	ab0b4b575b46d29bf49dc86047dc2964125db722
+soundwire-fixes	4ef3f2aff1267bfa6d5a90c42a30b927b8aa239b
+thunderbolt-fixes	14c7d905283744809e6b82efae2f490660a11cda
+input-current	9c9c71168f7979f3798b61c65b4530fbfbcf19d1
+crypto-current	874b301985ef2f89b8b592ad255e03fb6fbfe605
+vfio-fixes	873aefb376bbc0ed1dd2381ea1d6ec88106fdbd4
+kselftest-fixes	bdbf0617bbc3641af158d1aeffeebb1505f76263
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	e0f1b21c504f050de83922dd49e6a425dad2d518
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
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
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
+Tue, 20 Sep 2022 08:27:20 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  74% (6478/8649)
+HEAD is now at 521a547ced64 Linux 6.0-rc6
+Merging origin/master (521a547ced64 Linux 6.0-rc6)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Already up to date.
+Merging fixes/fixes (1c23f9e627a7 Linux 6.0-rc2)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (f423339dba30 mm/page_isolation: fix isolate_single_pageblock() isolation behavior)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ arch/powerpc/mm/book3s64/radix_pgtable.c |  9 -----
+ arch/x86/mm/Makefile                     |  3 ++
+ fs/ntfs/super.c                          |  3 +-
+ fs/xfs/xfs_notify_failure.c              |  6 +--
+ include/linux/hugetlb.h                  |  8 ++--
+ include/linux/memremap.h                 |  5 +++
+ mm/damon/dbgfs.c                         | 19 +++++++---
+ mm/frontswap.c                           |  3 ++
+ mm/gup.c                                 | 48 +++++++++++++++++++----
+ mm/huge_memory.c                         |  6 +--
+ mm/hugetlb.c                             | 41 ++++++++++----------
+ mm/khugepaged.c                          | 10 +++--
+ mm/madvise.c                             |  7 +++-
+ mm/memory-failure.c                      | 27 +++++++------
+ mm/memory.c                              | 14 +++++--
+ mm/migrate_device.c                      | 16 +++++---
+ mm/page_alloc.c                          | 65 +++++++++++++++++++++++++++-----
+ mm/page_isolation.c                      | 25 ++++++------
+ mm/secretmem.c                           |  2 +-
+ mm/swap_state.c                          |  2 +-
+ mm/vmscan.c                              | 14 +++----
+ tools/include/linux/gfp.h                | 21 +----------
+ tools/include/linux/gfp_types.h          |  1 +
+ 23 files changed, 225 insertions(+), 130 deletions(-)
+ create mode 100644 tools/include/linux/gfp_types.h
+Merging kbuild-current/fixes (80e78fcce86d Linux 6.0-rc5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (952deecb065e arc: dts: Harmonize EHCI/OHCI DT nodes name)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Auto-merging arch/arc/kernel/smp.c
+Merge made by the 'ort' strategy.
+ arch/arc/boot/dts/axc003.dtsi        | 4 ++--
+ arch/arc/boot/dts/axc003_idu.dtsi    | 4 ++--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220920
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=521a547ced6477c54b4b0cc206000406c221b4d6

### Commit Message
```
[PATCH] Linux 6.0-rc6

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc5
+EXTRAVERSION = -rc6
```
