# Patch Context: SYZBOT-694120e1002c1177

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=57ae8a492116910bad2b3497ffe555b3a4b4180f

### Commit Message
```
[PATCH 1/5] topology/sysfs: Hide PPIN on systems that do not support
 it.

Systems that do not support a Protected Processor Identification Number
currently report:

	# cat /sys/devices/system/cpu/cpu0/topology/ppin
	0x0

which is confusing/wrong.

Add a ".is_visible" function to suppress inclusion of the ppin file.

Fixes: ab28e944197f ("topology/sysfs: Add PPIN in sysfs under cpu topology")
Signed-off-by: Tony Luck <tony.luck@intel.com>
Link: https://lore.kernel.org/r/20220406220150.63855-1-tony.luck@intel.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/base/topology.c | 12 ++++++++++++
 1 file changed, 12 insertions(+)
```

### File: `drivers/base/topology.c`

**Changed lines:**
```diff
+static umode_t topology_is_visible(struct kobject *kobj,
+				   struct attribute *attr, int unused)
+{
+	struct device *dev = kobj_to_dev(kobj);
+
+	if (attr == &dev_attr_ppin.attr && !topology_ppin(dev->id))
+		return 0;
+
+	return attr->mode;
+}
+
+	.is_visible = topology_is_visible,
```

### File: `drivers/base/arch_topology.c`

**Changed lines:**
```diff
+	/*
+	 * For systems with no shared cpu-side LLC but with clusters defined,
+	 * extend core_mask to cluster_siblings. The sched domain builder will
+	 * then remove MC as redundant with CLS if SCHED_CLUSTER is enabled.
+	 */
+	if (IS_ENABLED(CONFIG_SCHED_CLUSTER) &&
+	    cpumask_subset(core_mask, &cpu_topology[cpu].cluster_sibling))
+		core_mask = &cpu_topology[cpu].cluster_sibling;
+
```

### File: `drivers/base/arch_topology.c`

**Changed lines:**
```diff
-		if (cpuid_topo->llc_id == cpu_topo->llc_id) {
+		if (cpu_topo->llc_id != -1 && cpuid_topo->llc_id == cpu_topo->llc_id) {
```

### File: `drivers/base/topology.c`

**Changed lines:**
```diff
-	struct device *dev = kobj_to_dev(kobj);
-
-	if (attr == &dev_attr_ppin.attr && !topology_ppin(dev->id))
+	if (attr == &dev_attr_ppin.attr && !topology_ppin(kobj_to_dev(kobj)->id))
```

### File: `fs/kernfs/dir.c`

**Changed lines:**
```diff
-	struct kernfs_root *root = kernfs_root(kn);
+	struct kernfs_root *root;
+
+	if (!kn)
+		return;
+
+	root = kernfs_root(kn);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3a58f13a881ed351198ffab4cf9953cf19d2ab3a

### Commit Message
```
[PATCH] net: rds: acquire refcount on TCP sockets

syzbot is reporting use-after-free read in tcp_retransmit_timer() [1],
for TCP socket used by RDS is accessing sock_net() without acquiring a
refcount on net namespace. Since TCP's retransmission can happen after
a process which created net namespace terminated, we need to explicitly
acquire a refcount.

Link: https://syzkaller.appspot.com/bug?extid=694120e1002c117747ed [1]
Reported-by: syzbot <syzbot+694120e1002c117747ed@syzkaller.appspotmail.com>
Fixes: 26abe14379f8e2fa ("net: Modify sk_alloc to not reference count the netns of kernel sockets.")
Fixes: 8a68173691f03661 ("net: sk_clone_lock() should only do get_net() if the parent is not a kernel socket")
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Tested-by: syzbot <syzbot+694120e1002c117747ed@syzkaller.appspotmail.com>
Link: https://lore.kernel.org/r/a5fb1fc4-2284-3359-f6a0-e4e390239d7b@I-love.SAKURA.ne.jp
Signed-off-by: Paolo Abeni <pabeni@redhat.com>
---
 net/rds/tcp.c | 8 ++++++++
 1 file changed, 8 insertions(+)
```

### File: `net/rds/tcp.c`

**Changed lines:**
```diff
+	/* TCP timer functions might access net namespace even after
+	 * a process which created this net namespace terminated.
+	 */
+	if (!sk->sk_net_refcnt) {
+		sk->sk_net_refcnt = 1;
+		get_net_track(net, &sk->ns_tracker, GFP_KERNEL);
+		sock_inuse_add(net, 1);
+	}
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ea586a076e8aa606c59b66d86660590f18354b11

