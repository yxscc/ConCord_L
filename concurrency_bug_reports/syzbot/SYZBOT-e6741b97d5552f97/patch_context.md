# Patch Context: SYZBOT-e6741b97d5552f97

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cc19862ffe454a5b632ca202e5a51bfec9f89fd2

### Commit Message
```
[PATCH] tipc: fix an use-after-free issue in tipc_recvmsg

syzbot reported an use-after-free crash:

  BUG: KASAN: use-after-free in tipc_recvmsg+0xf77/0xf90 net/tipc/socket.c:1979
  Call Trace:
   tipc_recvmsg+0xf77/0xf90 net/tipc/socket.c:1979
   sock_recvmsg_nosec net/socket.c:943 [inline]
   sock_recvmsg net/socket.c:961 [inline]
   sock_recvmsg+0xca/0x110 net/socket.c:957
   tipc_conn_rcv_from_sock+0x162/0x2f0 net/tipc/topsrv.c:398
   tipc_conn_recv_work+0xeb/0x190 net/tipc/topsrv.c:421
   process_one_work+0x98d/0x1630 kernel/workqueue.c:2276
   worker_thread+0x658/0x11f0 kernel/workqueue.c:2422

As Hoang pointed out, it was caused by skb_cb->bytes_read still accessed
after calling tsk_advance_rx_queue() to free the skb in tipc_recvmsg().

This patch is to fix it by accessing skb_cb->bytes_read earlier than
calling tsk_advance_rx_queue().

Fixes: f4919ff59c28 ("tipc: keep the skb in rcv queue until the whole data is read")
Reported-by: syzbot+e6741b97d5552f97c24d@syzkaller.appspotmail.com
Signed-off-by: Xin Long <lucien.xin@gmail.com>
Acked-by: Jon Maloy <jmaloy@redhat.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/tipc/socket.c | 8 +++++---
 1 file changed, 5 insertions(+), 3 deletions(-)
```

### File: `net/tipc/socket.c`

**Changed lines:**
```diff
-	if (!skb_cb->bytes_read)
-		tsk_advance_rx_queue(sk);
+	if (skb_cb->bytes_read)
+		goto exit;
+
+	tsk_advance_rx_queue(sk);
-	if (likely(!connected) || skb_cb->bytes_read)
+	if (likely(!connected))
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=67a3156453859ceb40dc4448b7a6a99ea0ad27c7

### Commit Message
```
[PATCH] of: Merge of_address_to_resource() and
 of_pci_address_to_resource() implementations

of_address_to_resource() and of_pci_address_to_resource() are almost the
same except the former takes an index and the latter takes a BAR number.
Now that __of_get_address() can take either one, refactor the functions
to use a common implementation.

Cc: Frank Rowand <frowand.list@gmail.com>
Signed-off-by: Rob Herring <robh@kernel.org>
Link: https://lore.kernel.org/r/20210527194547.1287934-5-robh@kernel.org
---
 drivers/of/address.c | 44 ++++++++++++++++++--------------------------
 1 file changed, 18 insertions(+), 26 deletions(-)
