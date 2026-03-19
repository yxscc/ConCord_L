# Patch Context: SYZBOT-89bd486af9427a9f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=03fb92a432ea5abe5909bca1455b7e44a9380480

### Commit Message
```
[PATCH] ath9k: hif_usb: fix race condition between usb_get_urb() and
 usb_kill_anchored_urbs()

Calls to usb_kill_anchored_urbs() after usb_kill_urb() on multiprocessor
systems create a race condition in which usb_kill_anchored_urbs() deallocates
the URB before the completer callback is called in usb_kill_urb(), resulting
in a use-after-free.
To fix this, add proper lock protection to usb_kill_urb() calls that can
possibly run concurrently with usb_kill_anchored_urbs().

Reported-by: syzbot+89bd486af9427a9fc605@syzkaller.appspotmail.com
Link: https://syzkaller.appspot.com/bug?id=cabffad18eb74197f84871802fd2c5117b61febf
Signed-off-by: Brooke Basile <brookebasile@gmail.com>
Signed-off-by: Kalle Valo <kvalo@codeaurora.org>
Link: https://lore.kernel.org/r/20200911071427.32354-1-brookebasile@gmail.com
---
 drivers/net/wireless/ath/ath9k/hif_usb.c | 19 +++++++++++++++++++
 1 file changed, 19 insertions(+)
```

### File: `drivers/net/wireless/ath/ath9k/hif_usb.c`

**Changed lines:**
```diff
+	spin_lock_irqsave(&hif_dev->tx.tx_lock, flags);
+		usb_get_urb(tx_buf->urb);
+		spin_unlock_irqrestore(&hif_dev->tx.tx_lock, flags);
+		list_del(&tx_buf->list);
+		usb_free_urb(tx_buf->urb);
+		kfree(tx_buf->buf);
+		kfree(tx_buf);
+		spin_lock_irqsave(&hif_dev->tx.tx_lock, flags);
+	spin_unlock_irqrestore(&hif_dev->tx.tx_lock, flags);
+	spin_lock_irqsave(&hif_dev->tx.tx_lock, flags);
+		usb_get_urb(tx_buf->urb);
+		spin_unlock_irqrestore(&hif_dev->tx.tx_lock, flags);
+		spin_lock_irqsave(&hif_dev->tx.tx_lock, flags);
+	spin_unlock_irqrestore(&hif_dev->tx.tx_lock, flags);
+	spin_lock_irqsave(&hif_dev->tx.tx_lock, flags);
+		usb_get_urb(tx_buf->urb);
+		spin_unlock_irqrestore(&hif_dev->tx.tx_lock, flags);
+		spin_lock_irqsave(&hif_dev->tx.tx_lock, flags);
+	spin_unlock_irqrestore(&hif_dev->tx.tx_lock, flags);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d012a7190fc1fd72ed48911e77ca97ba4521bccd

### Commit Message
```
[PATCH] Linux 5.9-rc2

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc1
+EXTRAVERSION = -rc2
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=148fdf990dee4efd23c1114811b205de9c966680

