# Patch Context: SYZBOT-de271708674e2093

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1c8ce959b41a18b9657eaafd7a1215a8da67d3ab

### Commit Message
```
[PATCH] Add linux-next specific files for 20210414

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   339 +
 Next/Trees        |   341 +
 Next/merge.log    | 14682 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 15363 insertions(+)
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
+origin		eebe426d32e1a10ac7c35f8ffab5f818c32a2454
+fixes		e71ba9452f0b5b2e8dc8aa5445198cd9214a6a62
+kbuild-current	bcbcf50f521843445c9ea320a0569874f88c4b7a
+arc-current	163630b2d95bd5469098d7846abb5fad5bd4a469
+arm-current	30e3b4f256b4e366a61658c294f6a21b8626dda7
+arm64-fixes	738fa58ee1328481d1d7889e7c430b3401c571b9
+arm-soc-fixes	b9a9786a13ea158ee3b23614217f2e3158178421
+drivers-memory-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+m68k-current	a65a802aadba072ca7514fc0c301fd7fdc6fc6cb
+powerpc-fixes	791f9e36599d94af5a76d3f74d04e16326761aae
+s390-fixes	a994eddb947ea9ebb7b14d9a1267001699f0a136
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		2afeec08ab5c86ae21952151f726bfe184f6b23d
+bpf		afd0be7299533bb2e2b09104399d8a467ecbd2c5
+ipsec		6628ddfec7580882f11fdc5c194a8ea781fdadfa
+netfilter	ccb39c6285581992f0225c45e4de704028a8ec17
+ipvs		fbea31808ca124dd73ff6bb1e67c9af4607c3e32
+wireless-drivers	65db391dd874db42279713405f29f4ac93682d13
+mac80211		864db232dc7036aa2de19749c3d5be0143b24f8f
+rdma-fixes	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+sound-current	c8426b2700b57d2760ff335840a02f66a64b6044
+sound-asoc-fixes	357505e41fb097551df013c040b41d828571152d
+regmap-fixes	78d889705732ba856feee4d7bfa74a12fe48c480
+regulator-fixes	6068cc31dedd8326bf4546b194dd316f70f96ff5
+spi-fixes	c730b40940f990dcbe164b69f92ba7e186eaf886
+pci-current	cf673bd0cc973b25961d41355990beaed710068f
+driver-core.current	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+tty.current	e49d033bddf5b565044e2abe4241353959bc9120
+usb.current	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	0d02ec6b3136c73c09e7859f0d0e4e2c4c07b49b
+usb-chipidea-fixes	cf97d7af246831ea23c216f17205f91319afc85f
+phy		da848f9a0e139bd0ad21afbdd425214d9f3d3b91
+staging.current	e49d033bddf5b565044e2abe4241353959bc9120
+iio-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+char-misc.current	e49d033bddf5b565044e2abe4241353959bc9120
+soundwire-fixes	fde5d7f27108a444aa288ab9dfaa0a0c25e80b6d
+thunderbolt-fixes	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+input-current	56cfe6f820a6315291eb5a1b82bb49633b993d3b
+crypto-current	0de9dc80625b0ca1cb9730c5ed1c5a8cab538369
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	909290786ea335366e21d7f1ed5812b90f2f0a92
+kselftest-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	ea9aadc06a9f10ad20a90edc0a484f1147d88a7a
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	2fb164f0ce95e504e2688b4f984893c29ebd19ab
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
+Wed, 14 Apr 2021 08:40:39 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  65% (6688/10279)
+HEAD is now at 89698becf06d Merge tag 'm68knommu-for-v5.12-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/gerg/m68knommu
+Merging origin/master (eebe426d32e1 Merge tag 'fixes-for-5.12-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/mtd/linux)
+$ git merge origin/master
+Updating 89698becf06d..eebe426d32e1
+Fast-forward
+ drivers/mtd/nand/raw/mtk_nand.c | 4 ++--
+ 1 file changed, 2 insertions(+), 2 deletions(-)
+Merging fixes/fixes (e71ba9452f0b Linux 5.11-rc2)
+$ git merge fixes/fixes
+Already up to date.
+Merging kbuild-current/fixes (bcbcf50f5218 kbuild: fix ld-version.sh to not be affected by locale)
+$ git merge kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (163630b2d95b arc: Fix typos/spellos)
+$ git merge arc-current/for-curr
+Merge made by the 'recursive' strategy.
+ arch/arc/Makefile              | 2 +-
+ arch/arc/include/asm/cmpxchg.h | 4 ++--
+ arch/arc/kernel/process.c      | 8 ++++----
+ arch/arc/kernel/signal.c       | 4 ++--
+ 4 files changed, 9 insertions(+), 9 deletions(-)
+Merging arm-current/fixes (30e3b4f256b4 ARM: footbridge: fix PCI interrupt mapping)
+$ git merge arm-current/fixes
+Auto-merging arch/arm/Kconfig
+Merge made by the 'recursive' strategy.
+ arch/arm/Kconfig                         | 8 +++++++-
+ arch/arm/mach-footbridge/cats-pci.c      | 4 ++--
+ arch/arm/mach-footbridge/ebsa285-pci.c   | 4 ++--
+ arch/arm/mach-footbridge/netwinder-pci.c | 2 +-
+ arch/arm/mach-footbridge/personal-pci.c  | 5 ++---
+ arch/arm/mm/mmu.c                        | 3 +--
+ arch/arm/mm/pmsa-v7.c                    | 4 +++-
+ arch/arm/mm/pmsa-v8.c                    | 4 +++-
+ 8 files changed, 21 insertions(+), 13 deletions(-)
+Merging arm64-fixes/for-next/fixes (738fa58ee132 arm64: kprobes: Restore local irqflag if kprobes is cancelled)
+$ git merge arm64-fixes/for-next/fixes
+Merge made by the 'recursive' strategy.
+ arch/arm64/Kconfig                      |  6 +++++-
+ arch/arm64/include/asm/word-at-a-time.h | 10 +++++-----
+ arch/arm64/kernel/entry.S               | 10 ++++++----
+ arch/arm64/kernel/probes/kprobes.c      |  6 ++++--
+ 4 files changed, 20 insertions(+), 12 deletions(-)
+Merging arm-soc-fixes/arm/fixes (b9a9786a13ea Merge tag 'omap-for-v5.12/fixes-rc6-signed' of git://git.kernel.org/pub/scm/linux/kernel/git/tmlind/linux-omap into arm/fixes)
+$ git merge arm-soc-fixes/arm/fixes
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210414
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7d549995d4e0d99b68e8a7793a0d23da6fc40fe8

### Commit Message
```
[PATCH 1/9] RDMA/bnxt_re: Fix stats counters

