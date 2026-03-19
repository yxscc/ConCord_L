# Patch Context: SYZBOT-e4df4e1389e28972

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=60e8840126bdcb60bccef74c3f962742183c681f

### Commit Message
```
[PATCH] Add linux-next specific files for 20211018

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   341 ++
 Next/Trees        |   343 ++
 Next/merge.log    | 11966 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12651 insertions(+)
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
+origin		d999ade1cc86cd2951d41c11ea769cb4452c8811
+fixes		3ca706c189db861b2ca2019a0901b94050ca49d8
+kbuild-current	0664684e1ebd7875e120d0cecd525bac4805f8ed
+arc-current	c3ca31ce0ea1e1ae34748ded54b6ccc319e7ed20
+arm-current	463dbba4d189750c2f576449d0bbb11c5413712e
+arm64-fixes	596143e3aec35c93508d6b7a05ddc999ee209b61
+arm-soc-fixes	011ace4a7fadcbe8670b615e0db1e8d7b813ee6c
+drivers-memory-fixes	6880fa6c56601bb8ed59df6c30fd390cc5f6dd8f
+m68k-current	9fde0348640252c79d462c4d29a09a14e8741f5c
+powerpc-fixes	cdeb5d7d890e14f3b70e8087e745c4a6a7d9f337
+s390-fixes	8b7216439e2e2128f6f1a19ad4b6be94d8b0e23d
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		fac3cb82a54a4b7c49c932f96ef196cf5774344c
+bpf		732b74d647048668f0f8dc0c848f0746c69e2e2f
+ipsec		93ec1320b0170d7a207eda2d119c669b673401ed
+netfilter	3e6ed7703dae6838c104d73d3e76e9b79f5c0528
+ipvs		465f15a6d1a8f51f7e09fba12678b39031f63ca9
+wireless-drivers	603a1621caa097be23c7784e36cb8edf23cd31db
+mac80211	a2083eeb119fb9307258baea9b7c243ca9a2e0b6
+rdma-fixes	663991f32857b3b63c94c97de9dbb0ec8600144f
+sound-current	eadeb06e7645f7a7ddbcfac39480be3892a60ae3
+sound-asoc-fixes	7aec49b9c33e06842540b9dfe9a4a5eb6e6f1513
+regmap-fixes	ec872b2b655413a6570c29204b78628596c591e4
+regulator-fixes	48de340548afa3ca1018e317f3e4521c86087dbd
+spi-fixes	7d41322d82e3ce36c3192486ed3b478fab7f9b0a
+pci-current	2b94b6b79b7c24092a6169db9e83c4565be0db42
+driver-core.current	81967efb5f3966e8692f9173c7fa2964034ece5d
+tty.current	cb2282213e84f04ab7e93fd4537815da5db2f010
+usb.current	cd932c2a1ecc8f261ecb8d140fa431c16379931f
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	11c52d250b34a0862edc29db03fbec23b30db6da
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		6880fa6c56601bb8ed59df6c30fd390cc5f6dd8f
+staging.current	37f12202c5d28291ba5f83ce229771447ce9148f
+iio-fixes	fe6f45f6ba22d625a8500cbad0237c60dd3117ee
+char-misc.current	f42752729e2068a92c7d8b576d0dbbc9c1464149
+soundwire-fixes	6880fa6c56601bb8ed59df6c30fd390cc5f6dd8f
+thunderbolt-fixes	64570fbc14f8d7cb3fe3995f20e26bc25ce4b2cc
+input-current	a02dcde595f7cbd240ccd64de96034ad91cffc40
+crypto-current	0e14ef38669ce4faa80589247fe8ed8a3780f414
+vfio-fixes	42de956ca7e5f6c47048dde640f797e783b23198
+kselftest-fixes	2f9602870886af74d97bac23ee6db5f5466d0a49
+modules-fixes	0d67e332e6df72f43eaa21228daa3a79e23093f3
+dmaengine-fixes	6880fa6c56601bb8ed59df6c30fd390cc5f6dd8f
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	f60f5741002b9fde748cff65fd09bd6222c5db0c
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
+mac80211	git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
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
+Mon, 18 Oct 2021 08:23:39 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  77% (5769/7452)
+HEAD is now at ec681c53f8d2 Merge tag 'net-5.15-rc6' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net
+Merging origin/master (d999ade1cc86 Merge tag 'perf-tools-fixes-for-v5.15-2021-10-16' of git://git.kernel.org/pub/scm/linux/kernel/git/acme/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating ec681c53f8d2..d999ade1cc86
+Fast-forward (no commit created; -m option ignored)
+ .../devicetree/bindings/spi/snps,dw-apb-ssi.yaml   |   2 +-
+ Documentation/filesystems/ntfs3.rst                | 141 ++---
+ MAINTAINERS                                        |   5 +-
+ arch/arc/include/asm/pgtable.h                     |   5 -
+ arch/arm/boot/dts/bcm2711-rpi-4-b.dts              |  11 +-
+ arch/arm/boot/dts/bcm2711.dtsi                     |  12 +-
+ arch/arm/boot/dts/bcm2835-common.dtsi              |   8 +
+ arch/arm/boot/dts/bcm283x.dtsi                     |   8 -
+ arch/arm/mach-imx/src.c                            |  40 +-
+ arch/csky/Kconfig                                  |   3 +-
+ arch/csky/include/asm/bitops.h                     |   1 -
+ arch/csky/kernel/ptrace.c                          |   3 +-
+ arch/csky/kernel/signal.c                          |   4 +
+ arch/s390/lib/string.c                             |  15 +-
+ drivers/acpi/x86/s2idle.c                          |   3 +-
+ drivers/clk/qcom/Kconfig                           |   1 +
+ drivers/clk/qcom/gcc-sm6115.c                      |   2 +-
+ drivers/clk/renesas/r9a07g044-cpg.c                |   2 +
+ drivers/clk/renesas/rzg2l-cpg.c                    |   2 +-
+ drivers/clk/socfpga/clk-agilex.c                   |   9 -
+ drivers/firmware/arm_ffa/bus.c                     |  10 +-
+ drivers/gpio/gpio-74x164.c                         |   8 +
+ drivers/gpio/gpio-mockup.c                         |  21 +-
+ drivers/gpio/gpio-pca953x.c                        |  16 +-
+ drivers/gpu/drm/drm_edid.c                         |  15 +-
+ drivers/gpu/drm/drm_fb_helper.c                    |   6 +
+ drivers/gpu/drm/hyperv/hyperv_drm.h                |   1 +
+ drivers/gpu/drm/hyperv/hyperv_drm_modeset.c        |   1 +
+ drivers/gpu/drm/hyperv/hyperv_drm_proto.c          |  54 +-
+ drivers/gpu/drm/i915/display/intel_acpi.c          |   7 +-
+ drivers/gpu/drm/i915/gem/i915_gem_context.c        |   5 +-
+ drivers/gpu/drm/i915/gt/intel_context.c            |   1 +
+ drivers/gpu/drm/mediatek/mtk_drm_crtc.c            | 157 +----
+ drivers/gpu/drm/msm/adreno/a3xx_gpu.c              |   9 +-
+ drivers/gpu/drm/msm/adreno/a4xx_gpu.c              |   9 +-
+ drivers/gpu/drm/msm/adreno/a6xx_gmu.c              |   6 +
+ drivers/gpu/drm/msm/adreno/a6xx_gmu.h              |   3 +
+ drivers/gpu/drm/msm/adreno/a6xx_gpu.c              |  46 +-
+ drivers/gpu/drm/msm/adreno/a6xx_gpu.h              |  11 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20211018
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=563bcbae3ba233c275c244bfce2efe12938f5363

### Commit Message
```
[PATCH] net: vlan: fix a UAF in vlan_dev_real_dev()

