# Patch Context: SYZBOT-534d1c3c0c08473d

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=3d7cb67369a08d4933713290acf458990a50b6f9

### Commit Message
```
[PATCH] x86/mm: try VMA lock-based page fault handling first

Attempt VMA lock-based page fault handling first, and fall back to the
existing mmap_lock-based handling if that fails.

Link: https://lkml.kernel.org/r/20230227173632.3292573-30-surenb@google.com
Signed-off-by: Suren Baghdasaryan <surenb@google.com>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 arch/x86/Kconfig    |  1 +
 arch/x86/mm/fault.c | 36 ++++++++++++++++++++++++++++++++++++
 2 files changed, 37 insertions(+)
```

### File: `arch/x86/Kconfig`

**Changed lines:**
```diff
+	select ARCH_SUPPORTS_PER_VMA_LOCK
```

### File: `arch/x86/mm/fault.c`

**Changed lines:**
```diff
+#include <linux/mm.h>			/* find_and_lock_vma() */
+#ifdef CONFIG_PER_VMA_LOCK
+	if (!(flags & FAULT_FLAG_USER))
+		goto lock_mmap;
+
+	vma = lock_vma_under_rcu(mm, address);
+	if (!vma)
+		goto lock_mmap;
+
+	if (unlikely(access_error(error_code, vma))) {
+		vma_end_read(vma);
+		goto lock_mmap;
+	}
+	fault = handle_mm_fault(vma, address, flags | FAULT_FLAG_VMA_LOCK, regs);
+	vma_end_read(vma);
+
+	if (!(fault & VM_FAULT_RETRY)) {
+		count_vm_vma_lock_event(VMA_LOCK_SUCCESS);
+		goto done;
+	}
+	count_vm_vma_lock_event(VMA_LOCK_RETRY);
+
+	/* Quick path to respond to signals */
+	if (fault_signal_pending(fault, regs)) {
+		if (!user_mode(regs))
+			kernelmode_fixup_or_oops(regs, error_code, address,
+						 SIGBUS, BUS_ADRERR,
+						 ARCH_DEFAULT_PKEY);
+		return;
+	}
+lock_mmap:
+#endif /* CONFIG_PER_VMA_LOCK */
+
+#ifdef CONFIG_PER_VMA_LOCK
+done:
+#endif
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1716a175592aff9549a0c07aac8f9cadd03003f5

### Commit Message
```
[PATCH] Add linux-next specific files for 20230301

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  358 +++++++
 Next/Trees        |  360 +++++++
 Next/merge.log    | 2327 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 3046 insertions(+)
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
+origin		e492250d5252635b6c97d52eddf2792ec26f1ec1
+fixes		9c9155a3509a2ebdb06d77c7a621e9685c802eac
+mm-hotfixes	b2ed4bee23eb0655860d52aab623a8a151978740
+kbuild-current	22e46f6480e83bcf49b6d5e6b66c81872c97a902
+arc-current	30a0b95b1335e12efef89dd78518ed3e4a71a763
+arm-current	2f62847cf6ae49a54515421f67b1badffaa805f3
+arm64-fixes	853e2dac25c15f7431dfe59805de1bada34c96e9
+arm-soc-fixes	9f79762ef8d90a6fab85e4ac0d153bdd8b4868ca
+davinci-current	1b929c02afd37871d5afb9d498426f83432e71c2
+drivers-memory-fixes	cb8fd6f75775165390ededea8799b60d93d9fe3e
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	1e5b5df65af99013b4d31607ddb3ca5731dbe44d
+powerpc-fixes	c9c3395d5e3dcc6daee66c6908354d47bf98cb0c
+s390-fixes	f3dd0c53370e70c0f9b7e931bbec12916f3bb8cc
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	31e1be62abdebc28bd51d0999a25f0eea535b5af
+fsverity-current	ef7592e466ef7b2595fdfdfd23559a779f4b211a
+net		8f9850dd8d23c1290cb642ce9548a440da5771ec
+bpf		2d311f480b52eeb2e1fd432d64b78d82952c3808
+ipsec		c276a706ea1f51cf9723ed8484feceaf961b8f89
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		fd2a55e74a991ae5ff531c9da52963277dc7fbd5
+wireless	52fd90638a7269be2a6f6cf1e4dea6724f8e13b6
+rdma-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+sound-current	e97fc9cffbb9f372b53b42c36cd7b20aab44a554
+sound-asoc-fixes	f55b0f7c354b2fbb29a6d19711967d6802665f57
+regmap-fixes	697c3892d825fb78f42ec8e53bed065dd728db3e
+regulator-fixes	c361e8d45e52f48375cddf37f92f3e0e6b8b46c3
+spi-fixes	88e0861f52c5d05962fd3e4548be0efa8c639a2c
+pci-current	1b929c02afd37871d5afb9d498426f83432e71c2
+driver-core.current	0c058fb94ae0e2a68639f4569de1c3abf5df7ad7
+tty.current	489fa31ea873282b41046d412ec741f93946fc2d
+usb.current	489fa31ea873282b41046d412ec741f93946fc2d
+usb-serial-fixes	4ec5183ec48656cec489c49f989c508b68b518e3
+phy		2241ab53cbb5cdb08a6b2d4688feb13971058f65
+staging.current	489fa31ea873282b41046d412ec741f93946fc2d
+iio-fixes	03fada47311a3e668f73efc9278c4a559e64ee85
+counter-current	1b929c02afd37871d5afb9d498426f83432e71c2
+char-misc.current	489fa31ea873282b41046d412ec741f93946fc2d
+soundwire-fixes	1b929c02afd37871d5afb9d498426f83432e71c2
+thunderbolt-fixes	c9c3395d5e3dcc6daee66c6908354d47bf98cb0c
+input-current	7ae9fb1b7ecbb5d85d07857943f677fd1a559b18
+crypto-current	660ca9470f9c613fa2c71a123a9469c80a697ee4
+vfio-fixes	51cdc8bc120ef6e42f6fb758341f5d91bc955952
+kselftest-fixes	a49fb7218ed84a4c5e6c56b9fd933498b9730912
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	2241ab53cbb5cdb08a6b2d4688feb13971058f65
+backlight-fixes	88603b6dc419445847923fcb7fe5080067a30f98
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
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#master
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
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
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 01 Mar 2023 08:35:50 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 982818426a0f Merge tag 'arm-fixes-6.3-1' of git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc
+Merging origin/master (e492250d5252 Merge tag 'pwm/for-6.3-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/thierry.reding/linux-pwm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 982818426a0f..e492250d5252
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-fs-f2fs            |  80 ++-
+ .../bindings/pwm/mediatek,mt2712-pwm.yaml          |  93 +++
+ .../devicetree/bindings/pwm/pwm-mediatek.txt       |  52 --
+ .../bindings/pwm/snps,dw-apb-timers-pwm2.yaml      |  68 +++
+ Documentation/filesystems/f2fs.rst                 |   2 +-
+ Documentation/netlink/specs/netdev.yaml            |   2 +-
+ Documentation/networking/msg_zerocopy.rst          |   6 +-
+ MAINTAINERS                                        |   1 +
+ drivers/mfd/ocelot-core.c                          |   2 +-
+ drivers/net/dsa/ocelot/felix_vsc9959.c             |   2 +-
+ drivers/net/dsa/ocelot/ocelot_ext.c                |   3 +-
+ drivers/net/dsa/ocelot/seville_vsc9953.c           |   4 +-
+ drivers/net/ethernet/ibm/ibmvnic.c                 |   4 +-
+ drivers/net/ethernet/intel/Kconfig                 |   4 +-
+ drivers/net/ethernet/intel/ice/Makefile            |   2 +-
+ drivers/net/ethernet/intel/ice/ice_gnss.h          |   4 +-
+ .../ethernet/marvell/octeontx2/nic/otx2_flows.c    |   2 +-
+ .../net/ethernet/marvell/octeontx2/nic/otx2_txrx.c |  76 ++-
+ drivers/net/ethernet/mellanox/mlx5/core/ecpf.c     |   4 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/ptp.c   |  25 +-
+ .../net/ethernet/mellanox/mlx5/core/en/rep/tc.c    |   3 +-
+ .../ethernet/mellanox/mlx5/core/en/tc/act_stats.c  |   2 +-
+ drivers/net/ethernet/mellanox/mlx5/core/en/txrx.h  |   4 +-
+ drivers/net/ethernet/mellanox/mlx5/core/en_stats.c |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/en_stats.h |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/en_tc.c    |  59 --
+ .../ethernet/mellanox/mlx5/core/eswitch_offloads.c |   3 +-
+ .../net/ethernet/mellanox/mlx5/core/lib/geneve.c   |   1 +
+ .../mellanox/mlx5/core/lib/ipsec_fs_roce.c         |  13 +-
+ drivers/net/ethernet/mellanox/mlx5/core/sriov.c    |   4 +
+ drivers/net/ethernet/qlogic/qede/qede_main.c       |  21 +-
+ drivers/net/ethernet/sun/sunhme.c                  |   6 +-
+ drivers/net/mdio/mdio-mscc-miim.c                  |   9 +-
+ drivers/net/phy/phy-c45.c                          |  56 +-
+ drivers/net/phy/phy_device.c                       |  21 +-
+ drivers/net/wireless/ath/ath11k/pci.c              |   2 +-
+ drivers/net/wireless/mediatek/mt76/usb.c           |   1 +
+ drivers/net/xen-netback/netback.c                  |   5 -
+ drivers/nfc/st-nci/se.c                            |   6 +
+ drivers/nfc/st21nfca/se.c                          |   6 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230301
```