### Commit Message
```
[PATCH] Add linux-next specific files for 20201012

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   330 +
 Next/Trees        |   332 +
 Next/merge.log    | 18502 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 19165 insertions(+)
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
+origin		bbf5c979011a099af5dc76498918ed7df445635b
+fixes		9123e3a74ec7b934a4a099e98af6a61c2f80bbf5
+kbuild-current	e30d694c3381b565e043cf74b0bed059db1b4ac9
+arc-current	6364d1b41cc382db3b03cf33c57b6007ee8f09cf
+arm-current	9123e3a74ec7b934a4a099e98af6a61c2f80bbf5
+arm64-fixes	39e4716caa598a07a98598b2e7cd03055ce25fb9
+arm-soc-fixes	6869f774b1cd2bf20b4e4c5bfa13da311e02d495
+uniphier-fixes	48778464bb7d346b47157d21ffde2af6b2d39110
+drivers-memory-fixes	7ff3a2a626f7161c94fb58a0058dbdaedaa9d166
+m68k-current	382f429bb559fe991b1ece2e5e58c812e28b3ad8
+powerpc-fixes	0460534b532e5518c657c7d6492b9337d975eaa3
+s390-fixes	549738f15da0e5a00275977623be199fbbf7df50
+sparc		0a95a6d1a4cd6e10e70f8a6c93dc2ecd02e7d6ab
+fscrypt-current	2b4eae95c7361e0a147b838715c8baa1380a428f
+net		874fb9e2ca949b443cc419a4f2227cafd4381d39
+bpf		28802e7c0c9954218d1830f7507edc9d49b03a00
+ipsec		3fdd47c3b40ac48e6e6e5904cf24d12e6e073a96
+netfilter	7b50ee3dad2581dc022b4e32e55964d4fcdccf20
+ipvs		48d072c4e8cdb542ade06727c31d7851bcc40a89
+wireless-drivers	efb1676306f664625c0c546dd10d18d33c75e3fc
+mac80211		3fdd47c3b40ac48e6e6e5904cf24d12e6e073a96
+rdma-fixes	a1b8638ba1320e6684aa98233c15255eb803fac7
+sound-current	148ebf548a1af366fc797fcc7d03f0bb92b12a79
+sound-asoc-fixes	7ffe09eebf732f9c95623613fb706dada858c07d
+regmap-fixes	549738f15da0e5a00275977623be199fbbf7df50
+regulator-fixes	549738f15da0e5a00275977623be199fbbf7df50
+spi-fixes	d4f3a651ab82685c63e6fb38bec20b3ccf08c085
+pci-current	76a6b0b90d532ed9bb9f6069aa12859c185e5b99
+driver-core.current	856deb866d16e29bd65952e0289066f6078af773
+tty.current	ba4f184e126b751d1bffad5897f263108befc780
+usb.current	549738f15da0e5a00275977623be199fbbf7df50
+usb-gadget-fixes	51609fba0cca69206a213171ce0cdf2dfc9cb21d
+usb-serial-fixes	856deb866d16e29bd65952e0289066f6078af773
+usb-chipidea-fixes	2d79b3360dcc0a842398e2231d5cffb2c5d60cac
+phy		850280156f6421a404f2351bee07a0e7bedfd4c6
+staging.current	549738f15da0e5a00275977623be199fbbf7df50
+char-misc.current	856deb866d16e29bd65952e0289066f6078af773
+soundwire-fixes	3fbbf2148a406b3e350fe91e6fdd78eb42ecad24
+thunderbolt-fixes	549738f15da0e5a00275977623be199fbbf7df50
+input-current	5fc27b098dafb8e30794a9db0705074c7d766179
+crypto-current	1b0df11fde0f14a269a181b3b7f5122415bc5ed7
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	aae7a75a821a793ed6b8ad502a5890fb8e8f172d
+kselftest-fixes	aa803771a80aa2aa2d5cdd38434b369066fbb8fc
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	549738f15da0e5a00275977623be199fbbf7df50
+backlight-fixes	219d54332a09e8d8741c1e1982f5eae56099de85
+mtd-fixes	1afc0c89f6a155c54c76d65ffcf72cd1232daf3a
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
+Mon, 12 Oct 2020 08:50:29 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  61% (8209/13266)
+HEAD is now at 3d006ee42dde Merge tag 'drm-fixes-2020-10-08' of git://anongit.freedesktop.org/drm/drm
+Merging origin/master (bbf5c979011a Linux 5.9)
+$ git merge origin/master
+Updating 3d006ee42dde..bbf5c979011a
+Fast-forward
+ .mailmap                                           |   4 +-
+ Documentation/x86/boot.rst                         |   6 +-
+ MAINTAINERS                                        |  15 +-
+ Makefile                                           |   2 +-
+ arch/riscv/kernel/vmlinux.lds.S                    |   5 +-
+ arch/riscv/mm/init.c                               |   1 +
+ arch/x86/kernel/cpu/mce/core.c                     |   6 +-
+ block/partitions/ibm.c                             |   7 +-
+ block/scsi_ioctl.c                                 |   1 +
+ drivers/gpio/gpio-pca953x.c                        |  17 +-
+ drivers/gpio/gpiolib-cdev.c                        |   2 +-
+ drivers/gpu/drm/amd/amdgpu/soc15.c                 |  10 +-
+ drivers/gpu/drm/amd/display/amdgpu_dm/amdgpu_dm.c  |   2 +-
+ .../drm/amd/display/modules/power/power_helpers.c  |  19 +-
+ .../drm/amd/display/modules/power/power_helpers.h  |   4 +-
+ drivers/gpu/drm/amd/powerplay/navi10_ppt.c         |  14 +-
+ drivers/gpu/drm/amd/powerplay/sienna_cichlid_ppt.c |  14 +-
+ drivers/i2c/busses/i2c-meson.c                     |  52 ++--
+ drivers/i2c/busses/i2c-owl.c                       |   6 +
+ drivers/mmc/core/queue.c                           |   2 +-
+ drivers/net/dsa/ocelot/felix_vsc9959.c             |   2 +
+ drivers/net/dsa/ocelot/seville_vsc9953.c           |   2 +
+ drivers/net/ethernet/mscc/ocelot.c                 |  12 +-
+ drivers/net/ethernet/mscc/ocelot_vsc7514.c         |   2 +
+ drivers/net/ethernet/realtek/r8169_main.c          |   7 +
+ drivers/net/macsec.c                               |   4 +-
+ drivers/net/usb/qmi_wwan.c                         |   1 +
+ drivers/net/usb/rtl8150.c                          |  16 +-
+ drivers/nvme/host/core.c                           |   4 +-
+ drivers/power/supply/sbs-battery.c                 |   6 +
+ drivers/spi/spi-fsl-dspi.c                         |   5 +-
+ drivers/vdpa/Kconfig                               |   7 +-
+ drivers/vdpa/mlx5/net/mlx5_vnet.c                  |  20 +-
+ drivers/vhost/vdpa.c                               | 123 ++++++----
+ drivers/vhost/vhost.c                              |  33 ++-
+ fs/cifs/smb2ops.c                                  |   2 +-
+ fs/pipe.c                                          |  11 +-
+ include/linux/khugepaged.h                         |   5 +
+ include/linux/pagemap.h                            |   3 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20201012
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=34d4ddd359dbcdf6c5fb3f85a179243d7a1cb7f8

### Commit Message
```
[PATCH] selftests/timers: Turn off timeout setting