### Commit Message
```
[PATCH] Add linux-next specific files for 20211224

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   349 ++
 Next/Trees        |   351 ++
 Next/merge.log    | 13370 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14071 insertions(+)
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
+origin		76657eaef4a759e695eb1883d4f1d9af1e4ff9a8
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	e851dfae4371d3c751f1e18e8eb5eba993de1467
+arc-current	b9cac915c541749864acf02fa7f1b675d6048374
+arm-current	8536a5ef886005bc443c2da9b842d69fd3d7647f
+arm64-fixes	9c5d89bc10551f1aecd768b00fca3339a7b8c8ee
+arm-soc-fixes	7ad8b2fcb8509792a1714d937263aeb5bff4f654
+drivers-memory-fixes	8c5ba21c16bd7f8e23b8740dead6eaf164b8caa0
+tee-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+m68k-current	8a3c0a74ae87473589cb881a3854948d40000b7a
+powerpc-fixes	8734b41b3efe0fc6082c1937b0e88556c396dc96
+s390-fixes	85bf17b28f97ca2749968d8786dc423db320d9c2
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		391e5975c0208ce3739587b33eba08be3e473d79
+bpf		819d11507f6637731947836e6308f5966d64cf9d
+ipsec		68ac0f3810e76a853b5f7b90601a05c3048b8b54
+netfilter	8ca4090fec0217bcb89531c8be80fcfa66a397a1
+ipvs		a50e659b2a1be14784e80f8492aab177e67c53a2
+wireless-drivers	f7d55d2e439fa4430755d69a5d7ad16d43a5ebe6
+mac80211	60ec7fcfe76892a1479afab51ff17a4281923156
+rdma-fixes	12d3bbdd6bd2780b71cc466f3fbc6eb7d43bbc2a
+sound-current	edca7cc4b0accfa69dc032442fe0684e59c691b8
+sound-asoc-fixes	114157960f7223ad8ce9ad93020d69f67c9b3579
+regmap-fixes	459e1cd0d5ec360fb7e601701fbc1179e33de517
+regulator-fixes	85223d609c99eaa07cc598632b426cb33753526f
+spi-fixes	0497943728c7695c474d643ffdf82de0d4183630
+pci-current	87620512681a20ef24ece85ac21ff90c9efed37d
+driver-core.current	136057256686de39cc3a07c2e39ef6bc43003ff6
+tty.current	a7904a538933c525096ca2ccde1e60d0ee62c08e
+usb.current	3f345e907a8e7c56fdebf7231cd67afc85d02aaa
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	a7904a538933c525096ca2ccde1e60d0ee62c08e
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		f0ae8685b2858fc1dabf5ea743642abb5f242375
+staging.current	d58071a8a76d779eedab38033ae4c821c30295a5
+iio-fixes	8f80931a3a4d6a9efd759a7edba9528489453a2d
+char-misc.current	3a0152b219523227c2a62a0a122cf99608287176
+soundwire-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+thunderbolt-fixes	a7904a538933c525096ca2ccde1e60d0ee62c08e
+input-current	4ebfee2bbc1a9c343dd50565ba5ae249fac32267
+crypto-current	27750a315aba7e6675bb1c3dfd4481c4f6888af1
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+modules-fixes	2a987e65025e2b79c6d453b78cb5985ac6e5eb26
+dmaengine-fixes	822c9f2b833c53fc67e8adf6f63ecc3ea24d502c
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	27a030e8729255b2068f35c1cd609b532b263311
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
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 24 Dec 2021 08:08:36 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  65% (5808/8866)
+HEAD is now at 3f066e882bf1 Merge tag 'for-5.16/parisc-7' of git://git.kernel.org/pub/scm/linux/kernel/git/deller/parisc-linux
+Merging origin/master (76657eaef4a7 Merge tag 'net-5.16-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 3f066e882bf1..76657eaef4a7
+Fast-forward (no commit created; -m option ignored)
+ Documentation/networking/bonding.rst               |  11 +-
+ .../ethernet/freescale/dpaa2/overview.rst          |   1 +
+ Documentation/networking/timestamping.rst          |   4 +-
+ Documentation/sound/hd-audio/models.rst            |   2 +
+ arch/arm/boot/dts/imx6qdl-wandboard.dtsi           |   1 +
+ .../dts/allwinner/sun50i-h5-orangepi-zero-plus.dts |   2 +-
+ arch/arm64/boot/dts/freescale/fsl-lx2160a.dtsi     |   4 +-
+ drivers/bus/sunxi-rsb.c                            |   8 +-
+ drivers/gpio/gpio-dln2.c                           |  19 ++-
+ drivers/gpio/gpio-virtio.c                         |   6 +-
+ drivers/mmc/core/core.c                            |   7 +-
+ drivers/mmc/core/core.h                            |   1 +
+ drivers/mmc/core/host.c                            |   9 ++
+ drivers/mmc/host/meson-mx-sdhc-mmc.c               |  16 ++
+ drivers/mmc/host/mmci_stm32_sdmmc.c                |   2 +
+ drivers/mmc/host/sdhci-tegra.c                     |  43 +++--
+ drivers/net/bonding/bond_options.c                 |   2 +-
+ drivers/net/ethernet/google/gve/gve_adminq.c       |   8 +-
+ drivers/net/ethernet/intel/ice/ice_base.c          |  17 ++
+ drivers/net/ethernet/intel/ice/ice_txrx.c          |  19 ++-
+ drivers/net/ethernet/intel/ice/ice_txrx.h          |   1 -
+ drivers/net/ethernet/intel/ice/ice_xsk.c           |  66 ++++----
+ drivers/net/ethernet/intel/igb/igb_main.c          |  19 ++-
+ drivers/net/ethernet/lantiq_xrx200.c               |  34 ++--
+ .../net/ethernet/marvell/prestera/prestera_main.c  |  35 +++--
+ drivers/net/ethernet/micrel/ks8851_par.c           |   2 +
+ drivers/net/ethernet/qlogic/qlcnic/qlcnic_sriov.h  |   2 +-
+ .../ethernet/qlogic/qlcnic/qlcnic_sriov_common.c   |  12 +-
+ .../net/ethernet/qlogic/qlcnic/qlcnic_sriov_pf.c   |   4 +-
+ drivers/net/ethernet/sfc/falcon/rx.c               |   5 +-
+ drivers/net/ethernet/sfc/rx_common.c               |   5 +-
+ drivers/net/ethernet/smsc/smc911x.c                |   5 +
+ .../net/ethernet/stmicro/stmmac/dwmac-visconti.c   |   2 +-
+ drivers/net/ethernet/stmicro/stmmac/stmmac_ptp.c   |   2 +-
+ drivers/net/fjes/fjes_main.c                       |   5 +
+ drivers/net/hamradio/mkiss.c                       |   4 +-
+ drivers/net/tun.c                                  | 115 +++++++-------
+ drivers/net/usb/asix_common.c                      |   8 +-
+ drivers/net/usb/r8152.c                            |  43 ++++-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20211224
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=7a47c52142c18a9239c5afea2c9656c68d3f22e7

### Commit Message
```
[PATCH] s390/ccwgroup: Drop if with an always false condition
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