The real_dev of a vlan net_device may be freed after
unregister_vlan_dev(). Access the real_dev continually by
vlan_dev_real_dev() will trigger the UAF problem for the
real_dev like following:

==================================================================
BUG: KASAN: use-after-free in vlan_dev_real_dev+0xf9/0x120
Call Trace:
 kasan_report.cold+0x83/0xdf
 vlan_dev_real_dev+0xf9/0x120
 is_eth_port_of_netdev_filter.part.0+0xb1/0x2c0
 is_eth_port_of_netdev_filter+0x28/0x40
 ib_enum_roce_netdev+0x1a3/0x300
 ib_enum_all_roce_netdevs+0xc7/0x140
 netdevice_event_work_handler+0x9d/0x210
...

Freed by task 9288:
 kasan_save_stack+0x1b/0x40
 kasan_set_track+0x1c/0x30
 kasan_set_free_info+0x20/0x30
 __kasan_slab_free+0xfc/0x130
 slab_free_freelist_hook+0xdd/0x240
 kfree+0xe4/0x690
 kvfree+0x42/0x50
 device_release+0x9f/0x240
 kobject_put+0x1c8/0x530
 put_device+0x1b/0x30
 free_netdev+0x370/0x540
 ppp_destroy_interface+0x313/0x3d0
...

Move the put_device(real_dev) to vlan_dev_free(). Ensure
real_dev not be freed before vlan_dev unregistered.

Fixes: 1da177e4c3f4 ("Linux-2.6.12-rc2")
Reported-by: syzbot+e4df4e1389e28972e955@syzkaller.appspotmail.com
Signed-off-by: Ziyang Xuan <william.xuanziyang@huawei.com>
Reviewed-by: Jason Gunthorpe <jgg@nvidia.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/8021q/vlan.c     | 3 ---
 net/8021q/vlan_dev.c | 3 +++
 2 files changed, 3 insertions(+), 3 deletions(-)
```

### File: `net/8021q/vlan.c`

**Changed lines:**
```diff
-
-	/* Get rid of the vlan's reference to real_dev */
-	dev_put(real_dev);
```

### File: `net/8021q/vlan_dev.c`

**Changed lines:**
```diff
+
+	/* Get rid of the vlan's reference to real_dev */
+	dev_put(vlan->real_dev);
```
