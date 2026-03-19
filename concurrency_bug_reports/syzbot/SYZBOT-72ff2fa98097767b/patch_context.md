# Patch Context: SYZBOT-72ff2fa98097767b

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=7204eaa2c1f509066486f488c9dcb065d7484494

### Commit Message
```
[PATCH] Add linux-next specific files for 20200909

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  329 ++
 Next/Trees        |  331 ++
 Next/merge.log    | 9786 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10447 insertions(+)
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
+origin		34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8
+fixes		9123e3a74ec7b934a4a099e98af6a61c2f80bbf5
+kbuild-current	f4d51dffc6c01a9e94650d95ce0104964f8ae822
+arc-current	f4d51dffc6c01a9e94650d95ce0104964f8ae822
+arm-current	5c6360ee4a0e7f62de34341ad5d3c936f49b391d
+arm64-fixes	e0328feda79d9681b3e3245e6e180295550c8ee9
+arm-soc-fixes	9c8b0a9c37b757ae06f382668d5a80eae4921339
+uniphier-fixes	48778464bb7d346b47157d21ffde2af6b2d39110
+drivers-memory-fixes	7ff3a2a626f7161c94fb58a0058dbdaedaa9d166
+m68k-current	382f429bb559fe991b1ece2e5e58c812e28b3ad8
+powerpc-fixes	4c62285439f80f8996c38e0bda79b1125a192365
+s390-fixes	5c60ed283e1d87e161441bb273541a948ee96f6a
+sparc		0a95a6d1a4cd6e10e70f8a6c93dc2ecd02e7d6ab
+fscrypt-current	2b4eae95c7361e0a147b838715c8baa1380a428f
+net		19162fd4063a3211843b997a454b505edb81d5ce
+bpf		746f534a4809e07f427f7d13d10f3a6a9641e5c3
+ipsec		45a36a18d01907710bad5258d81f76c18882ad88
+netfilter	0c92411bb81de9bc516d6924f50289d8d5f880e5
+ipvs		7c7ab580db49cc7befe5f4b91bb1920cd6b07575
+wireless-drivers	1264c1e0cfe55e2d6c35e869244093195529af37
+mac80211		c8146fe292a726d71e302719df90b53e2f84f7a5
+rdma-fixes	28b0865714b315e318ac45c4fc9156f3d4649646
+sound-current	c3cdf189276c2a63da62ee250615bd55e3fb680d
+sound-asoc-fixes	887d57df56953db10b7e62d0eb974b362eadb51c
+regmap-fixes	f75aef392f869018f78cfedf3c320a6b3fcfda6b
+regulator-fixes	b40d843b2186b6cbd23bfb6664cfc1385f3c6028
+spi-fixes	a04336bc46574e65a97e92cc3e3ca0efb43bcc45
+pci-current	e338eecf3fe79054e8a31b8c39a1234b5acfdabe
+driver-core.current	1c30474826682bc970c3200700d8bcfa2b771278
+tty.current	f75aef392f869018f78cfedf3c320a6b3fcfda6b
+usb.current	a29c0adbb688ddee61b731804fb360898412fe7e
+usb-gadget-fixes	e9cc089610bd3b1ad3d08a532c647f94ccd89b33
+usb-serial-fixes	2bb70f0a4b238323e4e2f392fc3ddeb5b7208c9e
+usb-chipidea-fixes	2d79b3360dcc0a842398e2231d5cffb2c5d60cac
+phy		850280156f6421a404f2351bee07a0e7bedfd4c6
+staging.current	a139ffa40f0c24b753838b8ef3dcf6ad10eb7854
+char-misc.current	bd018a6a75cebb511bb55a0e7690024be975fe93
+soundwire-fixes	3fbbf2148a406b3e350fe91e6fdd78eb42ecad24
+thunderbolt-fixes	813050e0a9b871ac575abfd3d321f74916df609d
+input-current	c4440b8a457779adeec42c5e181cb4016f19ce0f
+crypto-current	1b0df11fde0f14a269a181b3b7f5122415bc5ed7
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	aae7a75a821a793ed6b8ad502a5890fb8e8f172d
+kselftest-fixes	5c1e4f7e9e49b6925b1fb5c507d2c614f3edb292
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	f4d51dffc6c01a9e94650d95ce0104964f8ae822
+backlight-fixes	219d54332a09e8d8741c1e1982f5eae56099de85
+mtd-fixes	f7e6b19bc76471ba03725fe58e0c218a3d6266c3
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
+uniphier-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-uniphier.git#fixes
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#ci-for-usb-stable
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 09 Sep 2020 10:00:01 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  91% (5796/6369)
+HEAD is now at f4d51dffc6c0 Linux 5.9-rc4
+Merging origin/master (34d4ddd359db Merge tag 'linux-kselftest-5.9-rc5' of git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest)
+$ git merge origin/master
+Updating f4d51dffc6c0..34d4ddd359db
+Fast-forward
+ Makefile                                           |   4 -
+ drivers/gpu/drm/i915/gem/i915_gem_execbuffer.c     | 314 +++++++++++++++++++--
+ drivers/gpu/drm/i915/gem/i915_gem_object.h         |   4 +
+ drivers/gpu/drm/i915/gem/i915_gem_pages.c          |  14 +
+ .../drm/i915/gem/selftests/i915_gem_execbuffer.c   |  21 +-
+ drivers/gpu/drm/msm/adreno/a2xx_gpu.c              |   5 +
+ drivers/gpu/drm/msm/adreno/a3xx_gpu.c              |  10 +
+ drivers/gpu/drm/msm/adreno/a4xx_gpu.c              |  10 +
+ drivers/gpu/drm/msm/adreno/a5xx_gpu.c              |  14 +-
+ drivers/gpu/drm/msm/adreno/a5xx_gpu.h              |   1 +
+ drivers/gpu/drm/msm/adreno/a5xx_preempt.c          |  25 +-
+ drivers/gpu/drm/msm/adreno/a6xx_gpu.c              |  13 +-
+ drivers/gpu/drm/msm/adreno/adreno_gpu.c            |  27 +-
+ drivers/gpu/drm/msm/msm_gpu.c                      |   2 +-
+ drivers/gpu/drm/msm/msm_gpu.h                      |  11 +
+ drivers/gpu/drm/msm/msm_ringbuffer.c               |   4 +-
+ drivers/scsi/libfc/fc_disc.c                       |   2 -
+ drivers/scsi/libsas/sas_ata.c                      |   5 +-
+ drivers/scsi/lpfc/lpfc_els.c                       |   7 +-
+ drivers/scsi/lpfc/lpfc_hw4.h                       |   2 +-
+ drivers/scsi/lpfc/lpfc_init.c                      |   1 -
+ drivers/scsi/lpfc/lpfc_version.h                   |   2 +-
+ drivers/scsi/megaraid/megaraid_sas_fusion.c        |   2 +-
+ drivers/scsi/mpt3sas/mpt3sas_base.c                |   2 +-
+ drivers/scsi/pm8001/pm8001_sas.c                   |   2 +-
+ drivers/scsi/qla2xxx/qla_def.h                     |   2 +-
+ drivers/scsi/qla2xxx/qla_init.c                    |   6 +-
+ drivers/target/iscsi/iscsi_target.c                |  17 +-
+ drivers/target/iscsi/iscsi_target_login.c          |   6 +-
+ drivers/target/iscsi/iscsi_target_login.h          |   3 +-
+ drivers/target/iscsi/iscsi_target_nego.c           |   3 +-
+ tools/testing/selftests/timers/Makefile            |   1 +
+ tools/testing/selftests/timers/settings            |   1 +
+ 33 files changed, 452 insertions(+), 91 deletions(-)
+ create mode 100644 tools/testing/selftests/timers/settings
+Merging fixes/fixes (9123e3a74ec7 Linux 5.9-rc1)
+$ git merge fixes/fixes
+Already up to date.
+Merging kbuild-current/fixes (f4d51dffc6c0 Linux 5.9-rc4)
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20200909
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=26027945c94a1dfe67ea39f676f5a31276951159

### Commit Message
```
[PATCH] Add linux-next specific files for 20200724

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   327 +
 Next/Trees        |   329 +
 Next/merge.log    | 15599 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16256 insertions(+)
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
+origin		f37e99aca03f63aa3f2bd13ceaf769455d12c4b0
+fixes		dbf24e30ce2e85e501ddaba0e00db48b4716f04b
+kbuild-current	ca9b31f6bb9c6aa9b4e5f0792f39a97bbffb8c51
+arc-current	11ba468877bb23f28956a35e896356252d63c983
+arm-current	5c6360ee4a0e7f62de34341ad5d3c936f49b391d
+arm-soc-fixes	7c8c70ba5c15adcd9785aa7b17431a9d3fe7f717
+uniphier-fixes	48778464bb7d346b47157d21ffde2af6b2d39110
+arm64-fixes	7b7891c7bdfd61fc9ed6747a0a05efe2394dddc6
+m68k-current	3381df0954199458fa3993db72fb427f0ed1e43b
+powerpc-fixes	f0479c4bcbd92d1a457d4a43bcab79f29d11334a
+s390-fixes	0cfa112b33aba4473b00151c75b87818a835702a
+sparc		17ec0a17e90f4b761025a6b80c8d458b9d5f9ddd
+fscrypt-current	2b4eae95c7361e0a147b838715c8baa1380a428f
+net		32818c075c54bb0cae44dd6f7ab00b01c52b8372
+bpf		5b801dfb7feb2738975d80223efc2fc193e55573
+ipsec		0a266f8954e29139654dcca529be099f3404b61c
+netfilter	8210e344ccb798c672ab237b1a4f241bda08909b
+ipvs		eadede5f936276e93e62834ffbe1550d305e0921
+wireless-drivers	1cfd3426ef989b83fa6176490a38777057e57f6c
+mac80211		8ff41cc21714704ef0158a546c3c4d07fae2c952
+rdma-fixes	a862192e9227ad46e0447fd0a03869ba1b30d16f
+sound-current	3da87ec67a491b9633a82045896c076b794bf938
+sound-asoc-fixes	f18b655a59a48443f25101de54449b920df0c80a
+regmap-fixes	2b0f61e27f75f0f53d51dcbf334aaba21eb27109
+regulator-fixes	ba47d845d715a010f7b51f6f89bae32845e6acb7
+spi-fixes	ab7ab9c5789bdead8bf9c42d0f18cc46b59d195a
+pci-current	d08c30d7a0d1826f771f16cde32bd86e48401791
+driver-core.current	29c4a54bc645c8b6745eeb58519e9ad794ceb419
+tty.current	033724d6864245a11f8e04c066002e6ad22b3fd0
+usb.current	0b987032f8b58ef51cc8a042f46cc0cf1f277172
+usb-gadget-fixes	8778eb0927ddcd3f431805c37b78fa56481aeed9
+usb-serial-fixes	ba47d845d715a010f7b51f6f89bae32845e6acb7
+usb-chipidea-fixes	2d79b3360dcc0a842398e2231d5cffb2c5d60cac
+phy		38b1927e5bf9bcad4a2e33189ef1c5569f9599ba
+staging.current	faaff9765664009c1c7c65551d32e9ed3b1dda8f
+char-misc.current	92d232d176041db5b033dd7b7f7f2cf343f82237
+soundwire-fixes	bf6d6e68d2028a2d82f4c106f50ec75cc1e6ef89
+thunderbolt-fixes	ba47d845d715a010f7b51f6f89bae32845e6acb7
+input-current	a50ca29523b18baea548bdf5df9b4b923c2bb4f6
+crypto-current	e04ec0de61c1eb9693179093e83ab8ca68a30d08
+ide		b3a9e3b9622ae10064826dccb4f7a52bd88c7407
+vfio-fixes	b872d0640840018669032b20b6375a478ed1f923
+kselftest-fixes	3c01655ac82eb6d1cc2cfe9507031f1b5e0a6df1
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	87730ccbddcb48478b1b88e88b14e73424130764
+backlight-fixes	219d54332a09e8d8741c1e1982f5eae56099de85
+mtd-fixes	210bec567936d3c5d1f980d3f767e524fd891ea2
+mfd-fixes	603d9299da32955d49995738541f750f2ae74839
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
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#master
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+uniphier-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-uniphier.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#ci-for-usb-stable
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
+Fri, 24 Jul 2020 08:32:48 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  63% (6591/10426)
+HEAD is now at 8c26c87b0532 Merge tag 'sound-5.8-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound into master
+Merging origin/master (f37e99aca03f Merge tag 's390-5.8-6' of git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux into master)
+$ git merge origin/master
+Updating 8c26c87b0532..f37e99aca03f
+Fast-forward
+ MAINTAINERS                                        |   1 +
+ arch/s390/kernel/perf_cpum_cf_events.c             |   4 +-
+ arch/x86/include/asm/iosf_mbi.h                    |   1 +
+ drivers/staging/media/atomisp/Kconfig              |   2 +-
+ drivers/staging/media/atomisp/Makefile             |   6 +-
+ drivers/staging/media/atomisp/i2c/atomisp-ov2680.c |   6 +-
+ .../media/atomisp/i2c/ov5693/atomisp-ov5693.c      |   6 +-
+ .../media/atomisp/include/linux/atomisp_platform.h |   1 +
+ drivers/staging/media/atomisp/pci/atomisp-regs.h   |   3 -
+ drivers/staging/media/atomisp/pci/atomisp_acc.c    |   4 +-
+ drivers/staging/media/atomisp/pci/atomisp_cmd.c    |  59 +--
+ drivers/staging/media/atomisp/pci/atomisp_cmd.h    |   4 +-
+ drivers/staging/media/atomisp/pci/atomisp_compat.h |   2 -
+ .../media/atomisp/pci/atomisp_compat_css20.c       |  70 ++-
+ .../media/atomisp/pci/atomisp_compat_css20.h       |   2 +-
+ drivers/staging/media/atomisp/pci/atomisp_drvfs.c  |  14 +-
+ drivers/staging/media/atomisp/pci/atomisp_drvfs.h  |   2 +-
+ .../media/atomisp/pci/atomisp_gmin_platform.c      | 537 ++++++++++++++-------
+ .../staging/media/atomisp/pci/atomisp_internal.h   |   2 +-
+ drivers/staging/media/atomisp/pci/atomisp_ioctl.c  |  19 +-
+ drivers/staging/media/atomisp/pci/atomisp_v4l2.c   | 285 +++++------
+ .../media/atomisp/pci/base/refcount/src/refcount.c |  28 +-
+ drivers/staging/media/atomisp/pci/hive_types.h     |  24 +-
+ drivers/staging/media/atomisp/pci/hmm/hmm.c        |  10 +-
+ .../media/atomisp/pci/isp2400_system_global.h      | 302 ------------
+ .../media/atomisp/pci/isp2400_system_local.h       | 321 ------------
+ .../media/atomisp/pci/isp2401_system_global.h      | 410 +---------------
+ .../media/atomisp/pci/isp2401_system_local.h       | 402 ---------------
+ drivers/staging/media/atomisp/pci/sh_css.c         |   9 +-
+ drivers/staging/media/atomisp/pci/system_global.h  | 395 +++++++++++++++
+ drivers/staging/media/atomisp/pci/system_local.c   | 179 +++++++
+ drivers/staging/media/atomisp/pci/system_local.h   | 104 +++-
+ fs/exfat/dir.c                                     |   2 +-
+ fs/exfat/exfat_fs.h                                |   2 +-
+ fs/exfat/file.c                                    |   2 +-
+ fs/exfat/nls.c                                     |   8 +-
+ .../perf/pmu-events/arch/s390/cf_z15/extended.json |   2 +-
+ 37 files changed, 1291 insertions(+), 1939 deletions(-)
+ delete mode 100644 drivers/staging/media/atomisp/pci/isp2400_system_local.h
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20200724
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8b404f46dd6ab845d0fa794679329d4089281ccb