The following 4 tests in timers can take longer than the default 45
seconds that added in commit 852c8cbf34d3 ("selftests/kselftest/runner.sh:
Add 45 second timeout per test") to run:
  * nsleep-lat - 2m7.350s
  * set-timer-lat - 2m0.66s
  * inconsistency-check - 1m45.074s
  * raw_skew - 2m0.013s

Thus they will be marked as failed with the current 45s setting:
  not ok 3 selftests: timers: nsleep-lat # TIMEOUT
  not ok 4 selftests: timers: set-timer-lat # TIMEOUT
  not ok 6 selftests: timers: inconsistency-check # TIMEOUT
  not ok 7 selftests: timers: raw_skew # TIMEOUT

Disable the timeout setting for timers can make these tests finish
properly:
  ok 3 selftests: timers: nsleep-lat
  ok 4 selftests: timers: set-timer-lat
  ok 6 selftests: timers: inconsistency-check
  ok 7 selftests: timers: raw_skew

https://bugs.launchpad.net/bugs/1864626
Fixes: 852c8cbf34d3 ("selftests/kselftest/runner.sh: Add 45 second timeout per test")
Signed-off-by: Po-Hsu Lin <po-hsu.lin@canonical.com>
Acked-by: John Stultz <john.stultz@linaro.org>
Signed-off-by: Shuah Khan <skhan@linuxfoundation.org>
---
 tools/testing/selftests/timers/Makefile | 1 +
 tools/testing/selftests/timers/settings | 1 +
 2 files changed, 2 insertions(+)
 create mode 100644 tools/testing/selftests/timers/settings
```

### File: `tools/testing/selftests/timers/Makefile`

**Changed lines:**
```diff
+TEST_FILES := settings
```

### File: `tools/testing/selftests/timers/settings`

**Changed lines:**
```diff
+timeout=0
```