```

### File: `drivers/of/address.c`

**Changed lines:**
```diff
-static int __of_address_to_resource(struct device_node *dev,
-		const __be32 *addrp, u64 size, unsigned int flags,
-		const char *name, struct resource *r);
+static int __of_address_to_resource(struct device_node *dev, int index,
+		int bar_no, struct resource *r);
-	const __be32	*addrp;
-	u64		size;
-	unsigned int	flags;
-	addrp = of_get_pci_address(dev, bar, &size, &flags);
-	if (addrp == NULL)
-		return -EINVAL;
-	return __of_address_to_resource(dev, addrp, size, flags, NULL, r);
+	return __of_address_to_resource(dev, -1, bar, r);
-static int __of_address_to_resource(struct device_node *dev,
-		const __be32 *addrp, u64 size, unsigned int flags,
-		const char *name, struct resource *r)
+static int __of_address_to_resource(struct device_node *dev, int index, int bar_no,
+		struct resource *r)
+	const __be32	*addrp;
+	u64		size;
+	unsigned int	flags;
+	const char	*name = NULL;
+
+	addrp = __of_get_address(dev, index, bar_no, &size, &flags);
+	if (addrp == NULL)
+		return -EINVAL;
+
+	/* Get optional "reg-names" property to add a name to a resource */
+	if (index >= 0)
+		of_property_read_string_index(dev, "reg-names",	index, &name);
-	const __be32	*addrp;
-	u64		size;
-	unsigned int	flags;
-	const char	*name = NULL;
-
-	addrp = of_get_address(dev, index, &size, &flags);
-	if (addrp == NULL)
-		return -EINVAL;
-
-	/* Get optional "reg-names" property to add a name to a resource */
-	of_property_read_string_index(dev, "reg-names",	index, &name);
-
-	return __of_address_to_resource(dev, addrp, size, flags, name, r);
+	return __of_address_to_resource(dev, index, -1, r);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=704f4cba43d4ed31ef4beb422313f1263d87bc55

### Commit Message
```
[PATCH 1/4] rbd: always kick acquire on "acquired" and "released"
 notifications

Skipping the "lock has been released" notification if the lock owner
is not what we expect based on owner_cid can lead to I/O hangs.
One example is our own notifications: because owner_cid is cleared
in rbd_unlock(), when we get our own notification it is processed as
unexpected/duplicate and maybe_kick_acquire() isn't called.  If a peer
that requested the lock then doesn't go through with acquiring it,
I/O requests that came in while the lock was being quiesced would
be stalled until another I/O request is submitted and kicks acquire
from rbd_img_exclusive_lock().

This makes the comment in rbd_release_lock() actually true: prior to
this change the canceled work was being requeued in response to the
"lock has been acquired" notification from rbd_handle_acquired_lock().

Cc: stable@vger.kernel.org # 5.3+
Signed-off-by: Ilya Dryomov <idryomov@gmail.com>
Tested-by: Robin Geuze <robin.geuze@nl.team.blue>
---
 drivers/block/rbd.c | 20 +++++++-------------
 1 file changed, 7 insertions(+), 13 deletions(-)
```

### File: `drivers/block/rbd.c`

**Changed lines:**
```diff
-			/*
-			 * we already know that the remote client is
-			 * the owner
-			 */
-			up_write(&rbd_dev->lock_rwsem);
-			return;
+			dout("%s rbd_dev %p cid %llu-%llu == owner_cid\n",
+			     __func__, rbd_dev, cid.gid, cid.handle);
+		} else {
+			rbd_set_owner_cid(rbd_dev, &cid);
-
-		rbd_set_owner_cid(rbd_dev, &cid);
-			dout("%s rbd_dev %p unexpected owner, cid %llu-%llu != owner_cid %llu-%llu\n",
+			dout("%s rbd_dev %p cid %llu-%llu != owner_cid %llu-%llu\n",
-			up_write(&rbd_dev->lock_rwsem);
-			return;
+		} else {
+			rbd_set_owner_cid(rbd_dev, &rbd_empty_cid);
-
-		rbd_set_owner_cid(rbd_dev, &rbd_empty_cid);
```

### File: `drivers/block/rbd.c`

**Changed lines:**
```diff
-	bool need_wait;
-
-	need_wait = !list_empty(&rbd_dev->running_list);
-	downgrade_write(&rbd_dev->lock_rwsem);
-	if (need_wait)
-		wait_for_completion(&rbd_dev->releasing_wait);
-	up_read(&rbd_dev->lock_rwsem);
+	if (list_empty(&rbd_dev->running_list))
+		return true;
+
+	up_write(&rbd_dev->lock_rwsem);
+	wait_for_completion(&rbd_dev->releasing_wait);
```