### Commit Message
```
[PATCH] xfrm: interface: not xfrmi_ipv6/ipip_handler twice

As we did in the last 2 patches for vti(6), this patch is to define a
new xfrm_tunnel object 'xfrmi_ipip6_handler' to register for AF_INET6,
and a new xfrm6_tunnel object 'xfrmi_ip6ip_handler' to register for
AF_INET.

Signed-off-by: Xin Long <lucien.xin@gmail.com>
Signed-off-by: Steffen Klassert <steffen.klassert@secunet.com>
---
 net/xfrm/xfrm_interface.c | 22 ++++++++++++++++++----
 1 file changed, 18 insertions(+), 4 deletions(-)
```

### File: `net/xfrm/xfrm_interface.c`

**Changed lines:**
```diff
+
+static struct xfrm6_tunnel xfrmi_ip6ip_handler __read_mostly = {
+	.handler	=	xfrmi6_rcv_tunnel,
+	.cb_handler	=	xfrmi_rcv_cb,
+	.err_handler	=	xfrmi6_err,
+	.priority	=	-1,
+};
+
+static struct xfrm_tunnel xfrmi_ipip6_handler __read_mostly = {
+	.handler	=	xfrmi4_rcv_tunnel,
+	.cb_handler	=	xfrmi_rcv_cb,
+	.err_handler	=	xfrmi4_err,
+	.priority	=	-1,
+};
-	err = xfrm4_tunnel_register(&xfrmi_ipip_handler, AF_INET6);
+	err = xfrm4_tunnel_register(&xfrmi_ipip6_handler, AF_INET6);
-	xfrm4_tunnel_deregister(&xfrmi_ipip_handler, AF_INET6);
+	xfrm4_tunnel_deregister(&xfrmi_ipip6_handler, AF_INET6);
-	err = xfrm6_tunnel_register(&xfrmi_ipv6_handler, AF_INET);
+	err = xfrm6_tunnel_register(&xfrmi_ip6ip_handler, AF_INET);
-	xfrm6_tunnel_deregister(&xfrmi_ipv6_handler, AF_INET);
+	xfrm6_tunnel_deregister(&xfrmi_ip6ip_handler, AF_INET);
```