The driver core only calls a bus remove callback when there is a driver.
So dev->driver is never NULL and the check can safely be removed.

Reviewed-by: Cornelia Huck <cohuck@redhat.com>
Acked-by: Vineeth Vijayan <vneethv@linux.ibm.com>
Signed-off-by: Uwe Kleine-König <u.kleine-koenig@pengutronix.de>
Link: https://lore.kernel.org/r/20210713193522.1770306-4-u.kleine-koenig@pengutronix.de
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/s390/cio/ccwgroup.c | 2 --
 1 file changed, 2 deletions(-)
```

### File: `drivers/s390/cio/ccwgroup.c`

**Changed lines:**
```diff
-	if (!dev->driver)
-		return 0;
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=20b87e7c29dffcfa3f96f2e99daec84fd46cabdb

### Commit Message
```
[PATCH] selftests/bpf: Fix two memory leaks in prog_tests

Fix log_fp memory leak in dispatch_thread_read_log.
Remove obsolete log_fp clean-up code in dispatch_thread.

Also, release memory of subtest_selector. This can be
reproduced with -n 2/1 parameters.

Signed-off-by: Mykola Lysenko <mykolal@fb.com>
Signed-off-by: Andrii Nakryiko <andrii@kernel.org>
Link: https://lore.kernel.org/bpf/20220428225744.1961643-1-mykolal@fb.com
---
 tools/testing/selftests/bpf/test_progs.c | 17 +++++++++++------
 1 file changed, 11 insertions(+), 6 deletions(-)
```

### File: `tools/testing/selftests/bpf/test_progs.c`

**Changed lines:**
```diff
+		env.subtest_state->stdout = NULL;
+		env.test_state->stdout = NULL;
+	int result = 0;
-		if (read_prog_test_msg(sock_fd, &msg, MSG_TEST_LOG))
-			return 1;
+		if (read_prog_test_msg(sock_fd, &msg, MSG_TEST_LOG)) {
+			result = 1;
+			goto out;
+		}
+
+out:
-	return 0;
+	return result;
-	FILE *log_fp = NULL;
-	if (log_fp)
-		fclose(log_fp);
+	free_test_selector(&env.subtest_selector);
```
