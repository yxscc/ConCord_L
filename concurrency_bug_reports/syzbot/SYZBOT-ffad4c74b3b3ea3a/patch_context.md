# Patch Context: SYZBOT-ffad4c74b3b3ea3a

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=931294922e65a23e1aad6398b9ae02df74044679

### Commit Message
```
[PATCH] Add linux-next specific files for 20210326

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  336 ++
 Next/Trees        |  338 ++
 Next/merge.log    | 9817 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10492 insertions(+)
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
+origin		002322402dafd846c424ffa9240a937f49b48c42
+fixes		e71ba9452f0b5b2e8dc8aa5445198cd9214a6a62
+kbuild-current	bcbcf50f521843445c9ea320a0569874f88c4b7a
+arc-current	83520d62cc5a94d2ff0e2d37c8204fca13dd2637
+arm-current	30e3b4f256b4e366a61658c294f6a21b8626dda7
+arm64-fixes	20109a859a9b514eb10c22b8a14b5704ffe93897
+arm-soc-fixes	67335b8d28cd2ee279d6ab3c72856b76411ba48a
+drivers-memory-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+m68k-current	a65a802aadba072ca7514fc0c301fd7fdc6fc6cb
+powerpc-fixes	274cb1ca2e7ce02cab56f5f4c61a74aeb566f931
+s390-fixes	5b43bd184530af6b868d8273b0a743a138d37ee8
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		002322402dafd846c424ffa9240a937f49b48c42
+bpf		002322402dafd846c424ffa9240a937f49b48c42
+ipsec		b1e3a5607034aa0a481c6f69a6893049406665fb
+netfilter	6ab4c3117aec4e08007d9e971fa4133e1de1082d
+ipvs		b58f33d49e426dc66e98ed73afb5d97b15a25f2d
+wireless-drivers	bd83a2fc05ed323d7ae38443a6d2e253ef1c4237
+mac80211		6f235a69e59484e382dc31952025b0308efedc17
+rdma-fixes	3408be145a5d6418ff955fe5badde652be90e700
+sound-current	e54f30befa7990b897189b44a56c1138c6bfdbb5
+sound-asoc-fixes	983b899a1f62afc654c19d13837d475b8045dd2f
+regmap-fixes	f29fd6d5a08d1df80883e67e88caace134df09fe
+regulator-fixes	1676953644ed50ca8646f24c884cfbd2691a815a
+spi-fixes	b4ee593e233114de4c0a4465c7ad6a180f7fa95b
+pci-current	cf673bd0cc973b25961d41355990beaed710068f
+driver-core.current	f0acf637d60ffcef3ccb6e279f743e587b3c7359
+tty.current	1e28eed17697bcf343c6743f0028cc3b5dd88bf0
+usb.current	0bd860493f81eb2a46173f6f5e44cc38331c8dbd
+usb-gadget-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+usb-serial-fixes	1e28eed17697bcf343c6743f0028cc3b5dd88bf0
+usb-chipidea-fixes	67a788c7c3e7b850a1dc196d7ae35562dc53a87f
+phy		da848f9a0e139bd0ad21afbdd425214d9f3d3b91
+staging.current	e78836ae76d20f38eed8c8c67f21db97529949da
+char-misc.current	01faae5193d6190b7b3aa93dae43f514e866d652
+soundwire-fixes	fde5d7f27108a444aa288ab9dfaa0a0c25e80b6d
+thunderbolt-fixes	0d02ec6b3136c73c09e7859f0d0e4e2c4c07b49b
+input-current	69d5ff3e9e51e23d5d81bf48480aa5671be67a71
+crypto-current	0de9dc80625b0ca1cb9730c5ed1c5a8cab538369
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	60c988bc154108bd522a21289e389143006a1ff0
+kselftest-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	868833fbffbe51c487df4f95d4de9194264a4b30
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	2fb164f0ce95e504e2688b4f984893c29ebd19ab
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
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+ide		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/ide.git#master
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
+Fri, 26 Mar 2021 08:40:30 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  87% (5564/6340)
+HEAD is now at 4ee998b0ef8b Merge tag 'clk-fixes-for-linus' of git://git.kernel.org/pub/scm/linux/kernel/git/clk/linux
+Merging origin/master (002322402daf Merge branch 'akpm' (patches from Andrew))
+$ git merge origin/master
+Updating 4ee998b0ef8b..002322402daf
+Fast-forward
+ .mailmap                                           |   3 +
+ Documentation/arm64/acpi_object_usage.rst          |  10 +-
+ Documentation/arm64/silicon-errata.rst             |   3 +
+ .../device_drivers/ethernet/amazon/ena.rst         |   2 +-
+ Documentation/networking/devlink/devlink-dpipe.rst |   2 +-
+ Documentation/networking/devlink/devlink-port.rst  |   4 +-
+ Documentation/networking/xfrm_device.rst           |   2 +-
+ MAINTAINERS                                        |  15 +-
+ arch/arm64/Kconfig                                 |  10 +
+ arch/arm64/include/asm/checksum.h                  |   2 +-
+ arch/arm64/include/asm/cpucaps.h                   |   3 +-
+ arch/arm64/include/asm/processor.h                 |   2 +
+ arch/arm64/include/asm/thread_info.h               |   2 +
+ arch/arm64/kernel/cpu_errata.c                     |   8 +
+ arch/arm64/kernel/cpufeature.c                     |   5 +-
+ arch/arm64/kernel/cpuinfo.c                        |   2 +-
+ arch/arm64/kernel/crash_dump.c                     |   2 +
+ arch/arm64/kernel/process.c                        |   2 +
+ arch/arm64/kernel/stacktrace.c                     |   9 +-
+ arch/arm64/mm/mmu.c                                |  21 +-
+ arch/ia64/kernel/err_inject.c                      |  22 +--
+ arch/ia64/kernel/mca.c                             |   2 +-
+ arch/x86/net/bpf_jit_comp.c                        |  31 ++-
+ drivers/infiniband/hw/cxgb4/cm.c                   |   4 +-
+ drivers/infiniband/hw/hns/hns_roce_hw_v2.c         |   4 +-
+ drivers/infiniband/hw/mlx5/devx.c                  |   2 +-
+ drivers/infiniband/hw/mlx5/qp.c                    |  18 +-
+ drivers/isdn/capi/kcapi.c                          |   4 +-
+ drivers/isdn/hardware/mISDN/mISDNipac.c            |   2 +-
+ drivers/mfd/intel_quark_i2c_gpio.c                 |   6 +-
+ drivers/net/arcnet/com20020-pci.c                  |  34 ++--
+ drivers/net/bonding/bond_main.c                    |   8 +-
+ drivers/net/can/c_can/c_can.c                      |  24 +--
+ drivers/net/can/c_can/c_can_pci.c                  |   3 +-
+ drivers/net/can/c_can/c_can_platform.c             |   6 +-
+ drivers/net/can/dev/netlink.c                      |   1 +
+ drivers/net/can/flexcan.c                          |   8 +-
+ drivers/net/can/kvaser_pciefd.c                    |   4 +
+ drivers/net/can/m_can/m_can.c                      |   5 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210326
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9799110825dba087c2bdce886977cf84dada2005

### Commit Message
```
[PATCH] ALSA: usb-audio: Disable USB autosuspend properly in
 setup_disable_autosuspend()