### File: `fs/ceph/mds_client.c`

**Changed lines:**
```diff
-		WARN_ON_ONCE(true);
+		WARN_ON_ONCE(s->s_ttl);
```

### File: `drivers/block/rbd.c`

**Changed lines:**
```diff
+	disk->private_data = rbd_dev;
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=90d856e71443a2fcacca8e7539bac44d9cb3f7ab

### Commit Message
```
[PATCH] Add linux-next specific files for 20210723

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  334 +++
 Next/Trees        |  336 +++
 Next/merge.log    | 4991 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5662 insertions(+)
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
+origin		9bead1b58c4c4a85319d0fc8a5c83e7374977d28
+fixes		614124bea77e452aa6df7a8714e8bc820b489922
+kbuild-current	5e60f363b38fd40e4d8838b5d6f4d4ecee92c777
+arc-current	3eada7b4bd85d0f73b34108db74d212fc8ad1e8c
+arm-current	dad7b9896a5dbac5da8275d5a6147c65c81fb5f2
+arm64-fixes	d8a719059b9dc963aa190598778ac804ff3e6a87
+arm-soc-fixes	82a1c67554dff610d6be4e1982c425717b3c6a23
+drivers-memory-fixes	e73f0f0ee7541171d89f2e2491130c7771ba58d3
+m68k-current	21ed49265986931b8921a2404394426870245bd2
+powerpc-fixes	bc4188a2f56e821ea057aca6bf444e138d06c252
+s390-fixes	0cde560a8bfc3cb790715f39d4535129cca9e6ae
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		9f42f674a89200d4f465a7db6070e079f3c6145f
+bpf		d6371c76e20d7d3f61b05fd67b596af4d14a8886
+ipsec		7cb745800df9d352db83f163778fdfc301457625
+netfilter	cfbe3650dd3ef2ea9a4420ca89d9a4df98af3fb6
+ipvs		cfbe3650dd3ef2ea9a4420ca89d9a4df98af3fb6
+wireless-drivers	09cfae9f13d51700b0fecf591dcd658fc5375428
+mac80211		f4b29d2ee903f15b5e3f9bbb485079b2a7fe6616
+rdma-fixes	dc6afef7e14252c5ca5b8a8444946cb4b75b0aa0
+sound-current	b0084afde27fe8a504377dee65f55bc6aa776937
+sound-asoc-fixes	a7b7e43d4747177a8c7508391b64b8a9f1829362
+regmap-fixes	e73f0f0ee7541171d89f2e2491130c7771ba58d3
+regulator-fixes	0ffa19b4209906366d693c52c48fdd271d6c504e
+spi-fixes	c6edba9759132f99b6b306daed2e4012f561ebcf
+pci-current	e73f0f0ee7541171d89f2e2491130c7771ba58d3
+driver-core.current	e64daad660a0c9ace3acdc57099fffe5ed83f977
+tty.current	7f0909db761535aefafa77031062603a71557267
+usb.current	1d1b97d5e7636d72890a5bdd0b40e980e54b2d34
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	d6a206e60124a9759dd7f6dfb86b0e1d3b1df82e
+usb-chipidea-fixes	42c4417937beaf68a9ab07e95cf8634c7080174c
+phy		e73f0f0ee7541171d89f2e2491130c7771ba58d3
+staging.current	cb7abd1db6e5f99a05f1a00b65be29029a6a152a
+iio-fixes	7e77ef8b8d600cf8448a2bbd32f682c28884551f
+char-misc.current	c453db6cd96418c79702eaf38259002755ab23ff
+soundwire-fixes	e73f0f0ee7541171d89f2e2491130c7771ba58d3
+thunderbolt-fixes	13311e74253fe64329390df80bed3f07314ddd61
+input-current	818b26588994d9d95743fca0a427f08ec6c1c41d
+crypto-current	66192b2e3fd8ab97ed518d6c0240e26655a20b4b
+vfio-fixes	dc51ff91cf2d1e9a2d941da483602f71d4a51472
+kselftest-fixes	2734d6c1b1a089fb593ef6a23d4b70903526fe0c
+modules-fixes	055f23b74b20f2824ce33047b4cf2e2aa856bf3b
+dmaengine-fixes	6b4b87f2c31ac1af4f244990a7cbfb50d3f3e33f
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	ba356289261975ff061580ff30d1026448b9ffd2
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
+Fri, 23 Jul 2021 09:07:36 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 3d5895cd3517 Merge tag 's390-5.14-3' of git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux
+Merging origin/master (9bead1b58c4c Merge tag 'array-bounds-fixes-5.14-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/gustavoars/linux)
+$ git merge origin/master
+Updating 3d5895cd3517..9bead1b58c4c
+Fast-forward
+ .../devicetree/bindings/net/imx-dwmac.txt          |  56 -----
+ .../devicetree/bindings/net/nxp,dwmac-imx.yaml     |  93 ++++++++
+ .../devicetree/bindings/net/snps,dwmac.yaml        |   3 +
+ Documentation/networking/af_xdp.rst                |   6 +-
+ Documentation/networking/ip-sysctl.rst             |   2 +-
+ MAINTAINERS                                        |   1 +
+ arch/arm64/boot/dts/freescale/imx8mp.dtsi          |   6 +-
+ arch/arm64/kernel/smccc-call.S                     |   9 +-
+ arch/arm64/mm/mmu.c                                |  20 +-
+ arch/powerpc/mm/nohash/8xx.c                       |  10 +
+ arch/s390/net/bpf_jit_comp.c                       |   2 +-
+ arch/x86/kernel/cpu/mshyperv.c                     |   2 +-
+ arch/x86/mm/pgtable.c                              |  34 ++-
+ drivers/hv/channel_mgmt.c                          |  96 +++++---
+ drivers/media/pci/ngene/ngene-core.c               |   2 +-
+ drivers/media/pci/ngene/ngene.h                    |  14 +-
+ drivers/mmc/core/block.c                           |  35 +--
+ drivers/mmc/core/host.c                            |  20 +-
+ drivers/net/bonding/bond_main.c                    |   2 +
+ drivers/net/dsa/mt7530.c                           |   2 +
+ drivers/net/dsa/mt7530.h                           |   1 +
+ drivers/net/dsa/mv88e6xxx/Kconfig                  |   2 +-
+ drivers/net/dsa/sja1105/sja1105_main.c             |   6 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |  85 +++++--
+ drivers/net/ethernet/broadcom/bnxt/bnxt_dcb.c      |  10 +-
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ptp.c      |  24 +-
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ptp.h      |   1 -
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ulp.c      |   9 +-
+ .../ethernet/cavium/liquidio/cn23xx_pf_device.c    |   2 +-
+ .../net/ethernet/freescale/dpaa2/dpaa2-switch.c    |  16 +-
+ drivers/net/ethernet/freescale/fman/mac.c          |   1 +
+ drivers/net/ethernet/hisilicon/hip04_eth.c         |   6 +-
+ drivers/net/ethernet/hisilicon/hns3/hclge_mbx.h    |   7 +-
+ .../ethernet/hisilicon/hns3/hns3pf/hclge_main.c    |   8 +-
+ .../net/ethernet/hisilicon/hns3/hns3pf/hclge_mbx.c |   1 +
+ .../ethernet/hisilicon/hns3/hns3vf/hclgevf_main.c  |  10 +
+ .../ethernet/hisilicon/hns3/hns3vf/hclgevf_mbx.c   |  19 ++
+ drivers/net/ethernet/ibm/ibmvnic.c                 |   2 +-
+ drivers/net/ethernet/intel/ixgbe/ixgbe_main.c      |   3 +-
+ drivers/net/ethernet/marvell/octeontx2/af/Makefile |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210723
```