Statistical counters are not incrementing in some adapter versions with
newer FW. This is due to the stats context length mismatch between FW and
driver. Since the L2 driver updates the length correctly, use the stats
length from L2 driver while allocating the DMA'able memory and creating
the stats context.

Fixes: 9d6b648c3112 ("bnxt_en: Update firmware interface spec to 1.10.1.65.")
Link: https://lore.kernel.org/r/1626010296-6076-1-git-send-email-selvin.xavier@broadcom.com
Signed-off-by: Naresh Kumar PBS <nareshkumar.pbs@broadcom.com>
Signed-off-by: Selvin Xavier <selvin.xavier@broadcom.com>
Signed-off-by: Jason Gunthorpe <jgg@nvidia.com>
---
 drivers/infiniband/hw/bnxt_re/main.c      |  4 +++-
 drivers/infiniband/hw/bnxt_re/qplib_res.c | 10 ++++------
 drivers/infiniband/hw/bnxt_re/qplib_res.h |  1 +
 3 files changed, 8 insertions(+), 7 deletions(-)
```

### File: `drivers/infiniband/hw/bnxt_re/main.c`

**Changed lines:**
```diff
+	chip_ctx->hw_stats_size = bp->hw_ring_stats_size;
+	struct bnxt_qplib_chip_ctx *chip_ctx = rdev->chip_ctx;
-	req.stats_dma_length = cpu_to_le16(sizeof(struct ctx_hw_stats_ext));
+	req.stats_dma_length = cpu_to_le16(chip_ctx->hw_stats_size);
```

### File: `drivers/infiniband/hw/bnxt_re/qplib_res.c`

**Changed lines:**
```diff
+				      struct bnxt_qplib_chip_ctx *cctx,
-	rc = bnxt_qplib_alloc_stats_ctx(res->pdev, &ctx->stats);
+	rc = bnxt_qplib_alloc_stats_ctx(res->pdev, res->cctx, &ctx->stats);
+				      struct bnxt_qplib_chip_ctx *cctx,
-	/* 128 byte aligned context memory is required only for 57500.
-	 * However making this unconditional, it does not harm previous
-	 * generation.
-	 */
-	stats->size = ALIGN(sizeof(struct ctx_hw_stats), 128);
+	stats->size = cctx->hw_stats_size;
```

### File: `drivers/infiniband/hw/bnxt_re/qplib_res.h`

**Changed lines:**
```diff
+	u16	hw_stats_size;
```

### File: `drivers/infiniband/hw/irdma/uk.c`

**Changed lines:**
```diff
-	u32 total_size = 0, wqe_idx, i, byte_off;
+	u32 wqe_idx, i, byte_off;
-	for (i = 0; i < info->num_sges; i++)
-		total_size += info->sg_list[i].len;
-
```

### File: `include/uapi/rdma/irdma-abi.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: (GPL-2.0 WITH Linux-syscall-note) OR Linux-OpenIB) */
+/* SPDX-License-Identifier: (GPL-2.0 WITH Linux-syscall-note) OR Linux-OpenIB */
```

### File: `drivers/infiniband/hw/irdma/ctrl.c`

**Changed lines:**
```diff
-static enum irdma_status_code
+static void
-	return 0;
-		ret_code = irdma_sc_parse_fpm_commit_buf(dev, dev->fpm_commit_buf,
-							 hmc_info->hmc_obj,
-							 &hmc_info->sd_table.sd_cnt);
+		irdma_sc_parse_fpm_commit_buf(dev, dev->fpm_commit_buf,
+					      hmc_info->hmc_obj,
+					      &hmc_info->sd_table.sd_cnt);
```

### File: `drivers/infiniband/sw/rxe/rxe_mr.c`

**Changed lines:**
```diff
+	int i;
-		pr_warn("err %d from rxe_umem_get\n",
-			(int)PTR_ERR(umem));
+		pr_warn("%s: Unable to pin memory region err = %d\n",
+			__func__, (int)PTR_ERR(umem));
-		goto err1;
+		goto err_out;
-		pr_warn("err %d from rxe_mr_alloc\n", err);
-		ib_umem_release(umem);
-		goto err1;
+		pr_warn("%s: Unable to allocate memory for map\n",
+				__func__);
+		goto err_release_umem;
-				pr_warn("null vaddr\n");
-				ib_umem_release(umem);
+				pr_warn("%s: Unable to get virtual address\n",
+						__func__);
-				goto err1;
+				goto err_cleanup_map;
-err1:
+err_cleanup_map:
+	for (i = 0; i < mr->num_map; i++)
+		kfree(mr->map[i]);
+	kfree(mr->map);
+err_release_umem:
+	ib_umem_release(umem);
+err_out:
```

### File: `drivers/infiniband/hw/irdma/main.c`

**Changed lines:**
```diff
-static void irdma_fill_device_info(struct irdma_device *iwdev, struct ice_pf *pf)
+static void irdma_fill_device_info(struct irdma_device *iwdev, struct ice_pf *pf,
+				   struct ice_vsi *vsi)
-	struct ice_vsi *vsi = ice_get_main_vsi(pf);
+	struct ice_vsi *vsi = ice_get_main_vsi(pf);
+	if (!vsi)
+		return -EIO;
-	irdma_fill_device_info(iwdev, pf);
+	irdma_fill_device_info(iwdev, pf, vsi);
```

### File: `drivers/infiniband/hw/irdma/ctrl.c`

**Changed lines:**
```diff
-enum irdma_status_code irdma_sc_repost_aeq_entries(struct irdma_sc_dev *dev, u32 count)
+void irdma_sc_repost_aeq_entries(struct irdma_sc_dev *dev, u32 count)
-
-	return 0;
```

### File: `drivers/infiniband/hw/irdma/type.h`

**Changed lines:**
```diff
-enum irdma_status_code irdma_sc_repost_aeq_entries(struct irdma_sc_dev *dev,
-						   u32 count);
+void irdma_sc_repost_aeq_entries(struct irdma_sc_dev *dev, u32 count);
```

### File: `drivers/infiniband/hw/irdma/hw.c`

**Changed lines:**
```diff
-static u32 irdma_set_hw_rsrc(struct irdma_pci_f *rf)
+static void irdma_set_hw_rsrc(struct irdma_pci_f *rf)
-
-	return 0;
-	ret = irdma_set_hw_rsrc(rf);
-	if (ret)
-		goto set_hw_rsrc_fail;
+	irdma_set_hw_rsrc(rf);
-set_hw_rsrc_fail:
-	kfree(rf->mem_rsrc);
-	rf->mem_rsrc = NULL;
```

### File: `drivers/infiniband/hw/irdma/verbs.c`

**Changed lines:**
```diff
-static int irdma_setup_virt_qp(struct irdma_device *iwdev,
+static void irdma_setup_virt_qp(struct irdma_device *iwdev,
-
-	return 0;
-		err_code = irdma_setup_virt_qp(iwdev, iwqp, &init_info);
+		irdma_setup_virt_qp(iwdev, iwqp, &init_info);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=75d95e2e39b27f733f21e6668af1c9893a97de5e

### Commit Message
```
[PATCH] firmware_loader: fix use-after-free in
 firmware_fallback_sysfs

This use-after-free happens when a fw_priv object has been freed but
hasn't been removed from the pending list (pending_fw_head). The next
time fw_load_sysfs_fallback tries to insert into the list, it ends up
accessing the pending_list member of the previously freed fw_priv.

The root cause here is that all code paths that abort the fw load
don't delete it from the pending list. For example:

        _request_firmware()
          -> fw_abort_batch_reqs()
              -> fw_state_aborted()

To fix this, delete the fw_priv from the list in __fw_set_state() if
the new state is DONE or ABORTED. This way, all aborts will remove
the fw_priv from the list. Accordingly, remove calls to list_del_init
that were being made before calling fw_state_(aborted|done).

Also, in fw_load_sysfs_fallback, don't add the fw_priv to the pending
list if it is already aborted. Instead, just jump out and return early.

Fixes: bcfbd3523f3c ("firmware: fix a double abort case with fw_load_sysfs_fallback")
Cc: stable <stable@vger.kernel.org>
Reported-by: syzbot+de271708674e2093097b@syzkaller.appspotmail.com
Tested-by: syzbot+de271708674e2093097b@syzkaller.appspotmail.com
Reviewed-by: Shuah Khan <skhan@linuxfoundation.org>
Acked-by: Luis Chamberlain <mcgrof@kernel.org>
Signed-off-by: Anirudh Rayabharam <mail@anirudhrb.com>
Link: https://lore.kernel.org/r/20210728085107.4141-3-mail@anirudhrb.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/base/firmware_loader/fallback.c | 12 ++++++++----
 drivers/base/firmware_loader/firmware.h | 10 +++++++++-
 drivers/base/firmware_loader/main.c     |  2 ++
 3 files changed, 19 insertions(+), 5 deletions(-)
```

### File: `drivers/base/firmware_loader/fallback.c`

**Changed lines:**
```diff
-	 * between loading done and disappearance of 'loading'
+	 * between loading done/aborted and disappearance of 'loading'
-	if (fw_sysfs_done(fw_priv))
+	if (fw_state_is_aborted(fw_priv) || fw_sysfs_done(fw_priv))
-	list_del_init(&fw_priv->pending_list);
-			list_del_init(&fw_priv->pending_list);
+	if (fw_state_is_aborted(fw_priv)) {
+		mutex_unlock(&fw_lock);
+		retval = -EINTR;
+		goto out;
+	}
+out:
```

### File: `drivers/base/firmware_loader/firmware.h`

**Changed lines:**
```diff
-	if (status == FW_STATUS_DONE || status == FW_STATUS_ABORTED)
+	if (status == FW_STATUS_DONE || status == FW_STATUS_ABORTED) {
+#ifdef CONFIG_FW_LOADER_USER_HELPER
+		/*
+		 * Doing this here ensures that the fw_priv is deleted from
+		 * the pending list in all abort/done paths.
+		 */
+		list_del_init(&fw_priv->pending_list);
+#endif
+	}
```

### File: `drivers/base/firmware_loader/main.c`

**Changed lines:**
```diff
+	mutex_lock(&fw_lock);
+	mutex_unlock(&fw_lock);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=dcf1b51d6b2ac5da234ae6883ed0e9422c339588

### Commit Message
```
[PATCH] Add linux-next specific files for 20210413

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   339 +
 Next/Trees        |   341 +
 Next/merge.log    | 14672 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 15353 insertions(+)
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
+origin		89698becf06d341a700913c3d89ce2a914af69a2
+fixes		e71ba9452f0b5b2e8dc8aa5445198cd9214a6a62
+kbuild-current	bcbcf50f521843445c9ea320a0569874f88c4b7a
+arc-current	163630b2d95bd5469098d7846abb5fad5bd4a469
+arm-current	30e3b4f256b4e366a61658c294f6a21b8626dda7
+arm64-fixes	2decad92f4731fac9755a083fcfefa66edb7d67d
+arm-soc-fixes	b9a9786a13ea158ee3b23614217f2e3158178421
+drivers-memory-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+m68k-current	a65a802aadba072ca7514fc0c301fd7fdc6fc6cb
+powerpc-fixes	791f9e36599d94af5a76d3f74d04e16326761aae
+s390-fixes	a994eddb947ea9ebb7b14d9a1267001699f0a136
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		f33b0e196ed7aa3dc285b26db7768c1db1eb3a41
+bpf		afd0be7299533bb2e2b09104399d8a467ecbd2c5
+ipsec		6628ddfec7580882f11fdc5c194a8ea781fdadfa
+netfilter	d163a925ebbc6eb5b562b0f1d72c7e817aa75c40
+ipvs		fbea31808ca124dd73ff6bb1e67c9af4607c3e32
+wireless-drivers	65db391dd874db42279713405f29f4ac93682d13
+mac80211		864db232dc7036aa2de19749c3d5be0143b24f8f
+rdma-fixes	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+sound-current	c8426b2700b57d2760ff335840a02f66a64b6044
+sound-asoc-fixes	49065ed5ad5bbc1c02f48cb73af3fb46effd7d02
+regmap-fixes	78d889705732ba856feee4d7bfa74a12fe48c480
+regulator-fixes	6068cc31dedd8326bf4546b194dd316f70f96ff5
+spi-fixes	c730b40940f990dcbe164b69f92ba7e186eaf886
+pci-current	cf673bd0cc973b25961d41355990beaed710068f
+driver-core.current	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+tty.current	e49d033bddf5b565044e2abe4241353959bc9120
+usb.current	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	0d02ec6b3136c73c09e7859f0d0e4e2c4c07b49b
+usb-chipidea-fixes	cf97d7af246831ea23c216f17205f91319afc85f
+phy		da848f9a0e139bd0ad21afbdd425214d9f3d3b91
+staging.current	e49d033bddf5b565044e2abe4241353959bc9120
+iio-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+char-misc.current	e49d033bddf5b565044e2abe4241353959bc9120
+soundwire-fixes	fde5d7f27108a444aa288ab9dfaa0a0c25e80b6d
+thunderbolt-fixes	d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+input-current	56cfe6f820a6315291eb5a1b82bb49633b993d3b
+crypto-current	0de9dc80625b0ca1cb9730c5ed1c5a8cab538369
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	e0146a108ce4d2c22b9510fd12268e3ee72a0161
+kselftest-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	ea9aadc06a9f10ad20a90edc0a484f1147d88a7a
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	2fb164f0ce95e504e2688b4f984893c29ebd19ab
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
+Tue, 13 Apr 2021 08:11:25 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  64% (6539/10143)
+HEAD is now at d434405aaab7 Linux 5.12-rc7
+Merging origin/master (89698becf06d Merge tag 'm68knommu-for-v5.12-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/gerg/m68knommu)
+$ git merge origin/master
+Updating d434405aaab7..89698becf06d
+Fast-forward
+ arch/m68k/include/asm/page_mm.h | 2 +-
+ 1 file changed, 1 insertion(+), 1 deletion(-)
+Merging fixes/fixes (e71ba9452f0b Linux 5.11-rc2)
+$ git merge fixes/fixes
+Already up to date.
+Merging kbuild-current/fixes (bcbcf50f5218 kbuild: fix ld-version.sh to not be affected by locale)
+$ git merge kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (163630b2d95b arc: Fix typos/spellos)
+$ git merge arc-current/for-curr
+Merge made by the 'recursive' strategy.
+ arch/arc/Makefile              | 2 +-
+ arch/arc/include/asm/cmpxchg.h | 4 ++--
+ arch/arc/kernel/process.c      | 8 ++++----
+ arch/arc/kernel/signal.c       | 4 ++--
+ 4 files changed, 9 insertions(+), 9 deletions(-)
+Merging arm-current/fixes (30e3b4f256b4 ARM: footbridge: fix PCI interrupt mapping)
+$ git merge arm-current/fixes
+Auto-merging arch/arm/Kconfig
+Merge made by the 'recursive' strategy.
+ arch/arm/Kconfig                         | 8 +++++++-
+ arch/arm/mach-footbridge/cats-pci.c      | 4 ++--
+ arch/arm/mach-footbridge/ebsa285-pci.c   | 4 ++--
+ arch/arm/mach-footbridge/netwinder-pci.c | 2 +-
+ arch/arm/mach-footbridge/personal-pci.c  | 5 ++---
+ arch/arm/mm/mmu.c                        | 3 +--
+ arch/arm/mm/pmsa-v7.c                    | 4 +++-
+ arch/arm/mm/pmsa-v8.c                    | 4 +++-
+ 8 files changed, 21 insertions(+), 13 deletions(-)
+Merging arm64-fixes/for-next/fixes (2decad92f473 arm64: mte: Ensure TIF_MTE_ASYNC_FAULT is set atomically)
+$ git merge arm64-fixes/for-next/fixes
+Merge made by the 'recursive' strategy.
+ arch/arm64/Kconfig                      |  6 +++++-
+ arch/arm64/include/asm/word-at-a-time.h | 10 +++++-----
+ arch/arm64/kernel/entry.S               | 10 ++++++----
+ 3 files changed, 16 insertions(+), 10 deletions(-)
+Merging arm-soc-fixes/arm/fixes (b9a9786a13ea Merge tag 'omap-for-v5.12/fixes-rc6-signed' of git://git.kernel.org/pub/scm/linux/kernel/git/tmlind/linux-omap into arm/fixes)
+$ git merge arm-soc-fixes/arm/fixes
+Auto-merging MAINTAINERS
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210413
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=5df924d19629975d565da37eb7268c7bf4d491fe

### Commit Message
```
[PATCH] Add linux-next specific files for 20210412

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   338 +
 Next/Trees        |   340 +
 Next/merge.log    | 14731 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 15410 insertions(+)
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
+origin		d434405aaab7d0ebc516b68a8fc4100922d7f5ef
+fixes		e71ba9452f0b5b2e8dc8aa5445198cd9214a6a62
+kbuild-current	bcbcf50f521843445c9ea320a0569874f88c4b7a
+arc-current	83520d62cc5a94d2ff0e2d37c8204fca13dd2637
+arm-current	30e3b4f256b4e366a61658c294f6a21b8626dda7
+arm64-fixes	185f2e5f51c2029efd9dd26cceb968a44fe053c6
+arm-soc-fixes	b9a9786a13ea158ee3b23614217f2e3158178421
+drivers-memory-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+m68k-current	a65a802aadba072ca7514fc0c301fd7fdc6fc6cb
+powerpc-fixes	791f9e36599d94af5a76d3f74d04e16326761aae
+s390-fixes	ad31a8c05196a3dc5283b193e9c74a72022d3c65
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	d19d8d345eecd9247cbe6cbf27aef271bd88aba7
+net		4e04e7513b0fa2fe8966a1c83fb473f1667e2810
+bpf		afd0be7299533bb2e2b09104399d8a467ecbd2c5
+ipsec		ef19e111337f6c3dca7019a8bad5fbc6fb18d635
+netfilter	d163a925ebbc6eb5b562b0f1d72c7e817aa75c40
+ipvs		fbea31808ca124dd73ff6bb1e67c9af4607c3e32
+wireless-drivers	65db391dd874db42279713405f29f4ac93682d13
+mac80211		864db232dc7036aa2de19749c3d5be0143b24f8f
+rdma-fixes	d1c803a9ccd7bd3aff5e989ccfb39ed3b799b975
+sound-current	c8426b2700b57d2760ff335840a02f66a64b6044
+sound-asoc-fixes	026baac1b42aff72430ff6e4da9546379d0a590a
+regmap-fixes	78d889705732ba856feee4d7bfa74a12fe48c480
+regulator-fixes	6068cc31dedd8326bf4546b194dd316f70f96ff5
+spi-fixes	9d32476c4a3f4c7d3abbf0ca38a827c307ebaf6f
+pci-current	cf673bd0cc973b25961d41355990beaed710068f
+driver-core.current	eed6e41813deb9ee622cd9242341f21430d7789f
+tty.current	e49d033bddf5b565044e2abe4241353959bc9120
+usb.current	bc2f3e4c662841dc19f7e7efae87782b9f3c0831
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	0d02ec6b3136c73c09e7859f0d0e4e2c4c07b49b
+usb-chipidea-fixes	cf97d7af246831ea23c216f17205f91319afc85f
+phy		da848f9a0e139bd0ad21afbdd425214d9f3d3b91
+staging.current	e49d033bddf5b565044e2abe4241353959bc9120
+iio-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+char-misc.current	e49d033bddf5b565044e2abe4241353959bc9120
+soundwire-fixes	fde5d7f27108a444aa288ab9dfaa0a0c25e80b6d
+thunderbolt-fixes	08fe7ae1857080f5075df5ac7fef2ecd4e289117
+input-current	56cfe6f820a6315291eb5a1b82bb49633b993d3b
+crypto-current	0de9dc80625b0ca1cb9730c5ed1c5a8cab538369
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	e0146a108ce4d2c22b9510fd12268e3ee72a0161
+kselftest-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	868833fbffbe51c487df4f95d4de9194264a4b30
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	2fb164f0ce95e504e2688b4f984893c29ebd19ab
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
+Mon, 12 Apr 2021 09:12:23 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  66% (6432/9606)
+HEAD is now at 3fb4f979b4fa Merge tag 's390-5.12-6' of git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux
+Merging origin/master (d434405aaab7 Linux 5.12-rc7)
+$ git merge origin/master
+Updating 3fb4f979b4fa..d434405aaab7
+Fast-forward
+ .mailmap                                           |   7 +
+ Documentation/ABI/testing/debugfs-moxtet           |   4 +-
+ Documentation/ABI/testing/debugfs-turris-mox-rwtm  |   2 +-
+ Documentation/ABI/testing/sysfs-bus-moxtet-devices |   6 +-
+ .../testing/sysfs-class-led-driver-turris-omnia    |   2 +-
+ .../ABI/testing/sysfs-firmware-turris-mox-rwtm     |  10 +-
+ .../devicetree/bindings/hwmon/ntc_thermistor.txt   |   2 +-
+ .../devicetree/bindings/i2c/i2c-gpio.yaml          |   2 +-
+ Documentation/devicetree/bindings/i2c/i2c-imx.yaml |   2 +-
+ .../devicetree/bindings/iio/adc/ingenic,adc.yaml   |   5 +-
+ .../devicetree/bindings/input/adc-joystick.yaml    |   4 +-
+ .../input/touchscreen/resistive-adc-touch.txt      |   5 +-
+ .../bindings/leds/cznic,turris-omnia-leds.yaml     |   2 +-
+ Documentation/devicetree/bindings/mfd/ab8500.txt   |   4 +-
+ .../devicetree/bindings/mfd/motorola-cpcap.txt     |  16 +-
+ .../devicetree/bindings/net/brcm,bcm4908-enet.yaml |   2 +-
+ .../bindings/net/ethernet-controller.yaml          |   2 +-
+ .../devicetree/bindings/net/micrel-ksz90x1.txt     |  96 +++++++++-
+ Documentation/networking/ethtool-netlink.rst       |  10 +-
+ MAINTAINERS                                        |  23 ++-
+ Makefile                                           |   2 +-
+ .../boot/dts/marvell/armada-3720-turris-mox.dts    |   2 +-
+ arch/ia64/include/asm/ptrace.h                     |   8 +-
+ arch/nds32/mm/cacheflush.c                         |   2 +-
+ arch/powerpc/kernel/Makefile                       |   4 +
+ arch/powerpc/kernel/ptrace/Makefile                |   4 +-
+ arch/powerpc/kernel/ptrace/ptrace-decl.h           |  14 --
+ arch/powerpc/kernel/ptrace/ptrace-fpu.c            |  10 ++
+ arch/powerpc/kernel/ptrace/ptrace-novsx.c          |   8 +
+ arch/powerpc/kernel/ptrace/ptrace-view.c           |   2 -
+ arch/powerpc/kernel/signal_32.c                    |  20 +--
+ arch/x86/include/asm/kfence.h                      |   7 +-
+ arch/x86/include/asm/smp.h                         |   2 +-
+ arch/x86/kernel/smpboot.c                          |  26 ++-
+ arch/x86/kernel/traps.c                            |   4 +-
+ arch/x86/net/bpf_jit_comp.c                        |  11 +-
+ arch/x86/net/bpf_jit_comp32.c                      |  11 +-
+ drivers/acpi/processor_idle.c                      |   4 +-
+ drivers/base/dd.c                                  |   8 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20210412
```
