# Patch Context: SYZBOT-dc7c3ca638e773db

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=97fa5887cf283bb75ffff5f6b2c0e71794c02400

### Commit Message
```
[PATCH] USB: new quirk for Dell Gen 2 devices

Add USB_QUIRK_NO_LPM and USB_QUIRK_RESET_RESUME quirks for Dell usb gen
2 device to not fail during enumeration.

Found this bug on own testing

Signed-off-by: Monish Kumar R <monish.kumar.r@intel.com>
Cc: stable <stable@vger.kernel.org>
Link: https://lore.kernel.org/r/20220520130044.17303-1-monish.kumar.r@intel.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/core/quirks.c | 3 +++
 1 file changed, 3 insertions(+)
```

### File: `drivers/usb/core/quirks.c`

**Changed lines:**
```diff
+	/* DELL USB GEN2 */
+	{ USB_DEVICE(0x413c, 0xb062), .driver_info = USB_QUIRK_NO_LPM | USB_QUIRK_RESET_RESUME },
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=d3fde8ff50ab265749704bd7fbcf70d35235421f

### Commit Message
```
[PATCH] Add linux-next specific files for 20220527

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   351 ++
 Next/Trees        |   353 ++
 Next/merge.log    | 12858 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 13563 insertions(+)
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
+origin		cdeffe87f790dfd1baa193020411ce9a538446d7
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	cd52915df283bd01c86eafc8c2bdf1089c0f60fb
+kbuild-current	3123109284176b1532874591f7c81f3837bbdc17
+arc-current	c6ed4d84a2c49de7d6f490144cca7b4a4831fb6e
+arm-current	3cfb3019979666bdf33a1010147363cf05e0f17b
+arm64-fixes	1d0cb4c8864addc362bae98e8ffa5500c87e1227
+arm-soc-fixes	609a097f5f0687539490625523ec3075b7d404b8
+drivers-memory-fixes	73039c6c7f36f90391626222438f5f32742e959e
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	30b5e6ef4a32ea4985b99200e06d6660a69f9246
+powerpc-fixes	ee8348496c77e3737d0a6cda307a521f2cff954f
+s390-fixes	a06afe8383080c630a7a528b8382fc6bb4925b61
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		6c465408a7709cf180cde7569e141191b67a175c
+bpf		7e062cda7d90543ac8c7700fc7c5527d0c0f22ad
+ipsec		9c90c9b3e50e16d03c7f87d63e9db373974781e0
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		05ae2fba821c4d122ab4ba3e52144e21586c4010
+wireless	a36e07dfe6ee71e209383ea9288cd8d1617e14f9
+rdma-fixes	c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a
+sound-current	0125de38122f0f66bf61336158d12a1aabfe6425
+sound-asoc-fixes	a839241c385e4601d6db1b8dad46e2f56816c496
+regmap-fixes	3123109284176b1532874591f7c81f3837bbdc17
+regulator-fixes	b11b3d21a94d66bc05d1142e0b210bfa316c62be
+spi-fixes	ebf2a3521738520e12849b221fea24928b3f61ff
+pci-current	4246970a3bcb450e52c043127792d4f0ad39678f
+driver-core.current	42226c989789d8da4af1de0c31070c96726d990c
+tty.current	42226c989789d8da4af1de0c31070c96726d990c
+usb.current	42226c989789d8da4af1de0c31070c96726d990c
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	42226c989789d8da4af1de0c31070c96726d990c
+phy		2c8045d48dee703ad8eab2be7d6547765a89c069
+staging.current	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+iio-fixes	b5e1cf77d1a0a17e53610f52f83df5e3cc654225
+counter-fixes	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+char-misc.current	42226c989789d8da4af1de0c31070c96726d990c
+soundwire-fixes	3123109284176b1532874591f7c81f3837bbdc17
+thunderbolt-fixes	4b0986a3613c92f4ec1bdc7f60ec66fea135991f
+input-current	b26ff9137183309c18cdfe931e1cafcf3c1a980d
+crypto-current	16287397ec5c08aa58db6acf7dbc55470d78087d
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	e8f0c89659323f3ddf60dcedcd56fe3ac36a37bf
+modules-fixes	7390b94a3c2d93272d6da4945b81a9cf78055b7b
+dmaengine-fixes	7495a5bbf89f68c8880757c112fd0994f5dba309
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	ba7542eb2dd5dfc75c457198b88986642e602065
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
+wireless	git	git git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#main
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
+Fri, 27 May 2022 09:09:54 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  78% (6877/8748)
+HEAD is now at 7e062cda7d90 Merge tag 'net-next-5.19' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net-next
+Merging origin/master (cdeffe87f790 Merge tag 'mailbox-v5.19' of git://git.linaro.org/landing-teams/working/fujitsu/integration)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 7e062cda7d90..cdeffe87f790
+Fast-forward (no commit created; -m option ignored)
+ .gitignore                                         |      1 +
+ .../ABI/testing/sysfs-driver-chromeos-acpi         |    137 +
+ Documentation/ABI/testing/sysfs-driver-ufs         |     18 +-
+ Documentation/ABI/testing/sysfs-kernel-mm-damon    |     25 +-
+ Documentation/admin-guide/blockdev/zram.rst        |      5 +
+ Documentation/admin-guide/cgroup-v2.rst            |     49 +
+ Documentation/admin-guide/kernel-parameters.txt    |     10 +-
+ Documentation/admin-guide/mm/damon/reclaim.rst     |     11 +
+ Documentation/admin-guide/mm/damon/usage.rst       |     41 +-
+ Documentation/admin-guide/mm/hugetlbpage.rst       |      2 +-
+ Documentation/admin-guide/mm/ksm.rst               |     18 +
+ Documentation/admin-guide/sysctl/vm.rst            |     48 +
+ Documentation/arm64/cpu-feature-registers.rst      |      2 +
+ Documentation/arm64/elf_hwcaps.rst                 |      4 +
+ Documentation/dev-tools/kasan.rst                  |    228 +-
+ .../devicetree/bindings/arm/arm,corstone1000.yaml  |     45 +
+ .../devicetree/bindings/arm/bcm/brcm,bcm4708.yaml  |     10 +-
+ .../devicetree/bindings/arm/bcm/brcm,bcm63138.txt  |      2 +-
+ .../devicetree/bindings/arm/bcm/brcm,bcmbca.yaml   |     33 +
+ .../bindings/arm/freescale/fsl,layerscape-dcfg.txt |     19 -
+ .../bindings/arm/freescale/fsl,layerscape-scfg.txt |     19 -
+ Documentation/devicetree/bindings/arm/fsl.yaml     |    119 +-
+ .../hisilicon/controller/hip04-bootwrapper.yaml    |      5 +-
+ .../devicetree/bindings/arm/mediatek.yaml          |      5 +
+ .../bindings/arm/mediatek/mediatek,apmixedsys.txt  |     35 -
+ .../bindings/arm/mediatek/mediatek,infracfg.txt    |     42 -
+ .../bindings/arm/mediatek/mediatek,infracfg.yaml   |     81 +
+ .../bindings/arm/mediatek/mediatek,mmsys.yaml      |     32 +
+ .../bindings/arm/mediatek/mediatek,pericfg.yaml    |      1 +
+ .../bindings/arm/mediatek/mediatek,topckgen.txt    |     35 -
+ .../devicetree/bindings/arm/msm/qcom,llcc.yaml     |      2 +
+ .../devicetree/bindings/arm/omap/prcm.txt          |      7 +-
+ Documentation/devicetree/bindings/arm/qcom.yaml    |     21 +
+ Documentation/devicetree/bindings/arm/renesas.yaml |     20 +
+ .../devicetree/bindings/arm/rockchip.yaml          |     23 +-
+ Documentation/devicetree/bindings/arm/sp810.txt    |     46 -
+ Documentation/devicetree/bindings/arm/sp810.yaml   |     80 +
+ Documentation/devicetree/bindings/arm/spe-pmu.txt  |     20 -
+ .../devicetree/bindings/arm/stm32/stm32.yaml       |     63 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220527
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5f0b5f4d50fa0faa8c76ef9d42a42e8d43f98b44

### Commit Message
```
[PATCH] usb: gadget: fix race when gadget driver register via ioctl

The usb_gadget_register_driver can be called multi time by to
threads via USB_RAW_IOCTL_RUN ioctl syscall, which will lead
to multiple registrations.

Call trace:
  driver_register+0x220/0x3a0 drivers/base/driver.c:171
  usb_gadget_register_driver_owner+0xfb/0x1e0
    drivers/usb/gadget/udc/core.c:1546
  raw_ioctl_run drivers/usb/gadget/legacy/raw_gadget.c:513 [inline]
  raw_ioctl+0x1883/0x2730 drivers/usb/gadget/legacy/raw_gadget.c:1220
  ioctl USB_RAW_IOCTL_RUN

This routine allows two processes to register the same driver instance
via ioctl syscall. which lead to a race condition.

Please refer to the following scenarios.

           T1                                  T2
------------------------------------------------------------------
usb_gadget_register_driver_owner
  driver_register                    driver_register
    driver_find                       driver_find
    bus_add_driver                    bus_add_driver
      priv alloced                     <context switch>
      drv->p = priv;
      <schedule out>
      kobject_init_and_add // refcount = 1;
   //couldn't find an available UDC or it's busy
   <context switch>
                                       priv alloced
                                       drv->priv = priv;
                                       kobject_init_and_add
                                         ---> refcount = 1 <------
                                       // register success
                                       <context switch>
===================== another ioctl/process ======================
                                      driver_register
                                       driver_find
                                        k = kset_find_obj()
                                         ---> refcount = 2 <------
                                        <context out>
   driver_unregister
   // drv->p become T2's priv
   ---> refcount = 1 <---
```

### File: `drivers/usb/gadget/legacy/raw_gadget.c`

**Changed lines:**
```diff
+	STATE_DEV_REGISTERING,
+	dev->state = STATE_DEV_REGISTERING;
```
