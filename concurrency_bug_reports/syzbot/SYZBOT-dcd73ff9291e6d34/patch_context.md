# Patch Context: SYZBOT-dcd73ff9291e6d34

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1e1b28b936aed946122b4e0991e7144fdbbfd77e

### Commit Message
```
[PATCH] Add linux-next specific files for 20220513

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   349 +
 Next/Trees        |   351 +
 Next/merge.log    | 16176 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16877 insertions(+)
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
+origin		f3f19f939c11925dadd3f4776f99f8c278a7017b
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	5cf53e9ca501e5f462a10d4102065881d27fc5e1
+kbuild-current	3123109284176b1532874591f7c81f3837bbdc17
+arc-current	c6ed4d84a2c49de7d6f490144cca7b4a4831fb6e
+arm-current	9be4c88bb7924f68f88cfd47d925c2d046f51a73
+arm64-fixes	51f559d66527e238f9a5f82027bff499784d4eac
+arm-soc-fixes	609a097f5f0687539490625523ec3075b7d404b8
+drivers-memory-fixes	73039c6c7f36f90391626222438f5f32742e959e
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	0d52a01a266ba21840c7cb02e1de39c503759dda
+powerpc-fixes	ee8348496c77e3737d0a6cda307a521f2cff954f
+s390-fixes	a06afe8383080c630a7a528b8382fc6bb4925b61
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		f3f19f939c11925dadd3f4776f99f8c278a7017b
+bpf		a48ab883c4a9289694b82cacd95385b8f2367b20
+ipsec		79396934e289dbc501316c1d1f975bb4c88ae460
+netfilter	05ae2fba821c4d122ab4ba3e52144e21586c4010
+ipvs		05ae2fba821c4d122ab4ba3e52144e21586c4010
+wireless	a36e07dfe6ee71e209383ea9288cd8d1617e14f9
+rdma-fixes	c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a
+sound-current	309d7363ca3d9fcdb92ff2d958be14d7e8707f68
+sound-asoc-fixes	8b2abf363c7ba80ab492ba5e22cee23bb63442ef
+regmap-fixes	3123109284176b1532874591f7c81f3837bbdc17
+regulator-fixes	b11b3d21a94d66bc05d1142e0b210bfa316c62be
+spi-fixes	0cf8d32600cf5660ee45d421f1b6e3a129ca58b6
+pci-current	3b0b6e2182ffffa8143349c078d1e2f4c7ee1249
+driver-core.current	575f00edea0a7117e6a4337800ebf62e2a1d09d6
+tty.current	401fb66a355eb0f22096cf26864324f8e63c7d78
+usb.current	1645eee0d7f623660e6ce0f1aef4591788a0c9da
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	870b1eee2d844727b06e238c121d260bc5645580
+phy		2c8045d48dee703ad8eab2be7d6547765a89c069
+staging.current	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+iio-fixes	fe18894930a025617114aa8ca0adbf94d5bffe89
+counter-fixes	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+char-misc.current	fe503887eed6ea528e144ec8dacfa1d47aa701ac
+soundwire-fixes	3123109284176b1532874591f7c81f3837bbdc17
+thunderbolt-fixes	c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a
+input-current	4352e23a7ff2f8a4ff229dd1283ed2f2b708ec51
+crypto-current	aa8e73eed7d3084c18dd16d195748661c7e881b5
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	e8f0c89659323f3ddf60dcedcd56fe3ac36a37bf
+modules-fixes	dc0ce6cc4b133f5f2beb8b47dacae13a7d283c2c
+dmaengine-fixes	9889fc4f19e005b258196d801a097b9ca0252683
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
+Fri, 13 May 2022 08:21:50 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  68% (7407/10767)
+HEAD is now at feb9c5e19e91 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost
+Merging origin/master (f3f19f939c11 Merge tag 'net-5.18-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating feb9c5e19e91..f3f19f939c11
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   1 +
+ MAINTAINERS                                        |   5 +-
+ drivers/net/dsa/bcm_sf2.c                          |   3 +
+ drivers/net/dsa/ocelot/felix.c                     |   7 +-
+ .../net/ethernet/aquantia/atlantic/aq_pci_func.c   |   4 +-
+ drivers/net/ethernet/aquantia/atlantic/aq_ring.c   |  20 +-
+ .../ethernet/aquantia/atlantic/hw_atl/hw_atl_b0.c  |   7 +
+ drivers/net/ethernet/broadcom/genet/bcmgenet.c     |   4 +
+ drivers/net/ethernet/chelsio/cxgb4/t4_hw.c         |  10 +-
+ drivers/net/ethernet/dec/tulip/tulip_core.c        |   5 +-
+ drivers/net/ethernet/intel/i40e/i40e_main.c        |  27 +-
+ drivers/net/ethernet/intel/ice/ice.h               |   1 +
+ drivers/net/ethernet/intel/ice/ice_idc.c           |  25 +-
+ drivers/net/ethernet/intel/ice/ice_main.c          |   2 +
+ drivers/net/ethernet/intel/ice/ice_ptp.c           |  10 +-
+ drivers/net/ethernet/intel/ice/ice_virtchnl.c      |  68 +++--
+ drivers/net/ethernet/mediatek/mtk_ppe.c            |   2 +-
+ .../net/ethernet/mellanox/mlxsw/spectrum_ipip.c    |  11 +-
+ drivers/net/ethernet/mscc/ocelot.c                 |  11 +-
+ drivers/net/ethernet/mscc/ocelot_flower.c          |   9 +-
+ drivers/net/ethernet/mscc/ocelot_vcap.c            |   9 +-
+ .../net/ethernet/pensando/ionic/ionic_bus_pci.c    |   3 +-
+ drivers/net/ethernet/sfc/ef10.c                    |   5 +
+ drivers/net/ethernet/sfc/efx_channels.c            |   7 +-
+ drivers/net/ethernet/sfc/ptp.c                     |  14 +-
+ drivers/net/ethernet/sfc/ptp.h                     |   1 +
+ drivers/net/ethernet/stmicro/stmmac/stmmac_pci.c   |   4 +-
+ drivers/net/phy/micrel.c                           |  10 +-
+ drivers/net/phy/phy.c                              |   7 +-
+ drivers/net/wireless/ath/ath11k/core.c             |   1 +
+ drivers/net/wireless/ath/ath11k/core.h             |  13 +-
+ drivers/net/wireless/ath/ath11k/mac.c              |  71 +++--
+ drivers/net/wireless/ath/ath11k/mac.h              |   2 +-
+ drivers/net/wireless/ath/ath11k/reg.c              |  43 ++--
+ drivers/net/wireless/ath/ath11k/reg.h              |   2 +-
+ drivers/net/wireless/ath/ath11k/wmi.c              |  16 +-
+ drivers/net/wireless/intel/iwlwifi/iwl-dbg-tlv.c   |   2 +-
+ drivers/net/wireless/mac80211_hwsim.c              |  10 +-
+ drivers/ptp/ptp_ocp.c                              |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220513
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=99bd3cb0d12e85d5114425353552121ec8f93adc

### Commit Message
```
[PATCH 1/4] bcachefs: Fix build on parisc by avoiding __multi3()

The gcc compiler on paric does support the __int128 type, although the
architecture does not have native 128-bit support.

The effect is, that the bcachefs u128_square() function will pull in the
libgcc __multi3() helper, which breaks the kernel build when bcachefs is
built as module since this function isn't currently exported in
arch/parisc/kernel/parisc_ksyms.c.
The build failure can be seen in the latest debian kernel build at:
https://buildd.debian.org/status/fetch.php?pkg=linux&arch=hppa&ver=6.7.1-1%7Eexp1&stamp=1706132569&raw=0

We prefer to not export that symbol, so fall back to the optional 64-bit
implementation provided by bcachefs and thus avoid usage of __multi3().