Rear audio on Lenovo ThinkStation P620 stops working after commit
1965c4364bdd ("ALSA: usb-audio: Disable autosuspend for Lenovo
ThinkStation P620"):
[    6.013526] usbcore: registered new interface driver snd-usb-audio
[    6.023064] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x100, wIndex = 0x0, type = 1
[    6.023083] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x202, wIndex = 0x0, type = 4
[    6.023090] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x100, wIndex = 0x0, type = 1
[    6.023098] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x202, wIndex = 0x0, type = 4
[    6.023103] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x100, wIndex = 0x0, type = 1
[    6.023110] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x202, wIndex = 0x0, type = 4
[    6.045846] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x100, wIndex = 0x0, type = 1
[    6.045866] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x202, wIndex = 0x0, type = 4
[    6.045877] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x100, wIndex = 0x0, type = 1
[    6.045886] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x202, wIndex = 0x0, type = 4
[    6.045894] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x100, wIndex = 0x0, type = 1
[    6.045908] usb 3-6: cannot get ctl value: req = 0x81, wValue = 0x202, wIndex = 0x0, type = 4

I overlooked the issue because when I was working on the said commit,
only the front audio is tested. Apology for that.

Changing supports_autosuspend in driver is too late for disabling
autosuspend, because it was already used by USB probe routine, so it can
break the balance on the following code that depends on
supports_autosuspend.

Fix it by using usb_disable_autosuspend() helper, and balance the
suspend count in disconnect callback.

Fixes: 1965c4364bdd ("ALSA: usb-audio: Disable autosuspend for Lenovo ThinkStati
```

### File: `sound/usb/card.c`

**Changed lines:**
```diff
+	chip->quirk_type = quirk->type;
+
+
+	if (chip->quirk_type & QUIRK_SETUP_DISABLE_AUTOSUSPEND)
+		usb_enable_autosuspend(interface_to_usbdev(intf));
```

### File: `sound/usb/quirks.c`

**Changed lines:**
```diff
-	driver->supports_autosuspend = 0;
+	usb_disable_autosuspend(interface_to_usbdev(iface));
```

### File: `sound/usb/usbaudio.h`

**Changed lines:**
```diff
+	uint16_t quirk_type;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c5aa956eaeb05fe87e33433d7fd9f5e4d23c7416

### Commit Message
```
[PATCH] ALSA: usb-audio: fix use after free in usb_audio_disconnect

The problem was in wrong "if" placement. chip->quirk_type is freed
in snd_card_free_when_closed(), but inside if statement it's accesed.

Fixes: 9799110825db ("ALSA: usb-audio: Disable USB autosuspend properly in setup_disable_autosuspend()")
Signed-off-by: Pavel Skripkin <paskripkin@gmail.com>
Cc: <stable@vger.kernel.org>
Link: https://lore.kernel.org/r/16da19126ff461e5e64a9aec648cce28fb8ed73e.1615242183.git.paskripkin@gmail.com
Signed-off-by: Takashi Iwai <tiwai@suse.de>
---
 sound/usb/card.c | 6 +++---
 1 file changed, 3 insertions(+), 3 deletions(-)
```

### File: `sound/usb/card.c`

**Changed lines:**
```diff
+	if (chip->quirk_type & QUIRK_SETUP_DISABLE_AUTOSUSPEND)
+		usb_enable_autosuspend(interface_to_usbdev(intf));
+
-
-	if (chip->quirk_type & QUIRK_SETUP_DISABLE_AUTOSUSPEND)
-		usb_enable_autosuspend(interface_to_usbdev(intf));
```