Signed-off-by: Helge Deller <deller@gmx.de>
Cc: Kent Overstreet <kent.overstreet@linux.dev>
Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/mean_and_variance.h | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/bcachefs/mean_and_variance.h`

**Changed lines:**
```diff
-#if defined(__SIZEOF_INT128__) && defined(__KERNEL__)
+#if defined(__SIZEOF_INT128__) && defined(__KERNEL__) && !defined(CONFIG_PARISC)
```

### File: `fs/bcachefs/fs-ioctl.c`

**Changed lines:**
```diff
+	dir = d_inode(path.dentry);
-	dir = d_inode(path.dentry);
-	inode_unlock(dir);
+	inode_unlock(dir);
```

### File: `fs/bcachefs/thread_with_file.c`

**Changed lines:**
```diff
-	fd_install(fd, file);
+	fd_install(fd, file);
```

### File: `fs/bcachefs/util.c`

**Changed lines:**
```diff
-	if (time_after64(end, stats->last_event)) {
+	if (stats->last_event && time_after64(end, stats->last_event)) {
-		stats->last_event = end;
+
+	stats->last_event = end;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f1acf1ac84d2ae97b7889b87223c1064df850069

### Commit Message
```
[PATCH] net:rds: Fix possible deadlock in rds_message_put

Functions rds_still_queued and rds_clear_recv_queue lock a given socket
in order to safely iterate over the incoming rds messages. However
calling rds_inc_put while under this lock creates a potential deadlock.
rds_inc_put may eventually call rds_message_purge, which will lock
m_rs_lock. This is the incorrect locking order since m_rs_lock is
meant to be locked before the socket. To fix this, we move the message
item to a local list or variable that wont need rs_recv_lock protection.
Then we can safely call rds_inc_put on any item stored locally after
rs_recv_lock is released.

Fixes: bdbe6fbc6a2f ("RDS: recv.c")
Reported-by: syzbot+f9db6ff27b9bfdcfeca0@syzkaller.appspotmail.com
Reported-by: syzbot+dcd73ff9291e6d34b3ab@syzkaller.appspotmail.com
Signed-off-by: Allison Henderson <allison.henderson@oracle.com>
Link: https://lore.kernel.org/r/20240209022854.200292-1-allison.henderson@oracle.com
Signed-off-by: Paolo Abeni <pabeni@redhat.com>
---
 net/rds/recv.c | 13 +++++++++++--
 1 file changed, 11 insertions(+), 2 deletions(-)
```

### File: `net/rds/recv.c`

**Changed lines:**
```diff
+	struct rds_incoming *to_drop = NULL;
-			rds_inc_put(inc);
+			to_drop = inc;
+	if (to_drop)
+		rds_inc_put(to_drop);
+
+	LIST_HEAD(to_drop);
+		list_move(&inc->i_item, &to_drop);
+	}
+	write_unlock_irqrestore(&rs->rs_recv_lock, flags);
+
+	list_for_each_entry_safe(inc, tmp, &to_drop, i_item) {
-	write_unlock_irqrestore(&rs->rs_recv_lock, flags);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git//commit/?id=1e1b28b936aed946122b4e0991e7144fdbbfd77e

### Commit Message
```
[PATCH] Add linux-next specific files for 20220513

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   349 +
 Next/Trees        |   351 +
 Next/merge.log    | 16176 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16877 insertions(+)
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
+origin		f3f19f939c11925dadd3f4776f99f8c278a7017b
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	5cf53e9ca501e5f462a10d4102065881d27fc5e1
+kbuild-current	3123109284176b1532874591f7c81f3837bbdc17
+arc-current	c6ed4d84a2c49de7d6f490144cca7b4a4831fb6e
+arm-current	9be4c88bb7924f68f88cfd47d925c2d046f51a73
+arm64-fixes	51f559d66527e238f9a5f82027bff499784d4eac
+arm-soc-fixes	609a097f5f0687539490625523ec3075b7d404b8
+drivers-memory-fixes	73039c6c7f36f90391626222438f5f32742e959e
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	0d52a01a266ba21840c7cb02e1de39c503759dda
+powerpc-fixes	ee8348496c77e3737d0a6cda307a521f2cff954f
+s390-fixes	a06afe8383080c630a7a528b8382fc6bb4925b61
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		f3f19f939c11925dadd3f4776f99f8c278a7017b
+bpf		a48ab883c4a9289694b82cacd95385b8f2367b20
+ipsec		79396934e289dbc501316c1d1f975bb4c88ae460
+netfilter	05ae2fba821c4d122ab4ba3e52144e21586c4010
+ipvs		05ae2fba821c4d122ab4ba3e52144e21586c4010
+wireless	a36e07dfe6ee71e209383ea9288cd8d1617e14f9
+rdma-fixes	c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a
+sound-current	309d7363ca3d9fcdb92ff2d958be14d7e8707f68
+sound-asoc-fixes	8b2abf363c7ba80ab492ba5e22cee23bb63442ef
+regmap-fixes	3123109284176b1532874591f7c81f3837bbdc17
+regulator-fixes	b11b3d21a94d66bc05d1142e0b210bfa316c62be
+spi-fixes	0cf8d32600cf5660ee45d421f1b6e3a129ca58b6
+pci-current	3b0b6e2182ffffa8143349c078d1e2f4c7ee1249
+driver-core.current	575f00edea0a7117e6a4337800ebf62e2a1d09d6
+tty.current	401fb66a355eb0f22096cf26864324f8e63c7d78
+usb.current	1645eee0d7f623660e6ce0f1aef4591788a0c9da
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	870b1eee2d844727b06e238c121d260bc5645580
+phy		2c8045d48dee703ad8eab2be7d6547765a89c069
+staging.current	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+iio-fixes	fe18894930a025617114aa8ca0adbf94d5bffe89
+counter-fixes	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+char-misc.current	fe503887eed6ea528e144ec8dacfa1d47aa701ac
+soundwire-fixes	3123109284176b1532874591f7c81f3837bbdc17
+thunderbolt-fixes	c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a
+input-current	4352e23a7ff2f8a4ff229dd1283ed2f2b708ec51
+crypto-current	aa8e73eed7d3084c18dd16d195748661c7e881b5
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	e8f0c89659323f3ddf60dcedcd56fe3ac36a37bf
+modules-fixes	dc0ce6cc4b133f5f2beb8b47dacae13a7d283c2c
+dmaengine-fixes	9889fc4f19e005b258196d801a097b9ca0252683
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
+Fri, 13 May 2022 08:21:50 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  68% (7407/10767)
+HEAD is now at feb9c5e19e91 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost
+Merging origin/master (f3f19f939c11 Merge tag 'net-5.18-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating feb9c5e19e91..f3f19f939c11
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   1 +
+ MAINTAINERS                                        |   5 +-
+ drivers/net/dsa/bcm_sf2.c                          |   3 +
+ drivers/net/dsa/ocelot/felix.c                     |   7 +-
+ .../net/ethernet/aquantia/atlantic/aq_pci_func.c   |   4 +-
+ drivers/net/ethernet/aquantia/atlantic/aq_ring.c   |  20 +-
+ .../ethernet/aquantia/atlantic/hw_atl/hw_atl_b0.c  |   7 +
+ drivers/net/ethernet/broadcom/genet/bcmgenet.c     |   4 +
+ drivers/net/ethernet/chelsio/cxgb4/t4_hw.c         |  10 +-
+ drivers/net/ethernet/dec/tulip/tulip_core.c        |   5 +-
+ drivers/net/ethernet/intel/i40e/i40e_main.c        |  27 +-
+ drivers/net/ethernet/intel/ice/ice.h               |   1 +
+ drivers/net/ethernet/intel/ice/ice_idc.c           |  25 +-
+ drivers/net/ethernet/intel/ice/ice_main.c          |   2 +
+ drivers/net/ethernet/intel/ice/ice_ptp.c           |  10 +-
+ drivers/net/ethernet/intel/ice/ice_virtchnl.c      |  68 +++--
+ drivers/net/ethernet/mediatek/mtk_ppe.c            |   2 +-
+ .../net/ethernet/mellanox/mlxsw/spectrum_ipip.c    |  11 +-
+ drivers/net/ethernet/mscc/ocelot.c                 |  11 +-
+ drivers/net/ethernet/mscc/ocelot_flower.c          |   9 +-
+ drivers/net/ethernet/mscc/ocelot_vcap.c            |   9 +-
+ .../net/ethernet/pensando/ionic/ionic_bus_pci.c    |   3 +-
+ drivers/net/ethernet/sfc/ef10.c                    |   5 +
+ drivers/net/ethernet/sfc/efx_channels.c            |   7 +-
+ drivers/net/ethernet/sfc/ptp.c                     |  14 +-
+ drivers/net/ethernet/sfc/ptp.h                     |   1 +
+ drivers/net/ethernet/stmicro/stmmac/stmmac_pci.c   |   4 +-
+ drivers/net/phy/micrel.c                           |  10 +-
+ drivers/net/phy/phy.c                              |   7 +-
+ drivers/net/wireless/ath/ath11k/core.c             |   1 +
+ drivers/net/wireless/ath/ath11k/core.h             |  13 +-
+ drivers/net/wireless/ath/ath11k/mac.c              |  71 +++--
+ drivers/net/wireless/ath/ath11k/mac.h              |   2 +-
+ drivers/net/wireless/ath/ath11k/reg.c              |  43 ++--
+ drivers/net/wireless/ath/ath11k/reg.h              |   2 +-
+ drivers/net/wireless/ath/ath11k/wmi.c              |  16 +-
+ drivers/net/wireless/intel/iwlwifi/iwl-dbg-tlv.c   |   2 +-
+ drivers/net/wireless/mac80211_hwsim.c              |  10 +-
+ drivers/ptp/ptp_ocp.c                              |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220513
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0840a7914caa14315a3191178a9f72c742477860

### Commit Message
```
[PATCH 01/26] iio: mma8452: fix probe fail when device tree
 compatible is used.

Correct the logic for the probe. First check of_match_table, if
not meet, then check i2c_driver.id_table. If both not meet, then
return fail.

Fixes: a47ac019e7e8 ("iio: mma8452: Fix probe failing when an i2c_device_id is used")
Signed-off-by: Haibo Chen <haibo.chen@nxp.com>
Link: https://lore.kernel.org/r/1650876060-17577-1-git-send-email-haibo.chen@nxp.com
Signed-off-by: Jonathan Cameron <Jonathan.Cameron@huawei.com>
---
 drivers/iio/accel/mma8452.c | 12 +++++++-----
 1 file changed, 7 insertions(+), 5 deletions(-)
```

### File: `drivers/iio/accel/mma8452.c`

**Changed lines:**
```diff
-	if (!data->chip_info && id) {
-		data->chip_info = &mma_chip_info_table[id->driver_data];
-	} else {
-		dev_err(&client->dev, "unknown device model\n");
-		return -ENODEV;
+	if (!data->chip_info) {
+		if (id) {
+			data->chip_info = &mma_chip_info_table[id->driver_data];
+		} else {
+			dev_err(&client->dev, "unknown device model\n");
+			return -ENODEV;
+		}
```

### File: `drivers/iio/adc/axp288_adc.c`

**Changed lines:**
```diff
+	{
+		/* Nuvision Solo 10 Draw */
+		.matches = {
+		  DMI_MATCH(DMI_SYS_VENDOR, "TMAX"),
+		  DMI_MATCH(DMI_PRODUCT_NAME, "TM101W610L"),
+		},
+		.driver_data = (void *)(uintptr_t)AXP288_ADC_TS_BIAS_80UA,
+	},
```

### File: `drivers/iio/magnetometer/yamaha-yas530.c`

**Changed lines:**
```diff
-	if (memchr_inv(data, 0x00, 13)) {
+	if (memchr_inv(data, 0x00, 13) == NULL) {
```

### File: `drivers/iio/adc/xilinx-ams.c`

**Changed lines:**
```diff
-		return ret;
+		return irq;
```

### File: `drivers/iio/frequency/admv1014.c`

**Changed lines:**
```diff
-		     FIELD_PREP(ADMV1014_IF_AMP_PD_MSK, !(st->input_mode)) |
-		     FIELD_PREP(ADMV1014_BB_AMP_PD_MSK, st->input_mode) |
+		     FIELD_PREP(ADMV1014_IF_AMP_PD_MSK,
+				(st->input_mode == ADMV1014_IF_MODE) ? 0 : 1) |
+		     FIELD_PREP(ADMV1014_BB_AMP_PD_MSK,
+				(st->input_mode == ADMV1014_IF_MODE) ? 1 : 0) |
```

### File: `drivers/iio/gyro/mpu3050-core.c`

**Changed lines:**
```diff
+		regulator_bulk_disable(ARRAY_SIZE(mpu3050->regs), mpu3050->regs);
```

### File: `drivers/iio/trigger/iio-trig-sysfs.c`

**Changed lines:**
```diff
+	irq_work_sync(&t->work);
```

### File: `drivers/iio/adc/rzg2l_adc.c`

**Changed lines:**
```diff
-		if (ret)
+		if (ret) {
+			fwnode_handle_put(fwnode);
+		}
-		if (channel >= RZG2L_ADC_MAX_CHANNELS)
+		if (channel >= RZG2L_ADC_MAX_CHANNELS) {
+			fwnode_handle_put(fwnode);
+		}
```

### File: `drivers/iio/adc/ti-ads131e08.c`

**Changed lines:**
```diff
-			return ret;
+			goto err_child_out;
-				return ret;
+				goto err_child_out;
-				return ret;
+				goto err_child_out;
+
+err_child_out:
+	fwnode_handle_put(node);
+	return ret;
```

### File: `drivers/iio/adc/stm32-adc-core.c`

**Changed lines:**
```diff
+ * @num_adcs:   maximum number of ADC instances in the common registers
+	unsigned int num_adcs;
-	for (i = 0; i < priv->cfg->num_irqs; i++) {
+	for (i = 0; i < priv->cfg->num_adcs; i++) {
+	.num_adcs = 3,
+	.num_adcs = 2,
+	.num_adcs = 2,
```

### File: `drivers/iio/adc/stm32-adc.c`

**Changed lines:**
```diff
-	u32 mask = stm32_adc_readl(adc, regs->ier_eoc.reg);
-	if (!(status & mask))
-		dev_err_ratelimited(&indio_dev->dev,
-				    "Unexpected IRQ: IER=0x%08x, ISR=0x%08x\n",
-				    mask, status);
-
-	u32 mask = stm32_adc_readl(adc, regs->ier_eoc.reg);
-
-	if (!(status & mask))
-		return IRQ_WAKE_THREAD;
```

### File: `drivers/iio/adc/aspeed_adc.c`

**Changed lines:**
```diff
+	of_node_put(syscon);
```

### File: `drivers/iio/afe/iio-rescale.c`

**Changed lines:**
```diff
-	if (iio_channel_has_info(schan, IIO_CHAN_INFO_RAW) ||
+	if (iio_channel_has_info(schan, IIO_CHAN_INFO_RAW) &&
```

### File: `drivers/iio/accel/bma180.c`

**Changed lines:**
```diff
-		indio_dev->trig = iio_trigger_get(data->trig);
+
+		indio_dev->trig = iio_trigger_get(data->trig);
```

### File: `drivers/iio/accel/kxcjk-1013.c`

**Changed lines:**
```diff
-		indio_dev->trig = data->dready_trig;
-		iio_trigger_get(indio_dev->trig);
+		indio_dev->trig = iio_trigger_get(data->dready_trig);
+
```

### File: `drivers/iio/accel/mxc4005.c`

**Changed lines:**
```diff
-		indio_dev->trig = data->dready_trig;
-		iio_trigger_get(indio_dev->trig);
+
+		indio_dev->trig = iio_trigger_get(data->dready_trig);
```

### File: `drivers/iio/chemical/ccs811.c`

**Changed lines:**
```diff
-		indio_dev->trig = data->drdy_trig;
-		iio_trigger_get(indio_dev->trig);
+
+		indio_dev->trig = iio_trigger_get(data->drdy_trig);
```

### File: `drivers/iio/humidity/hts221_buffer.c`

**Changed lines:**
```diff
+
+	err = devm_iio_trigger_register(hw->dev, hw->trig);
+
-	return devm_iio_trigger_register(hw->dev, hw->trig);
+	return err;
```

### File: `drivers/iio/test/Kconfig`

**Changed lines:**
```diff
-	depends on KUNIT=y && !IIO_RESCALE
+	depends on KUNIT=y && IIO_RESCALE=y
```

### File: `drivers/iio/test/Makefile`

**Changed lines:**
```diff
-obj-$(CONFIG_IIO_RESCALE_KUNIT_TEST) += iio-test-rescale.o ../afe/iio-rescale.o
+obj-$(CONFIG_IIO_RESCALE_KUNIT_TEST) += iio-test-rescale.o
```

### File: `drivers/iio/adc/adi-axi-adc.c`

**Changed lines:**
```diff
+			of_node_put(cln);
+		of_node_put(cln);
+	of_node_put(cln);
```

### File: `Documentation/ABI/testing/sysfs-bus-iio-vf610`

**Changed lines:**
```diff
-What:		/sys/bus/iio/devices/iio:deviceX/conversion_mode
+What:		/sys/bus/iio/devices/iio:deviceX/in_conversion_mode
```

### File: `drivers/iio/imu/inv_icm42600/inv_icm42600.h`

**Changed lines:**
```diff
+	INV_CHIP_INVALID,
```

### File: `drivers/iio/imu/inv_icm42600/inv_icm42600_core.c`

**Changed lines:**
```diff
-	if (chip < 0 || chip >= INV_CHIP_NB) {
+	if (chip <= INV_CHIP_INVALID || chip >= INV_CHIP_NB) {
```

### File: `drivers/iio/adc/stm32-adc.c`

**Changed lines:**
```diff
-		if (mask == IIO_CHAN_INFO_PROCESSED && adc->vrefint.vrefint_cal)
+		if (mask == IIO_CHAN_INFO_PROCESSED)
-			adc->int_ch[i] = chan;
-
-			if (stm32_adc_ic[i].idx != STM32_ADC_INT_CH_VREFINT)
-				continue;
+			if (stm32_adc_ic[i].idx != STM32_ADC_INT_CH_VREFINT) {
+				adc->int_ch[i] = chan;
+				break;
+			}
-			if (ret == -ENOENT)
-				dev_dbg(&indio_dev->dev, "vrefint calibration not found\n");
-			else
-				adc->vrefint.vrefint_cal = vrefint;
+			if (ret == -ENOENT) {
+				dev_dbg(&indio_dev->dev, "vrefint calibration not found. Skip vrefint channel\n");
+				return ret;
+			} else if (!vrefint) {
+				dev_dbg(&indio_dev->dev, "Null vrefint calibration value. Skip vrefint channel\n");
+				return -ENOENT;
+			}
+			adc->int_ch[i] = chan;
+			adc->vrefint.vrefint_cal = vrefint;
-			if (ret)
+			if (ret == -ENOENT)
+				continue;
+			else if (ret)
```

### File: `drivers/iio/adc/stm32-adc-core.c`

**Changed lines:**
```diff
-	.max_clk_rate_hz = 40000000,
+	.max_clk_rate_hz = 36000000,
```

### File: `drivers/iio/accel/mma8452.c`

**Changed lines:**
```diff
-	ret = i2c_smbus_write_byte_data(client,	MMA8452_CTRL_REG2,
+	/*
+	 * Find on fxls8471, after config reset bit, it reset immediately,
+	 * and will not give ACK, so here do not check the return value.
+	 * The following code will read the reset register, and check whether
+	 * this reset works.
+	 */
+	i2c_smbus_write_byte_data(client, MMA8452_CTRL_REG2,
-	if (ret < 0)
-		return ret;
```

### File: `drivers/iio/proximity/sx9324.c`

**Changed lines:**
```diff
+		if (ret)
+			break;
+
```

## Section 6
- **Source**: https://github.com/allisonhenderson/rds_work/commit/7fc83268df793fc8050f062e10a030bc308392f1

### Commit Message
```
[PATCH] net:rds: Fix possible deadlock in rds_message_put

Functions rds_still_queued and rds_clear_recv_queue lock a given socket
in order to safely iterate over the incoming rds messages. However
calling rds_inc_put while under this lock creates a potential deadlock.
rds_inc_put may eventually call rds_message_purge, which will lock
m_rs_lock. This is the incorrect locking order since m_rs_lock is
meant to be locked before the socket. To fix this, we move the message
item to a local list or variable that wont need rs_recv_lock protection.
Then we can safely call rds_inc_put on any item stored locally after
rs_recv_lock is released.

Fixes: possible deadlock in rds_message_put
Reported-by: syzbot+f9db6ff27b9bfdcfeca0@syzkaller.appspotmail.com

Signed-off-by: Allison Henderson <allison.henderson@oracle.com>
---
 net/rds/recv.c | 13 +++++++++++--
 1 file changed, 11 insertions(+), 2 deletions(-)
```

### File: `net/rds/recv.c`

**Changed lines:**
```diff
+	struct rds_incoming *to_drop = NULL;
-			rds_inc_put(inc);
+			to_drop = inc;
+	if (to_drop)
+		rds_inc_put(to_drop);
+
+	LIST_HEAD(to_drop);
+		list_move(&inc->i_item, &to_drop);
+	}
+	write_unlock_irqrestore(&rs->rs_recv_lock, flags);
+
+	list_for_each_entry_safe(inc, tmp, &to_drop, i_item) {
-	write_unlock_irqrestore(&rs->rs_recv_lock, flags);
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de927f6c0b07d9e698416c5b287c521b07694cac

### Commit Message
```
[PATCH 01/24] s390/sysinfo: add variable capacity information

If available, add machine variable capacity information to /proc/sysinfo

Acked-by: Heiko Carstens <hca@linux.ibm.com>
Signed-off-by: Vasily Gorbik <gor@linux.ibm.com>
Signed-off-by: Alexander Gordeev <agordeev@linux.ibm.com>
---
 arch/s390/include/asm/sysinfo.h |  4 ++++
 arch/s390/kernel/sysinfo.c      | 10 ++++++++++
 2 files changed, 14 insertions(+)
```

### File: `arch/s390/include/asm/sysinfo.h`

**Changed lines:**
```diff
+	char reserved_3[4];
+	char model_var_cap[16];
+	unsigned int model_var_cap_rating;
+	unsigned int nvr;
```

### File: `arch/s390/kernel/sysinfo.c`

**Changed lines:**
```diff
+	bool has_var_cap;
+	has_var_cap = !!info->model_var_cap[0];
+	if (has_var_cap)
+		EBCASC(info->model_var_cap, sizeof(info->model_var_cap));
+	if (has_var_cap && info->model_var_cap_rating)
+		seq_printf(m, "Model Var. Capacity:  %-16.16s %08u\n",
+			   info->model_var_cap,
+			   info->model_var_cap_rating);
+	if (has_var_cap && info->nvr)
+		seq_printf(m, "Nominal Var. Rating:  %08u\n", info->nvr);
```

### File: `arch/s390/boot/ipl_parm.c`

**Changed lines:**
```diff
-			vmalloc_size = round_up(memparse(val, NULL), PAGE_SIZE);
+			vmalloc_size = round_up(memparse(val, NULL), _SEGMENT_SIZE);
```

### File: `arch/s390/boot/startup.c`

**Changed lines:**
```diff
-	vmalloc_size = min(vmalloc_size, round_down(VMALLOC_END / 2, _REGION3_SIZE));
+	vsize = round_down(VMALLOC_END / 2, _SEGMENT_SIZE);
+	vmalloc_size = min(vmalloc_size, vsize);
```

### File: `drivers/s390/crypto/vfio_ap_ops.c`

**Changed lines:**
```diff
+		vfio_unpin_pages(&q->matrix_mdev->vdev, nib, 1);
```

### File: `drivers/s390/crypto/vfio_ap_ops.c`

**Changed lines:**
```diff
- * Response.status may be set to AP_RESPONSE_INVALID_ADDRESS in case the
- * vfio_pin_pages failed.
+ * status.response_code may be set to AP_RESPONSE_INVALID_ADDRESS in case the
+ * vfio_pin_pages or kvm_s390_gisc_register failed.
-		status.response_code = AP_RESPONSE_INVALID_GISA;
+		status.response_code = AP_RESPONSE_INVALID_ADDRESS;
```

### File: `drivers/s390/crypto/vfio_ap_ops.c`

**Changed lines:**
```diff
+		ret = kvm_s390_gisc_unregister(kvm, isc);
+		if (ret)
+			VFIO_AP_DBF_WARN("%s: kvm_s390_gisc_unregister: rc=%d isc=%d, apqn=%#04x\n",
+					 __func__, ret, isc, q->apqn);
-		kvm_s390_gisc_unregister(kvm, isc);
```

### File: `drivers/s390/crypto/vfio_ap_ops.c`

**Changed lines:**
```diff
+	unsigned long apid, apqi;
+	/* If the queue is assigned to the matrix mediated device, then
+	 * determine whether it is passed through to a guest; otherwise,
+	 * indicate that it is unassigned.
+	 */
-		if (matrix_mdev->kvm)
+		apid = AP_QID_CARD(q->apqn);
+		apqi = AP_QID_QUEUE(q->apqn);
+		/*
+		 * If the queue is passed through to the guest, then indicate
+		 * that it is in use; otherwise, indicate that it is
+		 * merely assigned to a matrix mediated device.
+		 */
+		if (matrix_mdev->kvm &&
+		    test_bit_inv(apid, matrix_mdev->shadow_apcb.apm) &&
+		    test_bit_inv(apqi, matrix_mdev->shadow_apcb.aqm))
```

### File: `arch/s390/include/asm/ap.h`

**Changed lines:**
```diff
-struct ap_tapq_gr2 {
+struct ap_tapq_hwinfo {
-			unsigned int s	   :  1; /* APSC */
-			unsigned int m	   :  1; /* AP4KM */
-			unsigned int c	   :  1; /* AP4KC */
-			unsigned int mode  :  3;
-			unsigned int n	   :  1; /* APXA */
+			unsigned int apsc  :  1; /* APSC */
+			unsigned int mex4k :  1; /* AP4KM */
+			unsigned int crt4k :  1; /* AP4KC */
+			unsigned int cca   :  1; /* D */
+			unsigned int accel :  1; /* A */
+			unsigned int ep11  :  1; /* X */
+			unsigned int apxa  :  1; /* APXA */
- * @info: Pointer to queue descriptor
+ * @info: Pointer to tapq hwinfo struct
-static inline struct ap_queue_status ap_tapq(ap_qid_t qid, struct ap_tapq_gr2 *info)
+static inline struct ap_queue_status ap_tapq(ap_qid_t qid,
+					     struct ap_tapq_hwinfo *info)
-						   struct ap_tapq_gr2 *info)
+						   struct ap_tapq_hwinfo *info)
```

### File: `drivers/s390/crypto/ap_bus.c`

**Changed lines:**
```diff
-static int ap_queue_info(ap_qid_t qid, int *q_type, unsigned int *q_fac,
-			 int *q_depth, int *q_ml, bool *q_decfg, bool *q_cstop)
+static int ap_queue_info(ap_qid_t qid, struct ap_tapq_hwinfo *hwinfo,
+			 bool *decfg, bool *cstop)
-	struct ap_tapq_gr2 tapq_info;
-	tapq_info.value = 0;
+	hwinfo->value = 0;
-	status = ap_test_queue(qid, ap_apft_available(), &tapq_info);
+	status = ap_test_queue(qid, ap_apft_available(), hwinfo);
-	if (WARN_ON_ONCE(!tapq_info.value))
+	if (WARN_ON_ONCE(!hwinfo->value))
-	*q_type = tapq_info.at;
-	*q_fac = tapq_info.fac;
-	*q_depth = tapq_info.qd;
-	*q_ml = tapq_info.ml;
-	*q_decfg = status.response_code == AP_RESPONSE_DECONFIGURED;
-	*q_cstop = status.response_code == AP_RESPONSE_CHECKSTOPPED;
+	*decfg = status.response_code == AP_RESPONSE_DECONFIGURED;
+	*cstop = status.response_code == AP_RESPONSE_CHECKSTOPPED;
-		if (ap_test_bit(&ac->functions, AP_FUNC_ACCEL))
+		if (ac->hwinfo.accel)
-		else if (ap_test_bit(&ac->functions, AP_FUNC_COPRO))
+		else if (ac->hwinfo.cca)
-		else if (ap_test_bit(&ac->functions, AP_FUNC_EP11))
+		else if (ac->hwinfo.ep11)
-		if (ap_test_bit(&aq->card->functions, AP_FUNC_ACCEL))
+		if (aq->card->hwinfo.accel)
-		else if (ap_test_bit(&aq->card->functions, AP_FUNC_COPRO))
+		else if (aq->card->hwinfo.cca)
-		else if (ap_test_bit(&aq->card->functions, AP_FUNC_EP11))
+		else if (aq->card->hwinfo.ep11)
-	int rc, dom, depth, type, ml;
+	struct ap_tapq_hwinfo hwinfo;
-	unsigned int func;
+	int rc, dom;
-		rc = ap_queue_info(qid, &type, &func, &depth,
-				   &ml, &decfg, &chkstop);
+		rc = ap_queue_info(qid, &hwinfo, &decfg, &chkstop);
-	int rc, dom, depth, type, comp_type, ml;
+	struct ap_tapq_hwinfo hwinfo;
+	int rc, dom, comp_type;
-	unsigned int func;
-			if (ap_queue_info(qid, &type, &func, &depth,
-					  &ml, &decfg, &chkstop) > 0)
+			if (ap_queue_info(qid, &hwinfo, &decfg, &chkstop) > 0)
-	if (!type) {
+	if (!hwinfo.at) {
+	hwinfo.value &= TAPQ_CARD_HWINFO_MASK; /* filter card specific hwinfo */
-		if (ac->raw_hwtype != type) {
+		if (ac->hwinfo.at != hwinfo.at) {
... (truncated)
```

### File: `drivers/s390/crypto/ap_bus.h`

**Changed lines:**
```diff
-/*
- * Known function facilities
- */
-#define AP_FUNC_MEX4K 1
-#define AP_FUNC_CRT4K 2
-#define AP_FUNC_COPRO 3
-#define AP_FUNC_ACCEL 4
-#define AP_FUNC_EP11  5
-#define AP_FUNC_APXA  6
-
-	int raw_hwtype;			/* AP raw hardware type. */
-	unsigned int functions;		/* TAPQ GR2 upper 32 facility bits */
-	int queue_depth;		/* AP queue depth.*/
+	struct ap_tapq_hwinfo hwinfo;	/* TAPQ GR2 content */
-#define TAPQ_CARD_FUNC_CMP_MASK 0xFFFF0000
+#define TAPQ_CARD_HWINFO_MASK 0xFEFF0000FFFF0F0FUL
-struct ap_card *ap_card_create(int id, int queue_depth, int raw_type,
-			       int comp_type, unsigned int functions, int ml);
+struct ap_card *ap_card_create(int id, struct ap_tapq_hwinfo info,
+			       int comp_type);
```

### File: `drivers/s390/crypto/ap_card.c`

**Changed lines:**
```diff
-	return sysfs_emit(buf, "%d\n", ac->raw_hwtype);
+	return sysfs_emit(buf, "%d\n", ac->hwinfo.at);
-	return sysfs_emit(buf, "%d\n", ac->queue_depth);
+	return sysfs_emit(buf, "%d\n", ac->hwinfo.qd);
-	return sysfs_emit(buf, "0x%08X\n", ac->functions);
+	return sysfs_emit(buf, "0x%08X\n", ac->hwinfo.fac);
-struct ap_card *ap_card_create(int id, int queue_depth, int raw_type,
-			       int comp_type, unsigned int functions, int ml)
+struct ap_card *ap_card_create(int id, struct ap_tapq_hwinfo hwinfo,
+			       int comp_type)
-	ac->raw_hwtype = raw_type;
-	ac->queue_depth = queue_depth;
-	ac->functions = functions;
+	ac->hwinfo = hwinfo;
-	ac->maxmsgsize = ml > 0 ?
-		ml * AP_TAPQ_ML_FIELD_CHUNK_SIZE : AP_DEFAULT_MAX_MSG_SIZE;
+	ac->maxmsgsize = hwinfo.ml > 0 ?
+		hwinfo.ml * AP_TAPQ_ML_FIELD_CHUNK_SIZE : AP_DEFAULT_MAX_MSG_SIZE;
```

### File: `drivers/s390/crypto/ap_queue.c`

**Changed lines:**
```diff
-	return ap_test_bit(&aq->card->functions, AP_FUNC_EP11) ||
-		ap_test_bit(&aq->card->functions, AP_FUNC_ACCEL);
+	return aq->card->hwinfo.ep11 || aq->card->hwinfo.accel;
-	return ap_test_bit(&aq->card->functions, AP_FUNC_EP11);
+	return aq->card->hwinfo.ep11;
-		if (aq->queue_count < aq->card->queue_depth) {
+		if (aq->queue_count < aq->card->hwinfo.qd) {
-	struct ap_tapq_gr2 info;
+	struct ap_tapq_hwinfo hwinfo;
-	status = ap_test_queue(aq->qid, 1, &info);
+	status = ap_test_queue(aq->qid, 1, &hwinfo);
-	switch (info.bs) {
+	switch (hwinfo.bs) {
-			    __func__, info.bs,
+			    __func__, hwinfo.bs,
-	struct ap_tapq_gr2 info;
+	struct ap_tapq_hwinfo hwinfo;
-	status = ap_test_queue(aq->qid, 1, &info);
+	status = ap_test_queue(aq->qid, 1, &hwinfo);
-	return sysfs_emit(buf, "0x%08X\n", info.fac);
+	return sysfs_emit(buf, "0x%08X\n", hwinfo.fac);
-	struct ap_tapq_gr2 info;
+	struct ap_tapq_hwinfo hwinfo;
-	status = ap_test_queue(aq->qid, 1, &info);
+	status = ap_test_queue(aq->qid, 1, &hwinfo);
-	switch (info.bs) {
+	switch (hwinfo.bs) {
-	struct ap_tapq_gr2 info;
+	struct ap_tapq_hwinfo hwinfo;
-	status = ap_test_queue(aq->qid, 1, &info);
+	status = ap_test_queue(aq->qid, 1, &hwinfo);
-	switch (info.bs) {
+	switch (hwinfo.bs) {
```

### File: `drivers/s390/crypto/vfio_ap_ops.c`

**Changed lines:**
```diff
-	struct ap_tapq_gr2 info;
+	struct ap_tapq_hwinfo info;
```

### File: `drivers/s390/crypto/zcrypt_api.c`

**Changed lines:**
```diff
-		    !(zc->card->functions & 0x18000000))
+		    !(zc->card->hwinfo.accel || zc->card->hwinfo.cca))
-		    !(zc->card->functions & 0x18000000))
+		    !(zc->card->hwinfo.accel || zc->card->hwinfo.cca))
-		    !(zc->card->functions & 0x10000000))
+		    !zc->card->hwinfo.cca)
-		    !(zc->card->functions & 0x04000000))
+		    !zc->card->hwinfo.ep11)
-		    !(zc->card->functions & 0x10000000))
+		    !zc->card->hwinfo.cca)
-			stat->functions = zc->card->functions >> 26;
+			stat->functions = zc->card->hwinfo.fac >> 26;
-			stat->functions = zc->card->functions >> 26;
+			stat->functions = zc->card->hwinfo.fac >> 26;
-				devstat->functions = zc->card->functions >> 26;
+				devstat->functions = zc->card->hwinfo.fac >> 26;
```

### File: `drivers/s390/crypto/zcrypt_cex4.c`

**Changed lines:**
```diff
-	if (ap_test_bit(&ac->functions, AP_FUNC_ACCEL)) {
+	if (ac->hwinfo.accel) {
-		if (ap_test_bit(&ac->functions, AP_FUNC_MEX4K) &&
-		    ap_test_bit(&ac->functions, AP_FUNC_CRT4K)) {
+		if (ac->hwinfo.mex4k && ac->hwinfo.crt4k) {
-	} else if (ap_test_bit(&ac->functions, AP_FUNC_COPRO)) {
+	} else if (ac->hwinfo.cca) {
-	} else if (ap_test_bit(&ac->functions, AP_FUNC_EP11)) {
+	} else if (ac->hwinfo.ep11) {
-	if (ap_test_bit(&ac->functions, AP_FUNC_COPRO)) {
+	if (ac->hwinfo.cca) {
-	} else if (ap_test_bit(&ac->functions, AP_FUNC_EP11)) {
+	} else if (ac->hwinfo.ep11) {
-	if (ap_test_bit(&ac->functions, AP_FUNC_COPRO))
+	if (ac->hwinfo.cca)
-	else if (ap_test_bit(&ac->functions, AP_FUNC_EP11))
+	else if (ac->hwinfo.ep11)
-	if (ap_test_bit(&aq->card->functions, AP_FUNC_ACCEL)) {
+	if (aq->card->hwinfo.accel) {
-	} else if (ap_test_bit(&aq->card->functions, AP_FUNC_COPRO)) {
+	} else if (aq->card->hwinfo.cca) {
-	} else if (ap_test_bit(&aq->card->functions, AP_FUNC_EP11)) {
+	} else if (aq->card->hwinfo.ep11) {
-	if (ap_test_bit(&aq->card->functions, AP_FUNC_COPRO)) {
+	if (aq->card->hwinfo.cca) {
-	} else if (ap_test_bit(&aq->card->functions, AP_FUNC_EP11)) {
+	} else if (aq->card->hwinfo.ep11) {
-	if (ap_test_bit(&aq->card->functions, AP_FUNC_COPRO))
+	if (aq->card->hwinfo.cca)
-	else if (ap_test_bit(&aq->card->functions, AP_FUNC_EP11))
+	else if (aq->card->hwinfo.ep11)
```

### File: `drivers/s390/crypto/ap_bus.c`

**Changed lines:**
```diff
+			aq->se_bstate = hwinfo.bs;
+		/* SE bind state */
+		aq->se_bstate = hwinfo.bs;
```

### File: `drivers/s390/crypto/ap_bus.h`

**Changed lines:**
```diff
-	bool se_bound;			/* SE bound state */
+	unsigned int se_bstate;		/* SE bind state (BS) */
```

### File: `drivers/s390/crypto/ap_queue.c`

**Changed lines:**
```diff
-		aq->se_bound = false;
+	struct ap_tapq_hwinfo hwinfo;
-	if (aq->queue_count > 0 && aq->reply)
-		/* Try to read a completed message and get the status */
-		status = ap_sm_recv(aq);
-	else
-		/* Get the status with TAPQ */
-		status = ap_tapq(aq->qid, NULL);
+	/* Get the status with TAPQ */
+	status = ap_test_queue(aq->qid, 1, &hwinfo);
+		aq->se_bstate = hwinfo.bs;
+	/* update queue's SE bind state */
+	aq->se_bstate = hwinfo.bs;
+
+
+	/* update queue's SE bind state */
+	spin_lock_bh(&aq->lock);
+	aq->se_bstate = hwinfo.bs;
+	spin_unlock_bh(&aq->lock);
+
+	struct ap_tapq_hwinfo hwinfo;
-	if (value) {
-		/* bind, do BAPQ */
-		spin_lock_bh(&aq->lock);
-		if (aq->sm_state < AP_SM_STATE_IDLE) {
-			spin_unlock_bh(&aq->lock);
-			return -EBUSY;
-		}
-		status = ap_bapq(aq->qid);
-		spin_unlock_bh(&aq->lock);
-		if (!status.response_code) {
-			aq->se_bound = true;
-			AP_DBF_INFO("%s bapq(0x%02x.%04x) success\n", __func__,
-				    AP_QID_CARD(aq->qid),
-				    AP_QID_QUEUE(aq->qid));
-		} else {
-			AP_DBF_WARN("%s RC 0x%02x on bapq(0x%02x.%04x)\n",
-				    __func__, status.response_code,
-				    AP_QID_CARD(aq->qid),
-				    AP_QID_QUEUE(aq->qid));
-			return -EIO;
-		}
-	} else {
-		/* unbind, set F bit arg and trigger RAPQ */
+	if (!value) {
+		/* Unbind. Set F bit arg and trigger RAPQ */
-		aq->assoc_idx = ASSOC_IDX_INVALID;
-		aq->sm_state = AP_SM_STATE_RESET_START;
-		ap_wait(ap_sm_event(aq, AP_SM_EVENT_POLL));
-		spin_unlock_bh(&aq->lock);
... (truncated)
```

### File: `arch/s390/include/asm/ctlreg.h`

**Changed lines:**
```diff
-static __always_inline void local_ctl_set_bit(unsigned int cr, unsigned int bit)
+static __always_inline struct ctlreg local_ctl_set_bit(unsigned int cr, unsigned int bit)
-	struct ctlreg reg;
+	struct ctlreg new, old;
-	local_ctl_store(cr, &reg);
-	reg.val |= 1UL << bit;
-	local_ctl_load(cr, &reg);
+	local_ctl_store(cr, &old);
+	new = old;
+	new.val |= 1UL << bit;
+	local_ctl_load(cr, &new);
+	return old;
-static __always_inline void local_ctl_clear_bit(unsigned int cr, unsigned int bit)
+static __always_inline struct ctlreg local_ctl_clear_bit(unsigned int cr, unsigned int bit)
-	struct ctlreg reg;
+	struct ctlreg new, old;
-	local_ctl_store(cr, &reg);
-	reg.val &= ~(1UL << bit);
-	local_ctl_load(cr, &reg);
+	local_ctl_store(cr, &old);
+	new = old;
+	new.val &= ~(1UL << bit);
+	local_ctl_load(cr, &new);
+	return old;
```

### File: `arch/s390/kernel/setup.c`

**Changed lines:**
```diff
-	lc->external_new_psw.mask = PSW_KERNEL_BITS | PSW_MASK_MCHECK;
+	lc->external_new_psw.mask = PSW_KERNEL_BITS;
-	lc->svc_new_psw.mask = PSW_KERNEL_BITS | PSW_MASK_MCHECK;
+	lc->svc_new_psw.mask = PSW_KERNEL_BITS;
-	lc->program_new_psw.mask = PSW_KERNEL_BITS | PSW_MASK_MCHECK;
+	lc->program_new_psw.mask = PSW_KERNEL_BITS;
-	lc->io_new_psw.mask = PSW_KERNEL_BITS | PSW_MASK_MCHECK;
+	lc->io_new_psw.mask = PSW_KERNEL_BITS;
```

### File: `arch/s390/kernel/traps.c`

**Changed lines:**
```diff
+	unsigned long flags;
+	struct ctlreg cr0;
+
+	local_irq_save(flags);
+	cr0 = local_ctl_clear_bit(0, CR0_LOW_ADDRESS_PROTECTION_BIT);
+	psw_bits(S390_lowcore.external_new_psw).mcheck = 1;
+	psw_bits(S390_lowcore.program_new_psw).mcheck = 1;
+	psw_bits(S390_lowcore.svc_new_psw).mcheck = 1;
+	psw_bits(S390_lowcore.io_new_psw).mcheck = 1;
+	local_ctl_load(0, &cr0);
+	local_irq_restore(flags);
```

### File: `arch/s390/include/asm/processor.h`

**Changed lines:**
```diff
-static inline void local_mcck_enable(void)
+static inline unsigned long __local_mcck_save(void)
-	__load_psw_mask(__extract_psw() | PSW_MASK_MCHECK);
+	unsigned long mask = __extract_psw();
+
+	__load_psw_mask(mask & ~PSW_MASK_MCHECK);
+	return mask & PSW_MASK_MCHECK;
+}
+
+#define local_mcck_save(mflags)			\
+do {						\
+	typecheck(unsigned long, mflags);	\
+	mflags = __local_mcck_save();		\
+} while (0)
+
+static inline void local_mcck_restore(unsigned long mflags)
+{
+	unsigned long mask = __extract_psw();
+
+	mask &= ~PSW_MASK_MCHECK;
+	__load_psw_mask(mask | mflags);
-	__load_psw_mask(__extract_psw() & ~PSW_MASK_MCHECK);
+	__local_mcck_save();
+}
+
+static inline void local_mcck_enable(void)
+{
+	__load_psw_mask(__extract_psw() | PSW_MASK_MCHECK);
```

### File: `arch/s390/kernel/nmi.c`

**Changed lines:**
```diff
+	unsigned long mflags;
-	local_mcck_disable();
+	local_mcck_save(mflags);
-	local_mcck_enable();
+	local_mcck_restore(mflags);
```

### File: `arch/s390/lib/test_unwind.c`

**Changed lines:**
```diff
-	unsigned long flags;
+	unsigned long flags, mflags;
-		local_mcck_disable();
+		local_mcck_save(mflags);
-		local_mcck_enable();
+		local_mcck_restore(mflags);
```

### File: `arch/s390/kernel/ptrace.c`

**Changed lines:**
```diff
+		save_fpu_regs();
+		save_fpu_regs();
-	if (target == current)
-		save_fpu_regs();
-
+	save_fpu_regs();
```

### File: `arch/s390/kvm/kvm-s390.c`

**Changed lines:**
```diff
-	if (test_fp_ctl(fpu->fpc)) {
-		ret = -EINVAL;
-		goto out;
-	}
-out:
```

### File: `arch/s390/kvm/kvm-s390.c`

**Changed lines:**
```diff
-	current->thread.fpu.fpc = vcpu->run->s.regs.fpc;
+	current->thread.fpu.fpc = READ_ONCE(vcpu->run->s.regs.fpc);
- sigreturn with an invalid fpc value on the stack will succeed, and
- ptraced processes will also use a zero value instead of letting the
```

### File: `arch/s390/include/asm/fpu/api.h`

**Changed lines:**
```diff
-static inline int test_fp_ctl(u32 fpc)
+/**
+ * sfpc_safe - Set floating point control register safely.
+ * @fpc: new value for floating point control register
+ *
+ * Set floating point control register. This may lead to an exception,
+ * since a saved value may have been modified by user space (ptrace,
+ * signal return, kvm registers) to an invalid value. In such a case
+ * set the floating point control register to zero.
+ */
+static inline void sfpc_safe(u32 fpc)
-	u32 orig_fpc;
-	int rc;
-
-	asm volatile(
-		"	efpc    %1\n"
-		"	sfpc	%2\n"
-		"0:	sfpc	%1\n"
-		"	la	%0,0\n"
-		"1:\n"
-		EX_TABLE(0b,1b)
-		: "=d" (rc), "=&d" (orig_fpc)
-		: "d" (fpc), "0" (-EINVAL));
-	return rc;
+	asm volatile("\n"
+		"0:	sfpc	%[fpc]\n"
+		"1:	nopr	%%r7\n"
+		".pushsection .fixup, \"ax\"\n"
+		"2:	lghi	%[fpc],0\n"
+		"	jg	0b\n"
+		".popsection\n"
+		EX_TABLE(1b, 2b)
+		: [fpc] "+d" (fpc)
+		: : "memory");
```

### File: `arch/s390/kernel/compat_signal.c`

**Changed lines:**
```diff
-	/* Test the floating-point-control word. */
-	if (test_fp_ctl(user_sregs.fpregs.fpc))
-		return -EINVAL;
-
```

### File: `arch/s390/kernel/fpu.c`

**Changed lines:**
```diff
-	struct fpu *state = &current->thread.fpu;
+	struct fpu *state = &current->thread.fpu;
-	asm volatile("lfpc %0" : : "Q" (state->fpc));
+	sfpc_safe(state->fpc);
```

### File: `arch/s390/kernel/ptrace.c`

**Changed lines:**
```diff
-		save_fpu_regs();
-		if ((unsigned int) data != 0 ||
-		    test_fp_ctl(data >> (BITS_PER_LONG - 32)))
+		if ((unsigned int)data != 0)
-		save_fpu_regs();
-		if (test_fp_ctl(tmp))
-			return -EINVAL;
-	save_fpu_regs();
+	if (target == current)
+		save_fpu_regs();
+
-		if (ufpc[1] != 0 || test_fp_ctl(ufpc[0]))
+		if (ufpc[1] != 0)
```

### File: `arch/s390/kernel/signal.c`

**Changed lines:**
```diff
-	/* Test the floating-point-control word. */
-	if (test_fp_ctl(user_sregs.fpregs.fpc))
-		return -EINVAL;
-
```

### File: `arch/s390/kernel/vmlinux.lds.S`

**Changed lines:**
```diff
+		*(.fixup)
```

### File: `arch/s390/kvm/kvm-s390.c`

**Changed lines:**
```diff
-	current->thread.fpu.fpc = READ_ONCE(vcpu->run->s.regs.fpc);
-	if (test_fp_ctl(current->thread.fpu.fpc))
-		/* User space provided an invalid FPC, let's clear it */
-		current->thread.fpu.fpc = 0;
+	current->thread.fpu.fpc = vcpu->run->s.regs.fpc;
```

### File: `arch/s390/kvm/kvm-s390.c`

**Changed lines:**
```diff
-	/* make sure we have the latest values */
-	save_fpu_regs();
```

### File: `arch/s390/Kconfig`

**Changed lines:**
```diff
-	select ARCH_WANTS_DYNAMIC_TASK_STRUCT
```

### File: `arch/s390/include/asm/processor.h`

**Changed lines:**
```diff
-	/*
-	 * Warning: 'fpu' is dynamically-sized. It *MUST* be at
-	 * the end.
-	 */
-	struct fpu fpu;			/* FP and VX register save area */
+	struct fpu fpu;				/* FP and VX register save area */
```

### File: `arch/s390/kernel/process.c`

**Changed lines:**
```diff
-	memcpy(dst, src, arch_task_struct_size);
+	*dst = *src;
```

### File: `arch/s390/kernel/setup.c`

**Changed lines:**
```diff
-/*
- * Find the correct size for the task_struct. This depends on
- * the size of the struct fpu at the end of the thread_struct
- * which is embedded in the task_struct.
- */
-static void __init setup_task_size(void)
-{
-	int task_size = sizeof(struct task_struct);
-
-	if (!MACHINE_HAS_VX) {
-		task_size -= sizeof(__vector128) * __NUM_VXRS;
-		task_size += sizeof(freg_t) * __NUM_FPRS;
-	}
-	arch_task_struct_size = task_size;
-}
-
-	setup_task_size();
```

### File: `arch/s390/kernel/early.c`

**Changed lines:**
```diff
-static int __init disable_vector_extension(char *str)
-{
-	S390_lowcore.machine_flags &= ~MACHINE_FLAG_VX;
-	system_ctl_clear_bit(0, CR0_VECTOR_BIT);
-	return 0;
-}
-early_param("novx", disable_vector_extension);
-
```

### File: `arch/s390/kernel/processor.c`

**Changed lines:**
```diff
-	/*
-	 * Vector extension can be disabled with the "novx" parameter.
-	 * Use MACHINE_HAS_VX instead of facility bit 129.
-	 */
+	/* Use MACHINE_HAS_VX instead of facility bit 129. */
```

### File: `arch/s390/tools/gen_facilities.c`

**Changed lines:**
```diff
+			129, /* vector */
```

### File: `arch/s390/crypto/chacha-glue.c`

**Changed lines:**
```diff
-	if (bytes <= CHACHA_BLOCK_SIZE || nrounds != 20 || !MACHINE_HAS_VX)
+	if (bytes <= CHACHA_BLOCK_SIZE || nrounds != 20 || !cpu_has_vx())
```

### File: `arch/s390/include/asm/fpu/api.h`

**Changed lines:**
```diff
+#include <asm/fpu/internal.h>
```

### File: `arch/s390/include/asm/fpu/internal.h`

**Changed lines:**
```diff
+#include <asm/facility.h>
+static inline bool cpu_has_vx(void)
+{
+	return likely(test_facility(129));
+}
+
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
```

### File: `arch/s390/include/asm/setup.h`

**Changed lines:**
```diff
-#define MACHINE_FLAG_VX		BIT(13)
-#define MACHINE_HAS_VX		(S390_lowcore.machine_flags & MACHINE_FLAG_VX)
```

### File: `arch/s390/kernel/compat_signal.c`

**Changed lines:**
```diff
+#include <asm/fpu/api.h>
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
-	if (!MACHINE_HAS_VX)
+	if (!cpu_has_vx())
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
-	} else
+	} else {
+	}
```

### File: `arch/s390/kernel/crash_dump.c`

**Changed lines:**
```diff
+#include <asm/fpu/api.h>
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
```

### File: `arch/s390/kernel/early.c`

**Changed lines:**
```diff
-	if (test_facility(129)) {
-		S390_lowcore.machine_flags |= MACHINE_FLAG_VX;
+	if (test_facility(129))
-	}
```

### File: `arch/s390/kernel/fpu.c`

**Changed lines:**
```diff
-	if (!MACHINE_HAS_VX) {
+	if (!cpu_has_vx()) {
-	if (!MACHINE_HAS_VX) {
+	if (!cpu_has_vx()) {
-	if (likely(MACHINE_HAS_VX)) {
+	if (likely(cpu_has_vx())) {
-	if (likely(MACHINE_HAS_VX)) {
+	if (likely(cpu_has_vx())) {
```

### File: `arch/s390/kernel/machine_kexec.c`

**Changed lines:**
```diff
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
```

### File: `arch/s390/kernel/nmi.c`

**Changed lines:**
```diff
+#include <asm/fpu/api.h>
-	return MACHINE_HAS_VX || MACHINE_HAS_GS;
+	return cpu_has_vx() || MACHINE_HAS_GS;
-	if (!MACHINE_HAS_VX) {
+	if (!cpu_has_vx()) {
```

### File: `arch/s390/kernel/perf_regs.c`

**Changed lines:**
```diff
-		fp = MACHINE_HAS_VX ? *(freg_t *)(current->thread.fpu.vxrs + idx)
-				    : current->thread.fpu.fprs[idx];
+		if (cpu_has_vx())
+			fp = *(freg_t *)(current->thread.fpu.vxrs + idx);
+		else
+			fp = current->thread.fpu.fprs[idx];
```

### File: `arch/s390/kernel/processor.c`

**Changed lines:**
```diff
-	/* Use MACHINE_HAS_VX instead of facility bit 129. */
-	if (MACHINE_HAS_VX) {
+	/* vector */
+	if (test_facility(129)) {
```

### File: `arch/s390/kernel/ptrace.c`

**Changed lines:**
```diff
+#include <asm/fpu/api.h>
-		if (MACHINE_HAS_VX)
+		if (cpu_has_vx())
-		if (MACHINE_HAS_VX)
+		if (cpu_has_vx())
-		if (MACHINE_HAS_VX)
+		if (cpu_has_vx())
-		if (MACHINE_HAS_VX)
+		if (cpu_has_vx())
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (!MACHINE_HAS_VX)
+	if (!cpu_has_vx())
-	if (!MACHINE_HAS_VX)
+	if (!cpu_has_vx())
-	if (!MACHINE_HAS_VX)
+	if (!cpu_has_vx())
-	if (!MACHINE_HAS_VX)
+	if (!cpu_has_vx())
```

### File: `arch/s390/kernel/signal.c`

**Changed lines:**
```diff
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
```

### File: `arch/s390/kernel/smp.c`

**Changed lines:**
```diff
-	if (!MACHINE_HAS_VX && !MACHINE_HAS_GS)
+	if (!cpu_has_vx() && !MACHINE_HAS_GS)
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-		if (MACHINE_HAS_VX) {
+		if (cpu_has_vx()) {
```

### File: `arch/s390/kernel/traps.c`

**Changed lines:**
```diff
-	if (!MACHINE_HAS_VX) {
+	if (!cpu_has_vx()) {
```

### File: `arch/s390/kvm/interrupt.c`

**Changed lines:**
```diff
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
```

### File: `arch/s390/kvm/kvm-s390.c`

**Changed lines:**
```diff
-		r = MACHINE_HAS_VX;
+		r = test_facility(129);
-		} else if (MACHINE_HAS_VX) {
+		} else if (cpu_has_vx()) {
-	 * MACHINE_HAS_VX, (load|store)_fpu_regs() will work with vrs format.
+	 * cpu_has_vx(), (load|store)_fpu_regs() will work with vrs format.
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX)
+	if (cpu_has_vx())
-	if (MACHINE_HAS_VX) {
+	if (cpu_has_vx()) {
```

### File: `lib/raid6/s390vx.uc`

**Changed lines:**
```diff
-	return MACHINE_HAS_VX;
+	return cpu_has_vx();
```

### File: `arch/s390/mm/pgtable.c`

**Changed lines:**
```diff
-	unsigned long new = 0;
+	unsigned long value = 0;
-	unsigned long old;
-
-	asm(
-		"	lg	%0,%2\n"
-		"0:	lgr	%1,%0\n"
-		"	nihh	%0,0xff7f\n"	/* clear PCL bit in old */
-		"	oihh	%1,0x0080\n"	/* set PCL bit in new */
-		"	csg	%0,%1,%2\n"
-		"	jl	0b\n"
-		: "=&d" (old), "=&d" (new), "=Q" (ptep[PTRS_PER_PTE])
-		: "Q" (ptep[PTRS_PER_PTE]) : "cc", "memory");
+	unsigned long *ptr = (unsigned long *)(ptep + PTRS_PER_PTE);
+
+	do {
+		value = __atomic64_or_barrier(PGSTE_PCL_BIT, ptr);
+	} while (value & PGSTE_PCL_BIT);
+	value |= PGSTE_PCL_BIT;
-	return __pgste(new);
+	return __pgste(value);
-	asm(
-		"	nihh	%1,0xff7f\n"	/* clear PCL bit */
-		"	stg	%1,%0\n"
-		: "=Q" (ptep[PTRS_PER_PTE])
-		: "d" (pgste_val(pgste)), "Q" (ptep[PTRS_PER_PTE])
-		: "cc", "memory");
+	barrier();
+	WRITE_ONCE(*(unsigned long *)(ptep + PTRS_PER_PTE), pgste_val(pgste) & ~PGSTE_PCL_BIT);
```

### File: `arch/s390/configs/debug_defconfig`

**Changed lines:**
```diff
-CONFIG_MARCH_ZEC12=y
-CONFIG_TUNE_ZEC12=y
+CONFIG_MARCH_Z13=y
-CONFIG_MODULE_SIG_SHA256=y
+CONFIG_ZSWAP_ZPOOL_DEFAULT_ZBUD=y
-CONFIG_SMC=m
+CONFIG_IOMMU_DEFAULT_DMA_STRICT=y
+CONFIG_BCACHEFS_FS=y
+CONFIG_BCACHEFS_QUOTA=y
+CONFIG_BCACHEFS_POSIX_ACL=y
-CONFIG_SECURITY_NETWORK=y
```

### File: `arch/s390/configs/defconfig`

**Changed lines:**
```diff
-CONFIG_MARCH_ZEC12=y
-CONFIG_TUNE_ZEC12=y
+CONFIG_MARCH_Z13=y
-CONFIG_MODULE_SIG_SHA256=y
+CONFIG_ZSWAP_ZPOOL_DEFAULT_ZBUD=y
-CONFIG_SMC=m
+CONFIG_IOMMU_DEFAULT_DMA_STRICT=y
+CONFIG_BCACHEFS_FS=m
+CONFIG_BCACHEFS_QUOTA=y
+CONFIG_BCACHEFS_POSIX_ACL=y
-CONFIG_SECURITY_NETWORK=y
```

### File: `arch/s390/configs/zfcpdump_defconfig`

**Changed lines:**
```diff
-CONFIG_MARCH_ZEC12=y
-CONFIG_TUNE_ZEC12=y
+CONFIG_MARCH_Z13=y
```

### File: `drivers/s390/cio/chsc.c`

**Changed lines:**
```diff
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
```

### File: `drivers/s390/cio/chsc_sch.c`

**Changed lines:**
```diff
-		spin_lock(sch->lock);
+		spin_lock(&sch->lock);
-			spin_unlock(sch->lock);
+			spin_unlock(&sch->lock);
-		spin_unlock(sch->lock);
+		spin_unlock(&sch->lock);
```

### File: `drivers/s390/cio/cio.c`

**Changed lines:**
```diff
-	spin_lock(sch->lock);
+	spin_lock(&sch->lock);
-	spin_unlock(sch->lock);
+	spin_unlock(&sch->lock);
-	lockdep_set_class(sch->lock, &console_sch_key);
+	lockdep_set_class(&sch->lock, &console_sch_key);
```

### File: `drivers/s390/cio/cio.h`

**Changed lines:**
```diff
-	spinlock_t *lock;	/* subchannel lock */
+	spinlock_t lock;	/* subchannel lock */
```

### File: `drivers/s390/cio/css.c`

**Changed lines:**
```diff
-static int css_sch_create_locks(struct subchannel *sch)
+static void css_sch_create_locks(struct subchannel *sch)
-	sch->lock = kmalloc(sizeof(*sch->lock), GFP_KERNEL);
-	if (!sch->lock)
-		return -ENOMEM;
-
-	spin_lock_init(sch->lock);
+	spin_lock_init(&sch->lock);
-
-	return 0;
-	kfree(sch->lock);
-	ret = css_sch_create_locks(sch);
-	if (ret)
-		goto err;
+	css_sch_create_locks(sch);
-		goto err_lock;
+		goto err;
-		goto err_lock;
+		goto err;
-err_lock:
-	kfree(sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-			spin_lock_irq(sch->lock);
+			spin_lock_irq(&sch->lock);
-			spin_unlock_irq(sch->lock);
+			spin_unlock_irq(&sch->lock);
-	ret = css_sch_create_locks(css->pseudo_subchannel);
-	if (ret) {
-		kfree(css->pseudo_subchannel);
-		device_unregister(&css->device);
-		goto out_err;
-	}
+	css_sch_create_locks(css->pseudo_subchannel);
```

### File: `drivers/s390/cio/device.c`

**Changed lines:**
```diff
-	cdev->ccwlock = sch->lock;
+	cdev->ccwlock = &sch->lock;
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-		spin_lock_irqsave(sch->lock, flags);
+		spin_lock_irqsave(&sch->lock, flags);
-		spin_unlock_irqrestore(sch->lock, flags);
+		spin_unlock_irqrestore(&sch->lock, flags);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-		spin_lock_irq(old_sch->lock);
+		spin_lock_irq(&old_sch->lock);
-		spin_unlock_irq(old_sch->lock);
+		spin_unlock_irq(&old_sch->lock);
-			spin_lock_irq(old_sch->lock);
+			spin_lock_irq(&old_sch->lock);
-			spin_unlock_irq(old_sch->lock);
+			spin_unlock_irq(&old_sch->lock);
-		spin_lock_irq(old_sch->lock);
+		spin_lock_irq(&old_sch->lock);
-		spin_unlock_irq(old_sch->lock);
+		spin_unlock_irq(&old_sch->lock);
-	spin_lock_irq(sch->lock);
-	cdev->ccwlock = sch->lock;
+	spin_lock_irq(&sch->lock);
+	cdev->ccwlock = &sch->lock;
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-			spin_unlock_irq(sch->lock);
+			spin_unlock_irq(&sch->lock);
-			spin_lock_irq(sch->lock);
+			spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
... (truncated)
```

### File: `drivers/s390/cio/device_pgid.c`

**Changed lines:**
```diff
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-		spin_lock_irq(sch->lock);
+		spin_lock_irq(&sch->lock);
-		spin_unlock_irq(sch->lock);
+		spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
```

### File: `drivers/s390/cio/eadm_sch.c`

**Changed lines:**
```diff
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-		spin_lock(sch->lock);
+		spin_lock(&sch->lock);
-			spin_unlock(sch->lock);
+			spin_unlock(&sch->lock);
-		spin_unlock(sch->lock);
+		spin_unlock(&sch->lock);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-		spin_unlock_irq(sch->lock);
+		spin_unlock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
```

### File: `drivers/s390/cio/vfio_ccw_drv.c`

**Changed lines:**
```diff
-		spin_unlock_irq(sch->lock);
+		spin_unlock_irq(&sch->lock);
-		spin_lock_irq(sch->lock);
+		spin_lock_irq(&sch->lock);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
```

### File: `drivers/s390/cio/vfio_ccw_fsm.c`

**Changed lines:**
```diff
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
-	spin_lock_irqsave(sch->lock, flags);
+	spin_lock_irqsave(&sch->lock, flags);
-	spin_unlock_irqrestore(sch->lock, flags);
+	spin_unlock_irqrestore(&sch->lock, flags);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_lock_irq(sch->lock);
+	spin_lock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
-	spin_unlock_irq(sch->lock);
+	spin_unlock_irq(&sch->lock);
```

### File: `arch/s390/configs/debug_defconfig`

**Changed lines:**
```diff
-CONFIG_MARCH_Z13=y
+CONFIG_MARCH_ZEC12=y
+CONFIG_TUNE_ZEC12=y
+CONFIG_MODULE_SIG_SHA256=y
-CONFIG_ZSWAP_ZPOOL_DEFAULT_ZBUD=y
+CONFIG_SMC=m
-CONFIG_IOMMU_DEFAULT_DMA_STRICT=y
-CONFIG_BCACHEFS_FS=y
-CONFIG_BCACHEFS_QUOTA=y
-CONFIG_BCACHEFS_POSIX_ACL=y
+CONFIG_SECURITY_NETWORK=y
```

### File: `arch/s390/configs/defconfig`

**Changed lines:**
```diff
-CONFIG_MARCH_Z13=y
+CONFIG_MARCH_ZEC12=y
+CONFIG_TUNE_ZEC12=y
+CONFIG_MODULE_SIG_SHA256=y
-CONFIG_ZSWAP_ZPOOL_DEFAULT_ZBUD=y
+CONFIG_SMC=m
-CONFIG_IOMMU_DEFAULT_DMA_STRICT=y
-CONFIG_BCACHEFS_FS=m
-CONFIG_BCACHEFS_QUOTA=y
-CONFIG_BCACHEFS_POSIX_ACL=y
+CONFIG_SECURITY_NETWORK=y
```

### File: `arch/s390/configs/zfcpdump_defconfig`

**Changed lines:**
```diff
-CONFIG_MARCH_Z13=y
+CONFIG_MARCH_ZEC12=y
+CONFIG_TUNE_ZEC12=y
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=ac631873c9e7a50d2a8de457cfc4b9f86666403e

### Commit Message
```
[PATCH] net: ethernet: cortina: Drop TSO support

The recent change to allow large frames without hardware checksumming
slotted in software checksumming in the driver if hardware could not
do it.

This will however upset TSO (TCP Segment Offloading). Typical
error dumps includes this:

skb len=2961 headroom=222 headlen=66 tailroom=0
(...)
WARNING: CPU: 0 PID: 956 at net/core/dev.c:3259 skb_warn_bad_offload+0x7c/0x108
gemini-ethernet-port: caps=(0x0000010000154813, 0x00002007ffdd7889)

And the packets do not go through.

The TSO implementation is bogus: a TSO enabled driver must propagate
the skb_shinfo(skb)->gso_size value to the TSO engine on the NIC.

Drop the size check and TSO offloading features for now: this
needs to be fixed up properly.

After this ethernet works fine on Gemini devices with a direct connected
PHY such as D-Link DNS-313.

Also tested to still be working with a DSA switch using the Gemini
ethernet as conduit interface.

Link: https://lore.kernel.org/netdev/CANn89iJLfxng1sYL5Zk0mknXpyYQPCp83m3KgD2KJ2_hKCpEUg@mail.gmail.com/
Suggested-by: Eric Dumazet <edumazet@google.com>
Fixes: d4d0c5b4d279 ("net: ethernet: cortina: Handle large frames")
Signed-off-by: Linus Walleij <linus.walleij@linaro.org>
Reviewed-by: Eric Dumazet <edumazet@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/ethernet/cortina/gemini.c | 15 ++-------------
 1 file changed, 2 insertions(+), 13 deletions(-)
```

### File: `drivers/net/ethernet/cortina/gemini.c`

**Changed lines:**
```diff
-		NETIF_F_IPV6_CSUM | NETIF_F_RXCSUM | \
-		NETIF_F_TSO | NETIF_F_TSO_ECN | NETIF_F_TSO6)
+			       NETIF_F_IPV6_CSUM | NETIF_F_RXCSUM)
-	unsigned short mtu;
-	mtu  = ETH_HLEN;
-	mtu += netdev->mtu;
-	if (skb->protocol == htons(ETH_P_8021Q))
-		mtu += VLAN_HLEN;
-
+	/* TODO: implement proper TSO using MTU in word3 */
-	if (word1 > mtu) {
-		word1 |= TSS_MTU_ENABLE_BIT;
-		word3 |= mtu;
-	}
-
```

## Section 9
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2cc14f52aeb78ce3f29677c2de1f06c0e91471ab

### Commit Message
```
[PATCH] Linux 6.7-rc3

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc2
+EXTRAVERSION = -rc3
```

## Section 10
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=cceac9267887753f3c9594f1f7b92237cb0f64fb

### Commit Message
```
[PATCH 1/7] netfilter: nf_tables: always release netdev hooks from
 notifier

This reverts "netfilter: nf_tables: skip netdev events generated on netns removal".

The problem is that when a veth device is released, the veth release
callback will also queue the peer netns device for removal.

Its possible that the peer netns is also slated for removal.  In this
case, the device memory is already released before the pre_exit hook of
the peer netns runs:

BUG: KASAN: slab-use-after-free in nf_hook_entry_head+0x1b8/0x1d0
Read of size 8 at addr ffff88812c0124f0 by task kworker/u8:1/45
Workqueue: netns cleanup_net
Call Trace:
 nf_hook_entry_head+0x1b8/0x1d0
 __nf_unregister_net_hook+0x76/0x510
 nft_netdev_unregister_hooks+0xa0/0x220
 __nft_release_hook+0x184/0x490
 nf_tables_pre_exit_net+0x12f/0x1b0
 ..

Order is:
1. First netns is released, veth_dellink() queues peer netns device
   for removal
2. peer netns is queued for removal
3. peer netns device is released, unreg event is triggered
4. unreg event is ignored because netns is going down
5. pre_exit hook calls nft_netdev_unregister_hooks but device memory
   might be free'd already.

Fixes: 68a3765c659f ("netfilter: nf_tables: skip netdev events generated on netns removal")
Signed-off-by: Florian Westphal <fw@strlen.de>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/nft_chain_filter.c | 9 ++++++---
 1 file changed, 6 insertions(+), 3 deletions(-)
```

### File: `net/netfilter/nft_chain_filter.c`

**Changed lines:**
```diff
+	/* UNREGISTER events are also happening on netns exit.
+	 *
+	 * Although nf_tables core releases all tables/chains, only this event
+	 * handler provides guarantee that hook->ops.dev is still accessible,
+	 * so we cannot skip exiting net namespaces.
+	 */
-	if (!check_net(ctx.net))
-		return NOTIFY_DONE;
-
```

### File: `net/netfilter/core.c`

**Changed lines:**
```diff
-	BUG_ON(ct_hook == NULL);
-	ct_hook->destroy(nfct);
+	if (ct_hook)
+		ct_hook->destroy(nfct);
+
+	WARN_ON(!ct_hook);
```

### File: `net/netfilter/nf_conntrack_standalone.c`

**Changed lines:**
```diff
+	nf_conntrack_init_end();
+
-	nf_conntrack_init_end();
```

### File: `tools/testing/selftests/netfilter/nft_flowtable.sh`

**Changed lines:**
```diff
-	if ps -p $lpid > /dev/null;then
+	if test -d /proc/"$lpid"/; then
-	if ps -p $cpid > /dev/null;then
+	if test -d /proc/"$cpid"/; then
```

### File: `tools/testing/selftests/netfilter/nft_flowtable.sh`

**Changed lines:**
```diff
-KEY_SHA="0x"$(ps -xaf | sha1sum | cut -d " " -f 1)
-KEY_AES="0x"$(ps -xaf | md5sum | cut -d " " -f 1)
+KEY_SHA="0x"$(ps -af | sha1sum | cut -d " " -f 1)
+KEY_AES="0x"$(ps -af | md5sum | cut -d " " -f 1)
```

### File: `tools/testing/selftests/netfilter/nft_flowtable.sh`

**Changed lines:**
```diff
-	wait
+	wait $lpid
+	wait $cpid
```

### File: `tools/testing/selftests/netfilter/nft_flowtable.sh`

**Changed lines:**
```diff
-	sleep 3
+	sleep 1
+
+	prev="$(ls -l $ns1out $ns2out)"
+	sleep 1
+
+	while [[ "$prev" != "$(ls -l $ns1out $ns2out)" ]]; do
+		sleep 1;
+		prev="$(ls -l $ns1out $ns2out)"
+	done
```

### File: `tools/testing/selftests/netfilter/nft_flowtable.sh`

**Changed lines:**
```diff
+ip netns exec $ns2 nft -f - <<EOF
+table inet filter {
+   counter ip4dscp0 { }
+   counter ip4dscp3 { }
+
+   chain input {
+      type filter hook input priority 0; policy accept;
+      meta l4proto tcp goto {
+	      ip dscp cs3 counter name ip4dscp3 accept
+	      ip dscp 0 counter name ip4dscp0 accept
+      }
+   }
+}
+EOF
+
+if [ $? -ne 0 ]; then
+	echo "SKIP: Could not load nft ruleset"
+	exit $ksft_skip
+fi
+
+check_dscp()
+{
+	local what=$1
+	local ok=1
+
+	local counter=$(ip netns exec $ns2 nft reset counter inet filter ip4dscp3 | grep packets)
+
+	local pc4=${counter%*bytes*}
+	local pc4=${pc4#*packets}
+
+	local counter=$(ip netns exec $ns2 nft reset counter inet filter ip4dscp0 | grep packets)
+	local pc4z=${counter%*bytes*}
+	local pc4z=${pc4z#*packets}
+
+	case "$what" in
+	"dscp_none")
+		if [ $pc4 -gt 0 ] || [ $pc4z -eq 0 ]; then
+			echo "FAIL: dscp counters do not match, expected dscp3 == 0, dscp0 > 0, but got $pc4,$pc4z" 1>&2
+			ret=1
+			ok=0
+		fi
+		;;
+	"dscp_fwd")
+		if [ $pc4 -eq 0 ] || [ $pc4z -eq 0 ]; then
+			echo "FAIL: dscp counters do not match, expected dscp3 and dscp0 > 0 but got $pc4,$pc4z" 1>&2
+			ret=1
+			ok=0
+		fi
+		;;
+	"dscp_ingress")
... (truncated)
```

## Section 11
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6613476e225e090cc9aad49be7fa504e290dd33d

### Commit Message
```
[PATCH] Linux 6.8-rc1

---
 Makefile | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-PATCHLEVEL = 7
+PATCHLEVEL = 8
-EXTRAVERSION =
+EXTRAVERSION = -rc1
```

## Section 12
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=70028b2e51c61d8dda0a31985978f4745da6a11b

### Commit Message
```
[PATCH 1/2] ipv6: annotate data-races around np->mcast_oif

np->mcast_oif is read locklessly in some contexts.

Make all accesses to this field lockless, adding appropriate
annotations.

This also makes setsockopt( IPV6_MULTICAST_IF ) lockless.

Signed-off-by: Eric Dumazet <edumazet@google.com>
Reviewed-by: David Ahern <dsahern@kernel.org>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/dccp/ipv6.c                 |  2 +-
 net/ipv6/datagram.c             |  4 +-
 net/ipv6/icmp.c                 |  4 +-
 net/ipv6/ipv6_sockglue.c        | 74 +++++++++++++++++----------------
 net/ipv6/ping.c                 |  4 +-
 net/ipv6/raw.c                  |  2 +-
 net/ipv6/tcp_ipv6.c             |  2 +-
 net/ipv6/udp.c                  |  2 +-
 net/l2tp/l2tp_ip6.c             |  2 +-
 net/netfilter/ipvs/ip_vs_sync.c |  2 +-
 net/rds/tcp_listen.c            |  2 +-
 11 files changed, 51 insertions(+), 49 deletions(-)
```

### File: `net/dccp/ipv6.c`

**Changed lines:**
```diff
-			np->mcast_oif = inet6_iif(opt_skb);
+			WRITE_ONCE(np->mcast_oif, inet6_iif(opt_skb));
```

### File: `net/ipv6/datagram.c`

**Changed lines:**
```diff
-			oif = np->mcast_oif;
+			oif = READ_ONCE(np->mcast_oif);
-			WRITE_ONCE(sk->sk_bound_dev_if, np->mcast_oif);
+			WRITE_ONCE(sk->sk_bound_dev_if, READ_ONCE(np->mcast_oif));
```

### File: `net/ipv6/icmp.c`

**Changed lines:**
```diff
-		fl6.flowi6_oif = np->mcast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->mcast_oif);
-		fl6.flowi6_oif = np->mcast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->mcast_oif);
```

### File: `net/ipv6/ipv6_sockglue.c`

**Changed lines:**
```diff
+	case IPV6_MULTICAST_IF:
+		if (sk->sk_type == SOCK_STREAM)
+			return -ENOPROTOOPT;
+		if (optlen < sizeof(int))
+			return -EINVAL;
+		if (val) {
+			struct net_device *dev;
+			int bound_dev_if, midx;
+
+			rcu_read_lock();
+
+			dev = dev_get_by_index_rcu(net, val);
+			if (!dev) {
+				rcu_read_unlock();
+				return -ENODEV;
+			}
+			midx = l3mdev_master_ifindex_rcu(dev);
+
+			rcu_read_unlock();
+
+			bound_dev_if = READ_ONCE(sk->sk_bound_dev_if);
+			if (bound_dev_if &&
+			    bound_dev_if != val &&
+			    (!midx || midx != bound_dev_if))
+				return -EINVAL;
+		}
+		WRITE_ONCE(np->mcast_oif, val);
+		return 0;
-	case IPV6_MULTICAST_IF:
-		if (sk->sk_type == SOCK_STREAM)
-			break;
-		if (optlen < sizeof(int))
-			goto e_inval;
-
-		if (val) {
-			struct net_device *dev;
-			int midx;
-
-			rcu_read_lock();
-
-			dev = dev_get_by_index_rcu(net, val);
-			if (!dev) {
-				rcu_read_unlock();
-				retv = -ENODEV;
-				break;
-			}
-			midx = l3mdev_master_ifindex_rcu(dev);
-
-			rcu_read_unlock();
-
... (truncated)
```

### File: `net/ipv6/ping.c`

**Changed lines:**
```diff
-		oif = np->mcast_oif;
+		oif = READ_ONCE(np->mcast_oif);
-		fl6.flowi6_oif = np->mcast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->mcast_oif);
```

### File: `net/ipv6/raw.c`

**Changed lines:**
```diff
-		fl6.flowi6_oif = np->mcast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->mcast_oif);
```

### File: `net/ipv6/tcp_ipv6.c`

**Changed lines:**
```diff
-			np->mcast_oif = tcp_v6_iif(opt_skb);
+			WRITE_ONCE(np->mcast_oif, tcp_v6_iif(opt_skb));
```

### File: `net/ipv6/udp.c`

**Changed lines:**
```diff
-		fl6->flowi6_oif = np->mcast_oif;
+		fl6->flowi6_oif = READ_ONCE(np->mcast_oif);
```

### File: `net/l2tp/l2tp_ip6.c`

**Changed lines:**
```diff
-		fl6.flowi6_oif = np->mcast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->mcast_oif);
```

### File: `net/netfilter/ipvs/ip_vs_sync.c`

**Changed lines:**
```diff
-		np->mcast_oif = dev->ifindex;
+		WRITE_ONCE(np->mcast_oif, dev->ifindex);
```

### File: `net/rds/tcp_listen.c`

**Changed lines:**
```diff
-		dev_if = inet6->mcast_oif;
+		dev_if = READ_ONCE(inet6->mcast_oif);
```

### File: `net/ipv6/datagram.c`

**Changed lines:**
```diff
-			oif = np->ucast_oif;
+			oif = READ_ONCE(np->ucast_oif);
```

### File: `net/ipv6/icmp.c`

**Changed lines:**
```diff
-		fl6.flowi6_oif = np->ucast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->ucast_oif);
-		fl6.flowi6_oif = np->ucast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->ucast_oif);
```

### File: `net/ipv6/ipv6_sockglue.c`

**Changed lines:**
```diff
+	case IPV6_UNICAST_IF:
+	{
+		struct net_device *dev;
+		int ifindex;
+
+		if (optlen != sizeof(int))
+			return -EINVAL;
+
+		ifindex = (__force int)ntohl((__force __be32)val);
+		if (!ifindex) {
+			WRITE_ONCE(np->ucast_oif, 0);
+			return 0;
+		}
+
+		dev = dev_get_by_index(net, ifindex);
+		if (!dev)
+			return -EADDRNOTAVAIL;
+		dev_put(dev);
+
+		if (READ_ONCE(sk->sk_bound_dev_if))
+			return -EINVAL;
+
+		WRITE_ONCE(np->ucast_oif, ifindex);
+		return 0;
+	}
-
-	case IPV6_UNICAST_IF:
-	{
-		struct net_device *dev = NULL;
-		int ifindex;
-
-		if (optlen != sizeof(int))
-			goto e_inval;
-
-		ifindex = (__force int)ntohl((__force __be32)val);
-		if (ifindex == 0) {
-			np->ucast_oif = 0;
-			retv = 0;
-			break;
-		}
-
-		dev = dev_get_by_index(net, ifindex);
-		retv = -EADDRNOTAVAIL;
-		if (!dev)
-			break;
-		dev_put(dev);
-
-		retv = -EINVAL;
-		if (sk->sk_bound_dev_if)
-			break;
... (truncated)
```

### File: `net/ipv6/ping.c`

**Changed lines:**
```diff
-		oif = np->ucast_oif;
+		oif = READ_ONCE(np->ucast_oif);
-		fl6.flowi6_oif = np->ucast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->ucast_oif);
```

### File: `net/ipv6/raw.c`

**Changed lines:**
```diff
-		fl6.flowi6_oif = np->ucast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->ucast_oif);
```

### File: `net/ipv6/udp.c`

**Changed lines:**
```diff
-		fl6->flowi6_oif = np->ucast_oif;
+		fl6->flowi6_oif = READ_ONCE(np->ucast_oif);
```

### File: `net/l2tp/l2tp_ip6.c`

**Changed lines:**
```diff
-		fl6.flowi6_oif = np->ucast_oif;
+		fl6.flowi6_oif = READ_ONCE(np->ucast_oif);
```

## Section 13
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9bacdd8996c77c42ca004440be610692275ff9d0

### Commit Message
```
[PATCH 01/10] btrfs: use u64 for buffer sizes in the tree search
 ioctls

In the tree search v2 ioctl we use the type size_t, which is an unsigned
long, to track the buffer size in the local variable 'buf_size'. An
unsigned long is 32 bits wide on a 32 bits architecture. The buffer size
defined in struct btrfs_ioctl_search_args_v2 is a u64, so when we later
try to copy the local variable 'buf_size' to the argument struct, when
the search returns -EOVERFLOW, we copy only 32 bits which will be a
problem on big endian systems.

Fix this by using a u64 type for the buffer sizes, not only at
btrfs_ioctl_tree_search_v2(), but also everywhere down the call chain
so that we can use the u64 at btrfs_ioctl_tree_search_v2().

Fixes: cc68a8a5a433 ("btrfs: new ioctl TREE_SEARCH_V2")
Reported-by: Dan Carpenter <dan.carpenter@linaro.org>
Link: https://lore.kernel.org/linux-btrfs/ce6f4bd6-9453-4ffe-ba00-cee35495e10f@moroto.mountain/
Signed-off-by: Filipe Manana <fdmanana@suse.com>
Reviewed-by: David Sterba <dsterba@suse.com>
Signed-off-by: David Sterba <dsterba@suse.com>
---
 fs/btrfs/ioctl.c | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
```

### File: `fs/btrfs/ioctl.c`

**Changed lines:**
```diff
-			       size_t *buf_size,
+			       u64 *buf_size,
-				 size_t *buf_size,
+				 u64 *buf_size,
-	size_t buf_size;
+	u64 buf_size;
-	size_t buf_size;
-	const size_t buf_limit = SZ_16M;
+	u64 buf_size;
+	const u64 buf_limit = SZ_16M;
```

### File: `fs/btrfs/raid-stripe-tree.c`

**Changed lines:**
```diff
-	return ret;
+	return 0;
```

### File: `fs/btrfs/zoned.c`

**Changed lines:**
```diff
-	if (cache->alloc_offset > fs_info->zone_size) {
-		btrfs_err(fs_info,
-			"zoned: invalid write pointer %llu in block group %llu",
-			cache->alloc_offset, cache->start);
-		ret = -EIO;
-	}
-
```

### File: `fs/btrfs/inode.c`

**Changed lines:**
```diff
+again:
+	if (ret == -EAGAIN) {
+		ASSERT(btrfs_is_zoned(fs_info));
+		wait_on_bit_io(&inode->root->fs_info->flags, BTRFS_FS_NEED_ZONE_FINISH,
+			       TASK_UNINTERRUPTIBLE);
+		goto again;
+	}
```

### File: `fs/btrfs/ctree.c`

**Changed lines:**
```diff
-					       &refs, &flags);
+					       &refs, &flags, NULL);
```

### File: `fs/btrfs/extent-tree.c`

**Changed lines:**
```diff
-			     u64 offset, int metadata, u64 *refs, u64 *flags)
+			     u64 offset, int metadata, u64 *refs, u64 *flags,
+			     u64 *owning_root)
+	u64 owner = 0;
+			owner = btrfs_get_extent_owner_root(fs_info, leaf,
+							    path->slots[0]);
+	if (owning_root)
+		*owning_root = owner;
-					       &flags);
+					       &flags, NULL);
-					       &wc->flags[level]);
+					       &wc->flags[level],
+					       NULL);
+	u64 owner_root = 0;
-				       &wc->flags[level - 1]);
+				       &wc->flags[level - 1],
+				       &owner_root);
-				       fs_info->nodesize, parent,
-				       btrfs_header_owner(next));
+				       fs_info->nodesize, parent, owner_root);
-						       &wc->flags[level]);
+						       &wc->flags[level],
+						       NULL);
-						&wc->flags[level]);
+						&wc->flags[level], NULL);
```

### File: `fs/btrfs/extent-tree.h`

**Changed lines:**
```diff
-			     u64 offset, int metadata, u64 *refs, u64 *flags);
+			     u64 offset, int metadata, u64 *refs, u64 *flags,
+			     u64 *owner_root);
- Replace the check for @found_logical_ret with ASSERT()
- Initialize @found_logical to U64_MAX
- Add one extra ASSERT() to make sure @found_logical got updated
```

### File: `fs/btrfs/scrub.c`

**Changed lines:**
```diff
+	/* @found_logical_ret must be specified. */
+	ASSERT(found_logical_ret);
+
-	if (found_logical_ret)
-		*found_logical_ret = stripe->logical;
+	*found_logical_ret = stripe->logical;
-		u64 found_logical;
+		u64 found_logical = U64_MAX;
+		/* queue_scrub_stripe() returned 0, @found_logical must be updated. */
+		ASSERT(found_logical != U64_MAX);
```

### File: `fs/btrfs/volumes.c`

**Changed lines:**
```diff
+		if (IS_ERR(fs_devices))
+			return ERR_CAST(fs_devices);
+
-		if (IS_ERR(fs_devices))
-			return ERR_CAST(fs_devices);
-
```

### File: `fs/btrfs/qgroup.c`

**Changed lines:**
```diff
+	/*
+	 * We're done using the iterator, release all its qgroups while holding
+	 * fs_info->qgroup_lock so that we don't race with btrfs_remove_qgroup()
+	 * and trigger use-after-free accesses to qgroups.
+	 */
+	qgroup_iterator_nested_clean(&qgroups);
+
-	qgroup_iterator_nested_clean(&qgroups);
```

### File: `fs/btrfs/delayed-ref.c`

**Changed lines:**
```diff
-	if (btrfs_qgroup_enabled(fs_info) && !generic_ref->skip_qgroup) {
+	if (btrfs_qgroup_full_accounting(fs_info) && !generic_ref->skip_qgroup) {
-	if (btrfs_qgroup_enabled(fs_info) && !generic_ref->skip_qgroup) {
+	if (btrfs_qgroup_full_accounting(fs_info) && !generic_ref->skip_qgroup) {
```

### File: `fs/btrfs/qgroup.c`

**Changed lines:**
```diff
-		return 0;
+		return 1;
```

### File: `include/uapi/linux/btrfs_tree.h`

**Changed lines:**
```diff
+/*
+ * Special inline ref key which stores the id of the subvolume which originally
+ * created the extent. This subvolume owns the extent permanently from the
+ * perspective of simple quotas. Needed to know which subvolume to free quota
+ * usage from when the extent is deleted.
+ *
+ * Stored as an inline ref rather to avoid wasting space on a separate item on
+ * top of the existing extent item. However, unlike the other inline refs,
+ * there is one one owner ref per extent rather than one per extent.
+ *
+ * Because of this, it goes at the front of the list of inline refs, and thus
+ * must have a lower type value than any other inline ref type (to satisfy the
+ * disk format rule that inline refs have non-decreasing type).
+ */
+#define BTRFS_EXTENT_OWNER_REF_KEY	172
+
-/*
- * Special inline ref key which stores the id of the subvolume which originally
- * created the extent. This subvolume owns the extent permanently from the
- * perspective of simple quotas. Needed to know which subvolume to free quota
- * usage from when the extent is deleted.
- */
-#define BTRFS_EXTENT_OWNER_REF_KEY	188
-
```
