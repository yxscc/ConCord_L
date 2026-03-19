# Patch Context: SYZBOT-5869fb71f59eac92

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6f861765464f43a71462d52026fbddfc858239a5

### Commit Message
```
[PATCH] fs: Block writes to mounted block devices

Ask block layer to block writes to block devices mounted by filesystems.

Signed-off-by: Jan Kara <jack@suse.cz>
Link: https://lore.kernel.org/r/20231101174325.10596-5-jack@suse.cz
Reviewed-by: Christian Brauner <brauner@kernel.org>
Reviewed-by: Jens Axboe <axboe@kernel.dk>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 include/linux/blkdev.h | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `include/linux/blkdev.h`

**Changed lines:**
```diff
-	(BLK_OPEN_READ | (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
+	(BLK_OPEN_READ | BLK_OPEN_RESTRICT_WRITES | \
+	 (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3a5879d495b226d0404098e3564462d5f1daa33b

### Commit Message
```
[PATCH 1/3] ata: libata-sata: improve sysfs description for
 ATA_LPM_UNKNOWN

Currently, both ATA_LPM_UNKNOWN (0) and ATA_LPM_MAX_POWER (1) displays
as "max_performance" in sysfs.

This is quite misleading as they are not the same.

For ATA_LPM_UNKNOWN, ata_eh_set_lpm() will not be called at all,
leaving the configuration in unknown state.
For ATA_LPM_MAX_POWER, ata_eh_set_lpm() is called, and setting the
policy to ATA_LPM_MAX_POWER.

This also matches the description of the SATA_MOBILE_LPM_POLICY Kconfig:
0 => Keep firmware settings
1 => Maximum performance

Thus, update the sysfs description for ATA_LPM_UNKNOWN to match reality.

While at it, update libata.h to mention that the ascii descriptions
are in libata-sata.c and not in libata-scsi.c.

Reviewed-by: Damien Le Moal <dlemoal@kernel.org>
Signed-off-by: Niklas Cassel <cassel@kernel.org>
---
 drivers/ata/libata-sata.c | 2 +-
 include/linux/libata.h    | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
```

### File: `drivers/ata/libata-sata.c`

**Changed lines:**
```diff
-	[ATA_LPM_UNKNOWN]		= "max_performance",
+	[ATA_LPM_UNKNOWN]		= "keep_firmware_settings",
```

### File: `include/linux/libata.h`

**Changed lines:**
```diff
- * alter libata-scsi.c (for the ascii descriptions)
+ * alter libata-sata.c (for the ascii descriptions)
```

### File: `drivers/ata/ahci.c`

**Changed lines:**
```diff
+	if (pdev->vendor == PCI_VENDOR_ID_ASMEDIA && pdev->device == 0x1166) {
+		dev_info(&pdev->dev, "ASM1166 has only six ports\n");
+		hpriv->saved_port_map = 0x3f;
+	}
+
```

### File: `drivers/ata/ahci.c`

**Changed lines:**
```diff
+	board_ahci_43bit_dma,
+	[board_ahci_43bit_dma] = {
+		AHCI_HFLAGS	(AHCI_HFLAG_43BIT_ONLY),
+		.flags		= AHCI_FLAG_COMMON,
+		.pio_mask	= ATA_PIO4,
+		.udma_mask	= ATA_UDMA6,
+		.port_ops	= &ahci_ops,
+	},
-	/* Asmedia */
+	/* ASMedia */
-	{ PCI_VDEVICE(ASMEDIA, 0x0611), board_ahci },	/* ASM1061 */
-	{ PCI_VDEVICE(ASMEDIA, 0x0612), board_ahci },	/* ASM1062 */
+	{ PCI_VDEVICE(ASMEDIA, 0x0611), board_ahci_43bit_dma },	/* ASM1061 */
+	{ PCI_VDEVICE(ASMEDIA, 0x0612), board_ahci_43bit_dma },	/* ASM1061/1062 */
-static int ahci_configure_dma_masks(struct pci_dev *pdev, int using_dac)
+static int ahci_configure_dma_masks(struct pci_dev *pdev,
+				    struct ahci_host_priv *hpriv)
-	const int dma_bits = using_dac ? 64 : 32;
+	int dma_bits;
+	if (hpriv->cap & HOST_CAP_64) {
+		dma_bits = 64;
+		if (hpriv->flags & AHCI_HFLAG_43BIT_ONLY)
+			dma_bits = 43;
+	} else {
+		dma_bits = 32;
+	}
+
-	rc = ahci_configure_dma_masks(pdev, hpriv->cap & HOST_CAP_64);
+	rc = ahci_configure_dma_masks(pdev, hpriv);
```

### File: `drivers/ata/ahci.h`

**Changed lines:**
```diff
+	AHCI_HFLAG_43BIT_ONLY		= BIT(29), /* 43bit DMA addr limit */
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a92b7d26c743b9dc06d520f863d624e94978a1d9

### Commit Message
```
[PATCH 1/2] accel/qaic: Call DRM helper function to destroy prime GEM
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

smatch warning:
	drivers/accel/qaic/qaic_data.c:620 qaic_free_object() error:
		dereferencing freed memory 'obj->import_attach'

obj->import_attach is detached and freed using dma_buf_detach().
But used after free to decrease the dmabuf ref count using
dma_buf_put().

drm_prime_gem_destroy() handles this issue and performs the proper clean
up instead of open coding it in the driver.

Fixes: ff13be830333 ("accel/qaic: Add datapath")
Reported-by: Sukrut Bellary <sukrut.bellary@linux.com>
Closes: https://lore.kernel.org/all/20230610021200.377452-1-sukrut.bellary@linux.com/
Suggested-by: Christian König <christian.koenig@amd.com>
Signed-off-by: Pranjal Ramajor Asha Kanojiya <quic_pkanojiy@quicinc.com>
Reviewed-by: Carl Vanderlip <quic_carlv@quicinc.com>
Reviewed-by: Jeffrey Hugo <quic_jhugo@quicinc.com>
Signed-off-by: Jeffrey Hugo <quic_jhugo@quicinc.com>
Reviewed-by: Christian König <christian.koenig@amd.com>
Link: https://patchwork.freedesktop.org/patch/msgid/20230614161528.11710-1-quic_jhugo@quicinc.com
---
 drivers/accel/qaic/qaic_data.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `drivers/accel/qaic/qaic_data.c`

**Changed lines:**
```diff
+#include <drm/drm_prime.h>
-		dma_buf_detach(obj->import_attach->dmabuf, obj->import_attach);
-		dma_buf_put(obj->import_attach->dmabuf);
+		drm_prime_gem_destroy(obj, NULL);
```

### File: `drivers/gpu/drm/display/drm_dp_mst_topology.c`

**Changed lines:**
```diff
-		drm_dbg_kms(state->dev, "Part 1 of payload creation for %s failed, skipping part 2\n",
+		drm_dbg_kms(mgr->dev, "Part 1 of payload creation for %s failed, skipping part 2\n",
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bfa3037d828050896ae52f6467b6ca2489ae6fb1

### Commit Message
```
[PATCH 1/5] fuse: add feature flag for expire-only

Add an init flag idicating whether the FUSE_EXPIRE_ONLY flag of
FUSE_NOTIFY_INVAL_ENTRY is effective.

This is needed for backports of this feature, otherwise the server could
just check the protocol version.

Fixes: 4f8d37020e1f ("fuse: add "expire only" mode to FUSE_NOTIFY_INVAL_ENTRY")
Cc: <stable@vger.kernel.org> # v6.2
Signed-off-by: Miklos Szeredi <mszeredi@redhat.com>
---
 fs/fuse/inode.c           | 3 ++-
 include/uapi/linux/fuse.h | 3 +++
 2 files changed, 5 insertions(+), 1 deletion(-)
```

### File: `fs/fuse/inode.c`

**Changed lines:**
```diff
-		FUSE_SECURITY_CTX | FUSE_CREATE_SUPP_GROUP;
+		FUSE_SECURITY_CTX | FUSE_CREATE_SUPP_GROUP |
+		FUSE_HAS_EXPIRE_ONLY;
```

### File: `include/uapi/linux/fuse.h`

**Changed lines:**
```diff
+ *  - add FUSE_HAS_EXPIRE_ONLY
+ * FUSE_HAS_EXPIRE_ONLY: kernel supports expiry-only entry invalidation
+#define FUSE_HAS_EXPIRE_ONLY	(1ULL << 35)
```

### File: `fs/fuse/dir.c`

**Changed lines:**
```diff
-	if (!outarg->nodeid)
-		goto out_put_forget;
```

### File: `fs/fuse/inode.c`

**Changed lines:**
```diff
-			u64 flags = arg->flags | (u64) arg->flags2 << 32;
+			u64 flags = arg->flags;
+
+			if (flags & FUSE_INIT_EXT)
+				flags |= (u64) arg->flags2 << 32;
```

### File: `fs/fuse/dir.c`

**Changed lines:**
```diff
-		if (ret == -ENOMEM)
+		if (ret == -ENOMEM || ret == -EINTR)
```

### File: `fs/fuse/ioctl.c`

**Changed lines:**
```diff
-static ssize_t fuse_send_ioctl(struct fuse_mount *fm, struct fuse_args *args)
+static ssize_t fuse_send_ioctl(struct fuse_mount *fm, struct fuse_args *args,
+			       struct fuse_ioctl_out *outarg)
-	ssize_t ret = fuse_simple_request(fm, args);
+	ssize_t ret;
+
+	args->out_args[0].size = sizeof(*outarg);
+	args->out_args[0].value = outarg;
+
+	ret = fuse_simple_request(fm, args);
+	if (ret >= 0 && outarg->result == -ENOSYS)
+		outarg->result = -ENOTTY;
+
-	ap.args.out_args[0].size = sizeof(outarg);
-	ap.args.out_args[0].value = &outarg;
-	transferred = fuse_send_ioctl(fm, &ap.args);
+	transferred = fuse_send_ioctl(fm, &ap.args, &outarg);
-	args.out_args[0].size = sizeof(outarg);
-	args.out_args[0].value = &outarg;
-	err = fuse_send_ioctl(fm, &args);
+	err = fuse_send_ioctl(fm, &args, &outarg);
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ecb1b8288dc7ccbdcb3b9df005fa1c0e0c0388a7

### Commit Message
```
[PATCH 01/88] wifi: p54: fix GCC format truncation warning with
 wiphy->fw_version

GCC 13.2 warns:

drivers/net/wireless/intersil/p54/fwio.c:128:34: warning: '%s' directive output may be truncated writing up to 39 bytes into a region of size 32 [-Wformat-truncation=]
drivers/net/wireless/intersil/p54/fwio.c:128:33: note: directive argument in the range [0, 16777215]
drivers/net/wireless/intersil/p54/fwio.c:128:33: note: directive argument in the range [0, 255]
drivers/net/wireless/intersil/p54/fwio.c:127:17: note: 'snprintf' output between 7 and 52 bytes into a destination of size 32

The issue here is that wiphy->fw_version is 32 bytes and in theory the string
we try to place there can be 39 bytes. wiphy->fw_version is used for providing
the firmware version to user space via ethtool, so not really important.
fw_version in theory can be 24 bytes but in practise it's shorter, so even if
print only 19 bytes via ethtool there should not be any practical difference.

I did consider removing fw_var from the string altogether or making the maximum
length for fw_version 19 bytes, but chose this approach as it was the least
intrusive.

Compile tested only.

Signed-off-by: Kalle Valo <kvalo@kernel.org>
Acked-by: Christian Lamparter <chunkeey@gmail.com> # Tested with Dell 1450 USB
Signed-off-by: Kalle Valo <kvalo@kernel.org>
Link: https://msgid.link/20231219162516.898205-1-kvalo@kernel.org
---
 drivers/net/wireless/intersil/p54/fwio.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `drivers/net/wireless/intersil/p54/fwio.c`

**Changed lines:**
```diff
-				"%s - %x.%x", fw_version,
+				"%.19s - %x.%x", fw_version,
```

### File: `drivers/net/wireless/ath/ath11k/core.h`

**Changed lines:**
```diff
-
-#ifdef CONFIG_ATH11K_DEBUGFS
-	struct dentry *debugfs_twt;
-#endif /* CONFIG_ATH11K_DEBUGFS */
```

### File: `drivers/net/wireless/ath/ath11k/debugfs.c`

**Changed lines:**
```diff
-void ath11k_debugfs_add_interface(struct ath11k_vif *arvif)
+void ath11k_debugfs_op_vif_add(struct ieee80211_hw *hw,
+			       struct ieee80211_vif *vif)
+	struct ath11k_vif *arvif = ath11k_vif_to_arvif(vif);
+	struct dentry *debugfs_twt;
-	arvif->debugfs_twt = debugfs_create_dir("twt",
-						arvif->vif->debugfs_dir);
-	debugfs_create_file("add_dialog", 0200, arvif->debugfs_twt,
+	debugfs_twt = debugfs_create_dir("twt",
+					 arvif->vif->debugfs_dir);
+	debugfs_create_file("add_dialog", 0200, debugfs_twt,
-	debugfs_create_file("del_dialog", 0200, arvif->debugfs_twt,
+	debugfs_create_file("del_dialog", 0200, debugfs_twt,
-	debugfs_create_file("pause_dialog", 0200, arvif->debugfs_twt,
+	debugfs_create_file("pause_dialog", 0200, debugfs_twt,
-	debugfs_create_file("resume_dialog", 0200, arvif->debugfs_twt,
+	debugfs_create_file("resume_dialog", 0200, debugfs_twt,
-void ath11k_debugfs_remove_interface(struct ath11k_vif *arvif)
-{
-	if (!arvif->debugfs_twt)
-		return;
-
-	debugfs_remove_recursive(arvif->debugfs_twt);
-	arvif->debugfs_twt = NULL;
-}
```

### File: `drivers/net/wireless/ath/ath11k/debugfs.h`

**Changed lines:**
```diff
-void ath11k_debugfs_add_interface(struct ath11k_vif *arvif);
-void ath11k_debugfs_remove_interface(struct ath11k_vif *arvif);
+void ath11k_debugfs_op_vif_add(struct ieee80211_hw *hw,
+			       struct ieee80211_vif *vif);
-static inline void ath11k_debugfs_add_interface(struct ath11k_vif *arvif)
-{
-}
-
-static inline void ath11k_debugfs_remove_interface(struct ath11k_vif *arvif)
-{
-}
-
```

### File: `drivers/net/wireless/ath/ath11k/mac.c`

**Changed lines:**
```diff
-	/* In the case of hardware recovery, debugfs files are
-	 * not deleted since ieee80211_ops.remove_interface() is
-	 * not invoked. In such cases, try to delete the files.
-	 * These will be re-created later.
-	 */
-	ath11k_debugfs_remove_interface(arvif);
-
-	ath11k_debugfs_add_interface(arvif);
-
-	ath11k_debugfs_remove_interface(arvif);
-
+	.vif_add_debugfs		= ath11k_debugfs_op_vif_add,
```

### File: `net/wireless/nl80211.c`

**Changed lines:**
```diff
+		if_start = 0;
```

### File: `net/mac80211/Kconfig`

**Changed lines:**
```diff
-	depends on !KERNEL_6_2
```

### File: `net/wireless/Kconfig`

**Changed lines:**
```diff
-	depends on !KERNEL_6_2
```

### File: `net/mac80211/sta_info.c`

**Changed lines:**
```diff
-		if (!(sta->sta.valid_links & BIT(i)))
+		struct link_sta_info *link_sta;
+
+		link_sta = rcu_access_pointer(sta->link[i]);
+		if (!link_sta)
```

### File: `drivers/net/wireless/intel/iwlwifi/iwl-dbg-tlv.c`

**Changed lines:**
```diff
- * Copyright (C) 2018-2023 Intel Corporation
+ * Copyright (C) 2018-2024 Intel Corporation
-	memcpy(node_trig->data + offset, trig->data, trig_data_len);
+	memcpy((u8 *)node_trig->data + offset, trig->data, trig_data_len);
```

### File: `net/mac80211/sta_info.c`

**Changed lines:**
```diff
+	ieee80211_check_fast_xmit(sta);
+
```

### File: `net/mac80211/tx.c`

**Changed lines:**
```diff
-	if (!test_sta_flag(sta, WLAN_STA_AUTHORIZED))
+	if (!test_sta_flag(sta, WLAN_STA_AUTHORIZED) || !sta->uploaded)
- run nginx/wrk test:
- continuously dump SMC-D connections in parallel:
```

### File: `net/smc/smc_diag.c`

**Changed lines:**
```diff
-	    !list_empty(&smc->conn.lgr->list)) {
+	    !list_empty(&smc->conn.lgr->list) && smc->conn.rmb_desc) {
```

### File: `tools/testing/selftests/drivers/net/bonding/settings`

**Changed lines:**
```diff
-timeout=120
+timeout=1200
```

### File: `include/net/inet_connection_sock.h`

**Changed lines:**
```diff
+static inline void inet_init_csk_locks(struct sock *sk)
+{
+	struct inet_connection_sock *icsk = inet_csk(sk);
+
+	spin_lock_init(&icsk->icsk_accept_queue.rskq_lock);
+	spin_lock_init(&icsk->icsk_accept_queue.fastopenq.lock);
+}
+
```

### File: `net/core/request_sock.c`

**Changed lines:**
```diff
-	spin_lock_init(&queue->rskq_lock);
-
-	spin_lock_init(&queue->fastopenq.lock);
```

### File: `net/ipv4/af_inet.c`

**Changed lines:**
```diff
+	if (INET_PROTOSW_ICSK & answer_flags)
+		inet_init_csk_locks(sk);
+
```

### File: `net/ipv4/inet_connection_sock.c`

**Changed lines:**
```diff
+
+	if (newsk)
+		inet_init_csk_locks(newsk);
+
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
+	/* FW may be unresponsive after FLR. FLR must complete within 100 msec
+	 * so wait before continuing with recovery.
+	 */
+	if (rc)
+		msleep(100);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
-					return rc;
+					goto get_rings_exit;
+get_rings_exit:
-	return 0;
+	return rc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
-	if (bp->flags & BNXT_FLAG_CHIP_P5_PLUS)
-		return DIV_ROUND_UP(rx_rings, BNXT_RSS_TABLE_ENTRIES_P5);
+	if (bp->flags & BNXT_FLAG_CHIP_P5_PLUS) {
+		if (!rx_rings)
+			return 0;
+		return bnxt_calc_nr_ring_pages(rx_rings - 1,
+					       BNXT_RSS_TABLE_ENTRIES_P5);
+	}
+			u16 rss_ctx = bnxt_get_nr_rss_ctxs(bp, ring_grps);
+
-			req->num_rsscos_ctxs =
-				cpu_to_le16(DIV_ROUND_UP(ring_grps, 64));
+			req->num_rsscos_ctxs = cpu_to_le16(rss_ctx);
+		u16 rss_ctx = bnxt_get_nr_rss_ctxs(bp, ring_grps);
+
-		req->num_rsscos_ctxs = cpu_to_le16(DIV_ROUND_UP(ring_grps, 64));
+		req->num_rsscos_ctxs = cpu_to_le16(rss_ctx);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_ethtool.c`

**Changed lines:**
```diff
-		return ALIGN(bp->rx_nr_rings, BNXT_RSS_TABLE_ENTRIES_P5);
+		return bnxt_get_nr_rss_ctxs(bp, bp->rx_nr_rings) *
+		       BNXT_RSS_TABLE_ENTRIES_P5;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
+	bnxt_init_napi(bp);
+		bnxt_del_napi(bp);
+	bnxt_del_napi(bp);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
-	tcs = netdev_get_num_tc(dev);
+	tcs = bp->num_tc;
-	if (netdev_get_num_tc(bp->dev))
+	if (bp->num_tc) {
+		bp->num_tc = 0;
+	}
-	int tcs = netdev_get_num_tc(bp->dev);
+	int tcs = bp->num_tc;
+		bp->num_tc = 0;
-	if (netdev_get_num_tc(dev) == tc)
+	if (bp->num_tc == tc)
+		bp->num_tc = tc;
+		bp->num_tc = 0;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.h`

**Changed lines:**
```diff
+	u8			num_tc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_dcb.c`

**Changed lines:**
```diff
-		int tc = netdev_get_num_tc(bp->dev);
+		int tc = bp->num_tc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_ethtool.c`

**Changed lines:**
```diff
-	tcs = netdev_get_num_tc(dev);
+	tcs = bp->num_tc;
-	tcs = netdev_get_num_tc(dev);
+	tcs = bp->num_tc;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_xdp.c`

**Changed lines:**
```diff
-	tc = netdev_get_num_tc(dev);
+	tc = bp->num_tc;
```

### File: `net/8021q/vlan_netlink.c`

**Changed lines:**
```diff
+			if (nla_type(attr) != IFLA_VLAN_QOS_MAPPING)
+				continue;
+			if (nla_type(attr) != IFLA_VLAN_QOS_MAPPING)
+				continue;
- Uses LL_RESERVED_SPACE() to reserve space.
- Check all conditions again after socket lock is held again.
- Do not account Ethernet header for mtu limitation.
```

### File: `net/llc/af_llc.c`

**Changed lines:**
```diff
+	DECLARE_SOCKADDR(struct sockaddr_llc *, addr, msg->msg_name);
-	DECLARE_SOCKADDR(struct sockaddr_llc *, addr, msg->msg_name);
+	int rc = -EINVAL, copied = 0, hdrlen, hh_len;
+	struct net_device *dev;
-	int rc = -EINVAL, copied = 0, hdrlen;
-	hdrlen = llc->dev->hard_header_len + llc_ui_header_len(sk, addr);
+	dev = llc->dev;
+	hh_len = LL_RESERVED_SPACE(dev);
+	hdrlen = llc_ui_header_len(sk, addr);
-	if (size > llc->dev->mtu)
-		size = llc->dev->mtu;
+	size = min_t(size_t, size, READ_ONCE(dev->mtu));
-	skb = sock_alloc_send_skb(sk, size, noblock, &rc);
+	skb = sock_alloc_send_skb(sk, hh_len + size, noblock, &rc);
-	skb->dev      = llc->dev;
+	if (sock_flag(sk, SOCK_ZAPPED) ||
+	    llc->dev != dev ||
+	    hdrlen != llc_ui_header_len(sk, addr) ||
+	    hh_len != LL_RESERVED_SPACE(dev) ||
+	    size > READ_ONCE(dev->mtu))
+		goto out;
+	skb->dev      = dev;
-	skb_reserve(skb, hdrlen);
+	skb_reserve(skb, hh_len + hdrlen);
```

### File: `include/net/llc_pdu.h`

**Changed lines:**
```diff
-	if (skb->protocol == htons(ETH_P_802_2))
-		memcpy(sa, eth_hdr(skb)->h_source, ETH_ALEN);
+	memcpy(sa, eth_hdr(skb)->h_source, ETH_ALEN);
-	if (skb->protocol == htons(ETH_P_802_2))
-		memcpy(da, eth_hdr(skb)->h_dest, ETH_ALEN);
+	memcpy(da, eth_hdr(skb)->h_dest, ETH_ALEN);
```

### File: `net/llc/llc_core.c`

**Changed lines:**
```diff
-static struct packet_type llc_tr_packet_type __read_mostly = {
-	.type = cpu_to_be16(ETH_P_TR_802_2),
-	.func = llc_rcv,
-};
-
-	dev_add_pack(&llc_tr_packet_type);
-	dev_remove_pack(&llc_tr_packet_type);
```

### File: `include/linux/skmsg.h`

**Changed lines:**
```diff
-static inline bool sk_is_udp(const struct sock *sk)
-{
-	return sk->sk_type == SOCK_DGRAM &&
-	       sk->sk_protocol == IPPROTO_UDP;
-}
-
```

### File: `include/net/inet_sock.h`

**Changed lines:**
```diff
-static inline bool sk_is_inet(struct sock *sk)
-{
-	return sk->sk_family == AF_INET || sk->sk_family == AF_INET6;
-}
-
```

### File: `include/net/sock.h`

**Changed lines:**
```diff
+static inline bool sk_is_inet(const struct sock *sk)
+{
+	int family = READ_ONCE(sk->sk_family);
+
+	return family == AF_INET || family == AF_INET6;
+}
+
-	return sk->sk_type == SOCK_STREAM && sk->sk_protocol == IPPROTO_TCP;
+	return sk_is_inet(sk) &&
+	       sk->sk_type == SOCK_STREAM &&
+	       sk->sk_protocol == IPPROTO_TCP;
+}
+
+static inline bool sk_is_udp(const struct sock *sk)
+{
+	return sk_is_inet(sk) &&
+	       sk->sk_type == SOCK_DGRAM &&
+	       sk->sk_protocol == IPPROTO_UDP;
```

### File: `net/core/sock.c`

**Changed lines:**
```diff
+#include <linux/udp.h>
-	return !skb_queue_empty_lockless(&sk->sk_receive_queue) ||
-	       sk_busy_loop_timeout(sk, start_time);
+	if (!skb_queue_empty_lockless(&sk->sk_receive_queue))
+		return true;
+
+	if (sk_is_udp(sk) &&
+	    !skb_queue_empty_lockless(&udp_sk(sk)->reader_queue))
+		return true;
+
+	return sk_busy_loop_timeout(sk, start_time);
```

### File: `drivers/net/ethernet/intel/idpf/idpf_lib.c`

**Changed lines:**
```diff
+	netdev->dev_port = idx;
+
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
+	struct netdev_name_node *name_node, *tmp;
+
+		netdev_for_each_altname_safe(dev, name_node, tmp)
+			if (netdev_name_in_use(&init_net, name_node->name)) {
+				netdev_name_node_del(name_node);
+				synchronize_rcu();
+				__netdev_name_node_alt_destroy(name_node);
+			}
+
```

### File: `net/core/dev.h`

**Changed lines:**
```diff
+#define netdev_for_each_altname_safe(dev, namenode, next)		\
+	list_for_each_entry_safe((namenode), (next), &(dev)->name_node->list, \
+				 list)
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
-		if (err)
+		if (err) {
+			dev_core_stats_rx_dropped_inc(tun->dev);
+		}
-		if (err < 0)
+		if (err < 0) {
+			dev_core_stats_rx_dropped_inc(tun->dev);
+		}
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
+		dev_sw_netstats_rx_add(tun->dev, xdp->data_end - xdp->data);
+		dev_sw_netstats_rx_add(tun->dev, xdp->data_end - xdp->data);
```

### File: `drivers/dpll/dpll_core.c`

**Changed lines:**
```diff
-		goto err;
+		goto err_pin_prop;
-		goto err;
+		goto err_xa_alloc;
-err:
+err_xa_alloc:
+err_pin_prop:
```

### File: `drivers/dpll/dpll_core.c`

**Changed lines:**
```diff
+static void dpll_pin_prop_free(struct dpll_pin_properties *prop)
+{
+	kfree(prop->package_label);
+	kfree(prop->panel_label);
+	kfree(prop->board_label);
+	kfree(prop->freq_supported);
+}
+
+static int dpll_pin_prop_dup(const struct dpll_pin_properties *src,
+			     struct dpll_pin_properties *dst)
+{
+	memcpy(dst, src, sizeof(*dst));
+	if (src->freq_supported && src->freq_supported_num) {
+		size_t freq_size = src->freq_supported_num *
+				   sizeof(*src->freq_supported);
+		dst->freq_supported = kmemdup(src->freq_supported,
+					      freq_size, GFP_KERNEL);
+		if (!src->freq_supported)
+			return -ENOMEM;
+	}
+	if (src->board_label) {
+		dst->board_label = kstrdup(src->board_label, GFP_KERNEL);
+		if (!dst->board_label)
+			goto err_board_label;
+	}
+	if (src->panel_label) {
+		dst->panel_label = kstrdup(src->panel_label, GFP_KERNEL);
+		if (!dst->panel_label)
+			goto err_panel_label;
+	}
+	if (src->package_label) {
+		dst->package_label = kstrdup(src->package_label, GFP_KERNEL);
+		if (!dst->package_label)
+			goto err_package_label;
+	}
+
+	return 0;
+
+err_package_label:
+	kfree(dst->panel_label);
+err_panel_label:
+	kfree(dst->board_label);
+err_board_label:
+	kfree(dst->freq_supported);
+	return -ENOMEM;
+}
+
-	pin->prop = prop;
+	ret = dpll_pin_prop_dup(prop, &pin->prop);
+	if (ret)
... (truncated)
```

### File: `drivers/dpll/dpll_core.h`

**Changed lines:**
```diff
- * @prop:		pointer to pin properties given by registerer
+ * @prop:		pin properties copied from the registerer
-	const struct dpll_pin_properties *prop;
+	struct dpll_pin_properties prop;
```

### File: `drivers/dpll/dpll_netlink.c`

**Changed lines:**
```diff
-	for (fs = 0; fs < pin->prop->freq_supported_num; fs++) {
+	for (fs = 0; fs < pin->prop.freq_supported_num; fs++) {
-		freq = pin->prop->freq_supported[fs].min;
+		freq = pin->prop.freq_supported[fs].min;
-		freq = pin->prop->freq_supported[fs].max;
+		freq = pin->prop.freq_supported[fs].max;
-	for (fs = 0; fs < pin->prop->freq_supported_num; fs++)
-		if (freq >= pin->prop->freq_supported[fs].min &&
-		    freq <= pin->prop->freq_supported[fs].max)
+	for (fs = 0; fs < pin->prop.freq_supported_num; fs++)
+		if (freq >= pin->prop.freq_supported[fs].min &&
+		    freq <= pin->prop.freq_supported[fs].max)
-	const struct dpll_pin_properties *prop = pin->prop;
+	const struct dpll_pin_properties *prop = &pin->prop;
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	      pin->prop->capabilities)) {
+	      pin->prop.capabilities)) {
-	if (phase_adj > pin->prop->phase_range.max ||
-	    phase_adj < pin->prop->phase_range.min) {
+	if (phase_adj > pin->prop.phase_range.max ||
+	    phase_adj < pin->prop.phase_range.min) {
-		prop = pin->prop;
+		prop = &pin->prop;
```

### File: `drivers/dpll/dpll_netlink.c`

**Changed lines:**
```diff
+static bool dpll_pin_available(struct dpll_pin *pin)
+{
+	struct dpll_pin_ref *par_ref;
+	unsigned long i;
+
+	if (!xa_get_mark(&dpll_pin_xa, pin->id, DPLL_REGISTERED))
+		return false;
+	xa_for_each(&pin->parent_refs, i, par_ref)
+		if (xa_get_mark(&dpll_pin_xa, par_ref->pin->id,
+				DPLL_REGISTERED))
+			return true;
+	xa_for_each(&pin->dpll_refs, i, par_ref)
+		if (xa_get_mark(&dpll_device_xa, par_ref->dpll->id,
+				DPLL_REGISTERED))
+			return true;
+	return false;
+}
+
-	if (WARN_ON(!xa_get_mark(&dpll_pin_xa, pin->id, DPLL_REGISTERED)))
+	if (!dpll_pin_available(pin))
+		if (!dpll_pin_available(pin)) {
+			nlmsg_free(msg);
+			return -ENODEV;
+		}
+		if (!dpll_pin_available(pin))
+			continue;
-	if (!info->user_ptr[0]) {
+	if (!info->user_ptr[0] ||
+	    !dpll_pin_available(info->user_ptr[0])) {
```

### File: `drivers/dpll/dpll_core.c`

**Changed lines:**
```diff
-#define ASSERT_PIN_REGISTERED(p)	\
-	WARN_ON_ONCE(!xa_get_mark(&dpll_pin_xa, (p)->id, DPLL_REGISTERED))
-	if (ASSERT_DPLL_REGISTERED(dpll))
-		return -EINVAL;
-	if (ASSERT_PIN_REGISTERED(parent))
-		return -EINVAL;
```

### File: `drivers/net/phy/micrel.c`

**Changed lines:**
```diff
+#define PTP_RX_VERSION				0x0248
+#define PTP_TX_VERSION				0x0288
+#define PTP_MAX_VERSION(x)			(((x) & GENMASK(7, 0)) << 8)
+#define PTP_MIN_VERSION(x)			((x) & GENMASK(7, 0))
+
+	/* Disable checking for minorVersionPTP field */
+	lanphy_write_page_reg(phydev, 5, PTP_RX_VERSION,
+			      PTP_MAX_VERSION(0xff) | PTP_MIN_VERSION(0x0));
+	lanphy_write_page_reg(phydev, 5, PTP_TX_VERSION,
+			      PTP_MAX_VERSION(0xff) | PTP_MIN_VERSION(0x0));
+
```

### File: `net/rds/af_rds.c`

**Changed lines:**
```diff
-		if (trace.rx_trace_pos[i] > RDS_MSG_RX_DGRAM_TRACE_MAX) {
+		if (trace.rx_trace_pos[i] >= RDS_MSG_RX_DGRAM_TRACE_MAX) {
```

### File: `net/ipv4/tcp.c`

**Changed lines:**
```diff
+			smp_mb__after_atomic();
```

### File: `tools/testing/selftests/net/so_incoming_cpu.c`

**Changed lines:**
```diff
+#include <fcntl.h>
+
-#define CLIENT_PER_SERVER	32 /* More sockets, more reliable */
-#define NR_SERVER		self->nproc
-#define NR_CLIENT		(CLIENT_PER_SERVER * NR_SERVER)
-
-	int nproc;
+static void write_sysctl(struct __test_metadata *_metadata,
+			 char *filename, char *string)
+{
+	int fd, len, ret;
+
+	fd = open(filename, O_WRONLY);
+	ASSERT_NE(fd, -1);
+
+	len = strlen(string);
+	ret = write(fd, string, len);
+	ASSERT_EQ(ret, len);
+}
+
+static void setup_netns(struct __test_metadata *_metadata)
+{
+	ASSERT_EQ(unshare(CLONE_NEWNET), 0);
+	ASSERT_EQ(system("ip link set lo up"), 0);
+
+	write_sysctl(_metadata, "/proc/sys/net/ipv4/ip_local_port_range", "10000 60001");
+	write_sysctl(_metadata, "/proc/sys/net/ipv4/tcp_tw_reuse", "0");
+}
+
+#define NR_PORT				(60001 - 10000 - 1)
+#define NR_CLIENT_PER_SERVER_DEFAULT	32
+static int nr_client_per_server, nr_server, nr_client;
+
-	self->nproc = get_nprocs();
-	ASSERT_LE(2, self->nproc);
+	setup_netns(_metadata);
+
+	nr_server = get_nprocs();
+	ASSERT_LE(2, nr_server);
+
+	if (NR_CLIENT_PER_SERVER_DEFAULT * nr_server < NR_PORT)
+		nr_client_per_server = NR_CLIENT_PER_SERVER_DEFAULT;
+	else
+		nr_client_per_server = NR_PORT / nr_server;
+
+	nr_client = nr_client_per_server * nr_server;
-	self->servers = malloc(sizeof(int) * NR_SERVER);
+	self->servers = malloc(sizeof(int) * nr_server);
-	for (i = 0; i < NR_SERVER; i++)
+	for (i = 0; i < nr_server; i++)
... (truncated)
```

### File: `net/netlink/af_netlink.c`

**Changed lines:**
```diff
-			vfree(skb->head);
+			vfree_atomic(skb->head);
```

### File: `net/ipv6/af_inet6.c`

**Changed lines:**
```diff
+	if (INET_PROTOSW_ICSK & answer_flags)
+		inet_init_csk_locks(sk);
+
```

### File: `arch/riscv/net/bpf_jit_comp64.c`

**Changed lines:**
```diff
+	bool is_struct_ops = flags & BPF_TRAMP_F_INDIRECT;
-	if (func_addr) {
+	if (!is_struct_ops) {
-	if (func_addr) {
+	if (!is_struct_ops) {
```

### File: `drivers/net/macsec.c`

**Changed lines:**
```diff
-	ret = skb_ensure_writable_head_tail(skb, dev);
-	if (unlikely(ret < 0)) {
-		macsec_txsa_put(tx_sa);
-		kfree_skb(skb);
-		return ERR_PTR(ret);
+	if (unlikely(skb_headroom(skb) < MACSEC_NEEDED_HEADROOM ||
+		     skb_tailroom(skb) < MACSEC_NEEDED_TAILROOM)) {
+		struct sk_buff *nskb = skb_copy_expand(skb,
+						       MACSEC_NEEDED_HEADROOM,
+						       MACSEC_NEEDED_TAILROOM,
+						       GFP_ATOMIC);
+		if (likely(nskb)) {
+			consume_skb(skb);
+			skb = nskb;
+		} else {
+			macsec_txsa_put(tx_sa);
+			kfree_skb(skb);
+			return ERR_PTR(-ENOMEM);
+		}
+	} else {
+		skb = skb_unshare(skb, GFP_ATOMIC);
+		if (!skb) {
+			macsec_txsa_put(tx_sa);
+			return ERR_PTR(-ENOMEM);
+		}
```

### File: `drivers/net/hyperv/netvsc_drv.c`

**Changed lines:**
```diff
-MODULE_PARM_DESC(ring_size, "Ring buffer size (# of pages)");
+MODULE_PARM_DESC(ring_size, "Ring buffer size (# of 4K pages)");
-	netvsc_ring_bytes = ring_size * PAGE_SIZE;
+	netvsc_ring_bytes = VMBUS_RING_SIZE(ring_size * 4096);
```

### File: `tools/testing/selftests/net/config`

**Changed lines:**
```diff
+CONFIG_BONDING=m
+CONFIG_BRIDGE_VLAN_FILTERING=y
+CONFIG_CRYPTO_CHACHA20POLY1305=m
+CONFIG_INET_DIAG=y
+CONFIG_IP_GRE=m
+CONFIG_IPV6_GRE=m
+CONFIG_IPV6_SEG6_LWTUNNEL=y
+CONFIG_L2TP_ETH=m
+CONFIG_L2TP_IP=m
+CONFIG_L2TP=m
+CONFIG_L2TP_V3=y
+CONFIG_MACSEC=m
+CONFIG_MACVLAN=y
+CONFIG_MACVTAP=y
+CONFIG_MPLS=y
+CONFIG_MPTCP=y
+CONFIG_NET_ACT_GACT=m
+CONFIG_NET_CLS_BASIC=m
+CONFIG_NET_CLS_U32=m
+CONFIG_NET_IPGRE_DEMUX=m
+CONFIG_NET_IPGRE=m
+CONFIG_NET_SCH_FQ_CODEL=m
+CONFIG_NET_SCH_HTB=m
+CONFIG_PSAMPLE=m
+CONFIG_TCP_MD5SIG=y
+CONFIG_TLS=m
+CONFIG_TUN=y
+CONFIG_XFRM_INTERFACE=m
```

### File: `include/net/sch_generic.h`

**Changed lines:**
```diff
+	void			(*tmplt_reoffload)(struct tcf_chain *chain,
+						   bool add,
+						   flow_setup_cb_t *cb,
+						   void *cb_priv);
```

### File: `net/sched/cls_api.c`

**Changed lines:**
```diff
+		if (chain->tmplt_ops && add)
+			chain->tmplt_ops->tmplt_reoffload(chain, true, cb,
+							  cb_priv);
+		if (chain->tmplt_ops && !add)
+			chain->tmplt_ops->tmplt_reoffload(chain, false, cb,
+							  cb_priv);
-	if (!ops->tmplt_create || !ops->tmplt_destroy || !ops->tmplt_dump) {
+	if (!ops->tmplt_create || !ops->tmplt_destroy || !ops->tmplt_dump ||
+	    !ops->tmplt_reoffload) {
```

### File: `net/sched/cls_flower.c`

**Changed lines:**
```diff
+static void fl_tmplt_reoffload(struct tcf_chain *chain, bool add,
+			       flow_setup_cb_t *cb, void *cb_priv)
+{
+	struct fl_flow_tmplt *tmplt = chain->tmplt_priv;
+	struct flow_cls_offload cls_flower = {};
+
+	cls_flower.rule = flow_rule_alloc(0);
+	if (!cls_flower.rule)
+		return;
+
+	cls_flower.common.chain_index = chain->index;
+	cls_flower.command = add ? FLOW_CLS_TMPLT_CREATE :
+				   FLOW_CLS_TMPLT_DESTROY;
+	cls_flower.cookie = (unsigned long) tmplt;
+	cls_flower.rule->match.dissector = &tmplt->dissector;
+	cls_flower.rule->match.mask = &tmplt->mask;
+	cls_flower.rule->match.key = &tmplt->dummy_key;
+
+	cb(TC_SETUP_CLSFLOWER, &cls_flower, cb_priv);
+	kfree(cls_flower.rule);
+}
+
+	.tmplt_reoffload = fl_tmplt_reoffload,
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en.h`

**Changed lines:**
```diff
-int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev);
+int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev, bool create_tises);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_common.c`

**Changed lines:**
```diff
-	for (i = 0; i < MLX5_MAX_PORTS; i++)
+	for (i = 0; i < mlx5e_get_num_lag_ports(mdev); i++)
-	for (i = 0; i < MLX5_MAX_PORTS; i++) {
+	for (i = 0; i < mlx5e_get_num_lag_ports(mdev); i++) {
-int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev)
+int mlx5e_create_mdev_resources(struct mlx5_core_dev *mdev, bool create_tises)
-	err = mlx5e_create_tises(mdev, res->tisn);
-	if (err) {
-		mlx5_core_err(mdev, "alloc tises failed, %d\n", err);
-		goto err_destroy_bfreg;
+	if (create_tises) {
+		err = mlx5e_create_tises(mdev, res->tisn);
+		if (err) {
+			mlx5_core_err(mdev, "alloc tises failed, %d\n", err);
+			goto err_destroy_bfreg;
+		}
+		res->tisn_valid = true;
+
-	mlx5e_destroy_tises(mdev, res->tisn);
+	if (res->tisn_valid)
+		mlx5e_destroy_tises(mdev, res->tisn);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_main.c`

**Changed lines:**
```diff
-	err = mlx5e_create_mdev_resources(mdev);
+	err = mlx5e_create_mdev_resources(mdev, true);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/ipoib/ipoib.c`

**Changed lines:**
```diff
-		err = mlx5e_create_mdev_resources(mdev);
+		err = mlx5e_create_mdev_resources(mdev, false);
```

### File: `include/linux/mlx5/driver.h`

**Changed lines:**
```diff
+		bool			   tisn_valid;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/vport.c`

**Changed lines:**
```diff
+int mlx5_query_nic_vport_sd_group(struct mlx5_core_dev *mdev, u8 *sd_group)
+{
+	int outlen = MLX5_ST_SZ_BYTES(query_nic_vport_context_out);
+	u32 *out;
+	int err;
+
+	out = kvzalloc(outlen, GFP_KERNEL);
+	if (!out)
+		return -ENOMEM;
+
+	err = mlx5_query_nic_vport_context(mdev, 0, out);
+	if (err)
+		goto out;
+
+	*sd_group = MLX5_GET(query_nic_vport_context_out, out,
+			     nic_vport_context.sd_group);
+out:
+	kvfree(out);
+	return err;
+}
+
```

### File: `include/linux/mlx5/mlx5_ifc.h`

**Changed lines:**
```diff
-	u8	   reserved_at_60[0xd0];
+	u8	   reserved_at_60[0xa0];
+	u8	   reserved_at_100[0x1];
+	u8         sd_group[0x3];
+	u8	   reserved_at_104[0x1c];
+
+	u8	   reserved_at_120[0x10];
-	u8         reserved_at_28[0x15];
-	u8         sd_group[0x3];
+	u8         reserved_at_28[0x18];
```

### File: `include/linux/mlx5/vport.h`

**Changed lines:**
```diff
+int mlx5_query_nic_vport_sd_group(struct mlx5_core_dev *mdev, u8 *sd_group);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/ptp.c`

**Changed lines:**
```diff
-	md_buff[*md_buff_sz++] = metadata_id;
+	md_buff[(*md_buff_sz)++] = metadata_id;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tc.c`

**Changed lines:**
```diff
-					  mlx5e_rqt_size(mdev, priv->max_nch));
+					  mlx5e_rqt_size(mdev, hp->num_channels));
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tc.c`

**Changed lines:**
```diff
+
+		list_del(&peer_flow->peer_flows);
-			list_del(&peer_flow->peer_flows);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/cmd.c`

**Changed lines:**
```diff
+	unsigned long flags;
-	spin_lock_irq(&stats->lock);
+	spin_lock_irqsave(&stats->lock, flags);
-	spin_unlock_irq(&stats->lock);
+	spin_unlock_irqrestore(&stats->lock, flags);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/esw/bridge_mcast.c`

**Changed lines:**
```diff
+	rule_spec->flow_context.flags |= FLOW_CONTEXT_UPLINK_HAIRPIN_EN;
+	rule_spec->flow_context.flags |= FLOW_CONTEXT_UPLINK_HAIRPIN_EN;
+	rule_spec->flow_context.flags |= FLOW_CONTEXT_UPLINK_HAIRPIN_EN;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/fs_cmd.c`

**Changed lines:**
```diff
+	MLX5_SET(flow_context, in_flow_context, uplink_hairpin_en,
+		 !!(fte->flow_context.flags & FLOW_CONTEXT_UPLINK_HAIRPIN_EN));
```

### File: `include/linux/mlx5/fs.h`

**Changed lines:**
```diff
+	FLOW_CONTEXT_UPLINK_HAIRPIN_EN = BIT(1),
```

### File: `include/linux/mlx5/mlx5_ifc.h`

**Changed lines:**
```diff
-	u8         reserved_at_81[0x1];
+	u8         uplink_hairpin_en[0x1];
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/dr_action.c`

**Changed lines:**
```diff
+			attr.hit_gvmi = nic_dmn->drop_icm_addr >> 48;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/dr_action.c`

**Changed lines:**
```diff
-			attr.hit_gvmi = action->vport->caps->vhca_gvmi;
-			dest_action = action;
-			attr.final_icm_addr = rx_rule ?
-				action->vport->caps->icm_address_rx :
-				action->vport->caps->icm_address_tx;
+			if (unlikely(rx_rule && action->vport->caps->num == MLX5_VPORT_UPLINK)) {
+				/* can't go to uplink on RX rule - dropping instead */
+				attr.final_icm_addr = nic_dmn->drop_icm_addr;
+				attr.hit_gvmi = nic_dmn->drop_icm_addr >> 48;
+			} else {
+				attr.hit_gvmi = action->vport->caps->vhca_gvmi;
+				dest_action = action;
+				attr.final_icm_addr = rx_rule ?
+						      action->vport->caps->icm_address_rx :
+						      action->vport->caps->icm_address_tx;
+			}
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/lib/aso.c`

**Changed lines:**
```diff
-	MLX5_SET(cqc,   cqc, cq_period_mode, DIM_CQ_PERIOD_MODE_START_FROM_EQE);
+	MLX5_SET(cqc,   cqc, cq_period_mode, MLX5_CQ_PERIOD_MODE_START_FROM_EQE);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/params.c`

**Changed lines:**
```diff
-	allow_swp =
-		mlx5_geneve_tx_allowed(mdev) || !!mlx5_ipsec_device_caps(mdev);
+	allow_swp = mlx5_geneve_tx_allowed(mdev) ||
+		    (mlx5_ipsec_device_caps(mdev) & MLX5_IPSEC_CAP_CRYPTO);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_accel/ipsec.c`

**Changed lines:**
```diff
+	attrs->dir = x->xso.dir;
+
+		if (attrs->dir == XFRM_DEV_OFFLOAD_OUT)
+			goto skip_replay_window;
+
-	attrs->dir = x->xso.dir;
+skip_replay_window:
-		if (x->replay_esn && x->replay_esn->replay_window != 32 &&
+		if (x->replay_esn && x->xso.dir == XFRM_DEV_OFFLOAD_IN &&
+		    x->replay_esn->replay_window != 32 &&
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_arfs.c`

**Changed lines:**
```diff
-	in = kvzalloc(inlen, GFP_KERNEL);
-	if  (!in || !ft->g) {
-		kfree(ft->g);
-		kvfree(in);
+	if (!ft->g)
+
+	in = kvzalloc(inlen, GFP_KERNEL);
+	if (!in) {
+		err = -ENOMEM;
+		goto err_free_g;
-		goto out;
+		goto err_free_in;
-		goto out;
+		goto err_free_in;
-		goto err;
+		goto err_clean_group;
-		goto err;
+		goto err_clean_group;
-err:
+err_clean_group:
-out:
+err_free_in:
-
+err_free_g:
+	kfree(ft->g);
+	ft->g = NULL;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/fs_tt_redirect.c`

**Changed lines:**
```diff
+		ft->g = NULL;
- Correct comments for nlpid, family, udlen and udata in struct nft_table,
- Add comment for data in struct nft_set_elem.
- Add comment for flags in struct nft_ctx.
- Add comments for timeout in struct nft_set_iter, and flags is not a
- Add comments for commit, abort, estimate and gc_init in struct
- Add comments for pending_update, num_exprs, exprs and catchall_list
- Add comment for ext_len in struct nft_set_ext_tmpl.
- Add comment for inner_ops in struct nft_expr_type.
- Add comments for clone, destroy_clone, reduce, gc, offload,
- Add comments for blob_gen_0, blob_gen_1, bound, genmask, udlen, udata,
- Add comment for flags in struct nft_base_chain.
- Add comments for udlen, udata in struct nft_object.
- Add comment for type in struct nft_object_ops.
- Add comment for hook_list in struct nft_flowtable, and remove comments
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
+ *	@flags: modifiers to new request
+ *	@data: element data
- *	@flags: flags
+ *	@timeout: element timeout
- *	@NFT_LOOKUP_O_1: constant, O(1)
- *	@NFT_LOOKUP_O_LOG_N: logarithmic, O(log N)
- *	@NFT_LOOKUP_O_N: linear, O(N)
+ *	@NFT_SET_CLASS_O_1: constant, O(1)
+ *	@NFT_SET_CLASS_O_LOG_N: logarithmic, O(log N)
+ *	@NFT_SET_CLASS_O_N: linear, O(N)
+ *	@commit: commit set elements
+ *	@abort: abort set elements
+ *	@estimate: estimate the required memory size and the lookup complexity class
+ *	@gc_init: initialize garbage collection
- *	@expr: stateful expression
+ *	@pending_update: list of pending update set element
+ *	@num_exprs: numbers of exprs
+ *	@exprs: stateful expression
+ *	@catchall_list: list of catch-all set element
+ *	@ext_len: length of the expected extension(used to sanity check)
+ *	@inner_ops: inner ops, used for inner packet operation
+ *	@clone: Expression clone function
+ *	@destroy_clone: destruction clone function
- *	@type: expression type
+ *	@reduce: reduce expression
+ *	@gc: garbage collection expression
+ *	@offload: hardware offload expression
+ *	@offload_action: function to report true/false to allocate one slot or not in the flow
+ *			 offload array
+ *	@offload_stats: function to synchronize hardware stats via updating the counter expression
+ *	@type: expression type
+ *	@blob_gen_0: rule blob pointer to the current generation
+ *	@blob_gen_1: rule blob pointer to the future generation
- *	@flags: bitmask of enum nft_chain_flags
+ *	@flags: bitmask of enum NFTA_CHAIN_FLAGS
+ *	@bound: bind or not
+ *	@genmask: generation mask
+ *	@udlen: user data length
+ *	@udata: user data in the chain
+ *	@blob_next: rule blob pointer to the next in the chain
+ *	@flags: indicate the base chain disabled or not
- *	@key:  keys that identify this object
+ *	@key: keys that identify this object
+ *	@udlen: length of user data
+ *	@udata: user data
+ *	@type: pointer to object type
- *	@dev_name: array of device names
+ *	@hook_list: hook list for hooks per net_device in flowtables
- * 	@ops: array of hooks
```

### File: `net/netfilter/nft_chain_filter.c`

**Changed lines:**
```diff
+	struct nft_base_chain *basechain;
-	struct nft_table *table;
+	struct nft_table *table;
-		if (table->family != NFPROTO_NETDEV)
+		if (table->family != NFPROTO_NETDEV &&
+		    table->family != NFPROTO_INET)
+			basechain = nft_base_chain(chain);
+			if (table->family == NFPROTO_INET &&
+			    basechain->ops.hooknum != NF_INET_INGRESS)
+				continue;
+
```

### File: `net/netfilter/nft_limit.c`

**Changed lines:**
```diff
+	u64 unit, tokens, rate_with_burst;
-	u64 unit, tokens;
+	if (priv->rate == 0)
+		return -EINVAL;
+
-	priv->nsecs = unit * NSEC_PER_SEC;
-	if (priv->rate == 0 || priv->nsecs < unit)
+	if (check_mul_overflow(unit, NSEC_PER_SEC, &priv->nsecs))
-	if (priv->rate + priv->burst < priv->rate)
+	if (check_add_overflow(priv->rate, priv->burst, &rate_with_burst))
-		tokens = div64_u64(priv->nsecs, priv->rate) * priv->burst;
+		u64 tmp = div64_u64(priv->nsecs, priv->rate);
+
+		if (check_mul_overflow(tmp, priv->burst, &tokens))
+			return -EOVERFLOW;
+		u64 tmp;
+
-		tokens = div64_u64(priv->nsecs * (priv->rate + priv->burst),
-				 priv->rate);
+		if (check_mul_overflow(priv->nsecs, rate_with_burst, &tmp))
+			return -EOVERFLOW;
+
+		tokens = div64_u64(tmp, priv->rate);
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
+#define NFT_SET_MAX_ANONLEN 16
+		if (strnlen(name, NFT_SET_MAX_ANONLEN) >= NFT_SET_MAX_ANONLEN)
+			return -EINVAL;
+
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-	default:
-		switch (data->verdict.code & NF_VERDICT_MASK) {
-		case NF_ACCEPT:
-		case NF_DROP:
-		case NF_QUEUE:
-			break;
-		default:
-			return -EINVAL;
-		}
-		fallthrough;
+	case NF_ACCEPT:
+	case NF_DROP:
+	case NF_QUEUE:
+		break;
+	default:
+		return -EINVAL;
```

### File: `net/netfilter/nft_compat.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_BRIDGE &&
+	    ctx->family != NFPROTO_ARP)
+		return -EOPNOTSUPP;
+
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_BRIDGE &&
+	    ctx->family != NFPROTO_ARP)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_flow_offload.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_nat.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_rt.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_socket.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_synproxy.c`

**Changed lines:**
```diff
-	case NFPROTO_BRIDGE:
-	case NFPROTO_BRIDGE:
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_tproxy.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `net/netfilter/nft_xfrm.c`

**Changed lines:**
```diff
+	if (ctx->family != NFPROTO_IPV4 &&
+	    ctx->family != NFPROTO_IPV6 &&
+	    ctx->family != NFPROTO_INET)
+		return -EOPNOTSUPP;
+
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
+	/* Wait a bit for the reset to take effect */
+	udelay(10);
+
```

### File: `drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c`

**Changed lines:**
```diff
+/* Cleanup pool before actual initialization in the OS */
+static void mvpp2_bm_pool_cleanup(struct mvpp2 *priv, int pool_id)
+{
+	unsigned int thread = mvpp2_cpu_to_thread(priv, get_cpu());
+	u32 val;
+	int i;
+
+	/* Drain the BM from all possible residues left by firmware */
+	for (i = 0; i < MVPP2_BM_POOL_SIZE_MAX; i++)
+		mvpp2_thread_read(priv, thread, MVPP2_BM_PHY_ALLOC_REG(pool_id));
+
+	put_cpu();
+
+	/* Stop the BM pool */
+	val = mvpp2_read(priv, MVPP2_BM_POOL_CTRL_REG(pool_id));
+	val |= MVPP2_BM_STOP_MASK;
+	mvpp2_write(priv, MVPP2_BM_POOL_CTRL_REG(pool_id), val);
+}
+
+	if (priv->percpu_pools)
+		poolnum = mvpp2_get_nrxqs(priv) * 2;
+
+	/* Clean up the pool state in case it contains stale state */
+	for (i = 0; i < poolnum; i++)
+		mvpp2_bm_pool_cleanup(priv, i);
+
-		poolnum = mvpp2_get_nrxqs(priv) * 2;
```

### File: `tools/testing/selftests/net/rps_default_mask.sh`

**Changed lines:**
```diff
-#!/bin/sh
+#!/bin/bash
+
+	# In case there is more than 32 CPUs we need to remove commas from masks
+	rps_mask=${rps_mask//,}
+	expected_rps_mask=${expected_rps_mask//,}
```

### File: `tools/testing/selftests/drivers/net/netdevsim/udp_tunnel_nic.sh`

**Changed lines:**
```diff
+    ifconfig $NSIM_NETDEV up
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+    NSIM_NETDEV=`get_netdev_name old_netdevs`
+NSIM_NETDEV=`get_netdev_name old_netdevs`
```

### File: `drivers/net/ethernet/8390/8390.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor 8390 core driver");
```

### File: `drivers/net/ethernet/8390/8390p.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor 8390 core for ISA driver");
```

### File: `drivers/net/ethernet/8390/apne.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor 8390 Amiga PCMCIA ethernet driver");
```

### File: `drivers/net/ethernet/8390/hydra.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Zorro-II Hydra 8390 ethernet driver");
```

### File: `drivers/net/ethernet/8390/stnic.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("National Semiconductor DP83902AV ethernet driver");
```

### File: `drivers/net/ethernet/8390/zorro8390.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Zorro NS8390-based ethernet driver");
```

### File: `drivers/net/ethernet/broadcom/bcm4908_enet.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom BCM4908 Gigabit Ethernet driver");
```

### File: `drivers/net/ethernet/broadcom/bgmac-bcma-mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit BCMA MDIO helpers");
```

### File: `drivers/net/ethernet/broadcom/bgmac-bcma.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit BCMA interface driver");
```

### File: `drivers/net/ethernet/broadcom/bgmac-platform.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit platform interface driver");
```

### File: `drivers/net/ethernet/broadcom/bgmac.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom iProc GBit driver");
```

### File: `drivers/net/ethernet/cavium/liquidio/lio_core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Cavium LiquidIO Intelligent Server Adapter Core");
```

### File: `drivers/net/ethernet/cirrus/ep93xx_eth.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Cirrus EP93xx Ethernet driver");
```

### File: `drivers/net/ethernet/ezchip/nps_enet.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("EZchip NPS Ethernet driver");
```

### File: `drivers/net/ethernet/freescale/enetc/enetc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NXP ENETC Ethernet driver");
```

### File: `drivers/net/ethernet/freescale/fec_main.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NXP Fast Ethernet Controller (FEC) driver");
```

### File: `drivers/net/ethernet/freescale/fsl_pq_mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Freescale PQ MDIO helpers");
```

### File: `drivers/net/ethernet/litex/litex_liteeth.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("LiteX Liteeth Ethernet driver");
```

### File: `drivers/net/ethernet/marvell/octeontx2/af/mbox.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Marvell RVU NIC Mbox helpers");
```

### File: `net/xdp/xsk.c`

**Changed lines:**
```diff
-	if (err || likely(!frags))
-		goto out;
+	if (err)
+		goto err;
+	if (likely(!frags))
+		return 0;
-			return err;
+			goto err;
-out:
+	return 0;
+err:
+	xsk_buff_free(xdp);
```

### File: `drivers/net/ethernet/intel/i40e/i40e_xsk.c`

**Changed lines:**
```diff
-		first->flags = 0;
```

### File: `drivers/net/ethernet/intel/ice/ice_xsk.c`

**Changed lines:**
```diff
-			xdp_buff_clear_frags_flag(first);
```

### File: `include/net/xdp_sock_drv.h`

**Changed lines:**
```diff
+	xdp->flags = 0;
```

### File: `net/xdp/xsk_buff_pool.c`

**Changed lines:**
```diff
+	xskb->xdp.flags = 0;
```

### File: `include/net/xdp_sock_drv.h`

**Changed lines:**
```diff
+static inline void xsk_buff_del_tail(struct xdp_buff *tail)
+{
+	struct xdp_buff_xsk *xskb = container_of(tail, struct xdp_buff_xsk, xdp);
+
+	list_del(&xskb->xskb_list_node);
+}
+
+static inline struct xdp_buff *xsk_buff_get_tail(struct xdp_buff *first)
+{
+	struct xdp_buff_xsk *xskb = container_of(first, struct xdp_buff_xsk, xdp);
+	struct xdp_buff_xsk *frag;
+
+	frag = list_last_entry(&xskb->pool->xskb_list, struct xdp_buff_xsk,
+			       xskb_list_node);
+	return &frag->xdp;
+}
+
+static inline void xsk_buff_del_tail(struct xdp_buff *tail)
+{
+}
+
+static inline struct xdp_buff *xsk_buff_get_tail(struct xdp_buff *first)
+{
+	return NULL;
+}
+
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
+#include <net/xdp_sock_drv.h>
+static void bpf_xdp_shrink_data_zc(struct xdp_buff *xdp, int shrink,
+				   struct xdp_mem_info *mem_info, bool release)
+{
+	struct xdp_buff *zc_frag = xsk_buff_get_tail(xdp);
+
+	if (release) {
+		xsk_buff_del_tail(zc_frag);
+		__xdp_return(NULL, mem_info, false, zc_frag);
+	} else {
+		zc_frag->data_end -= shrink;
+	}
+}
+
+static bool bpf_xdp_shrink_data(struct xdp_buff *xdp, skb_frag_t *frag,
+				int shrink)
+{
+	struct xdp_mem_info *mem_info = &xdp->rxq->mem;
+	bool release = skb_frag_size(frag) == shrink;
+
+	if (mem_info->type == MEM_TYPE_XSK_BUFF_POOL) {
+		bpf_xdp_shrink_data_zc(xdp, shrink, mem_info, release);
+		goto out;
+	}
+
+	if (release) {
+		struct page *page = skb_frag_page(frag);
+
+		__xdp_return(page_address(page), mem_info, false, NULL);
+	}
+
+out:
+	return release;
+}
+
-
-		if (skb_frag_size(frag) == shrink) {
-			struct page *page = skb_frag_page(frag);
-
-			__xdp_return(page_address(page), &xdp->rxq->mem,
-				     false, NULL);
+		if (bpf_xdp_shrink_data(xdp, frag, shrink)) {
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx.c`

**Changed lines:**
```diff
-	rx_buf->act = ret;
-	if (unlikely(xdp_buff_has_frags(xdp)))
-		ice_set_rx_bufs_act(xdp, rx_ring, ret);
+	ice_set_rx_bufs_act(xdp, rx_ring, ret);
-		if (unlikely(xdp_buff_has_frags(xdp)))
-			ice_set_rx_bufs_act(xdp, rx_ring, ICE_XDP_CONSUMED);
+		ice_set_rx_bufs_act(xdp, rx_ring, ICE_XDP_CONSUMED);
+	/* remember frag count before XDP prog execution; bpf_xdp_adjust_tail()
+	 * can pop off frags but driver has to handle it on its own
+	 */
+	rx_ring->nr_frags = sinfo->nr_frags;
+		rx_ring->nr_frags = 0;
+			rx_ring->nr_frags = 0;
+		rx_ring->nr_frags = 0;
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx.h`

**Changed lines:**
```diff
+	u32 nr_frags;
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx_lib.h`

**Changed lines:**
```diff
- * to one before last. Last one is handled by caller of this function as it
- * is the EOP frag that is currently being processed. This function is
- * supposed to be called only when XDP buffer contains frags.
+ * to the last.
-	const struct skb_shared_info *sinfo = xdp_get_shared_info_from_buff(xdp);
-	u32 first = rx_ring->first_desc;
-	u32 nr_frags = sinfo->nr_frags;
+	u32 sinfo_frags = xdp_get_shared_info_from_buff(xdp)->nr_frags;
+	u32 nr_frags = rx_ring->nr_frags + 1;
+	u32 idx = rx_ring->first_desc;
-		buf = &rx_ring->rx_buf[first];
+		buf = &rx_ring->rx_buf[idx];
-		if (++first == cnt)
-			first = 0;
+		if (++idx == cnt)
+			idx = 0;
+	}
+
+	/* adjust pagecnt_bias on frags freed by XDP prog */
+	if (sinfo_frags < rx_ring->nr_frags && act == ICE_XDP_CONSUMED) {
+		u32 delta = rx_ring->nr_frags - sinfo_frags;
+
+		while (delta) {
+			if (idx == 0)
+				idx = cnt - 1;
+			else
+				idx--;
+			buf = &rx_ring->rx_buf[idx];
+			buf->pagecnt_bias--;
+			delta--;
+		}
```

### File: `drivers/net/ethernet/intel/i40e/i40e_txrx.c`

**Changed lines:**
```diff
-	u32 next = rx_ring->next_to_clean;
+	u32 nr_frags = xdp_get_shared_info_from_buff(xdp)->nr_frags;
+	u32 next = rx_ring->next_to_clean, i = 0;
-		if (xdp_res == I40E_XDP_CONSUMED)
-			rx_buffer->pagecnt_bias++;
-		else
+		if (xdp_res != I40E_XDP_CONSUMED)
+		else if (i++ <= nr_frags)
+			rx_buffer->pagecnt_bias++;
- * @nr_frags: number of buffers for the packet
-					  struct xdp_buff *xdp,
-					  u32 nr_frags)
+					  struct xdp_buff *xdp)
+	struct skb_shared_info *sinfo;
+	u32 nr_frags = 0;
+	if (unlikely(xdp_buff_has_frags(xdp))) {
+		sinfo = xdp_get_shared_info_from_buff(xdp);
+		nr_frags = sinfo->nr_frags;
+	}
-		struct skb_shared_info *sinfo, *skinfo = skb_shinfo(skb);
+		struct skb_shared_info *skinfo = skb_shinfo(skb);
-		sinfo = xdp_get_shared_info_from_buff(xdp);
- * @nr_frags: number of buffers for the packet
-				      struct xdp_buff *xdp,
-				      u32 nr_frags)
+				      struct xdp_buff *xdp)
+	struct skb_shared_info *sinfo;
+	u32 nr_frags;
+	if (unlikely(xdp_buff_has_frags(xdp))) {
+		sinfo = xdp_get_shared_info_from_buff(xdp);
+		nr_frags = sinfo->nr_frags;
+	}
+
-		struct skb_shared_info *sinfo;
-
-		sinfo = xdp_get_shared_info_from_buff(xdp);
-				skb = i40e_build_skb(rx_ring, xdp, nfrags);
+				skb = i40e_build_skb(rx_ring, xdp);
-				skb = i40e_construct_skb(rx_ring, xdp, nfrags);
+				skb = i40e_construct_skb(rx_ring, xdp);
```

### File: `drivers/net/ethernet/intel/ice/ice_txrx.c`

**Changed lines:**
```diff
-	if (rx_ring->vsi->type == ICE_VSI_PF &&
-	    !xdp_rxq_info_is_reg(&rx_ring->xdp_rxq))
-		if (xdp_rxq_info_reg(&rx_ring->xdp_rxq, rx_ring->netdev,
-				     rx_ring->q_index, rx_ring->q_vector->napi.napi_id))
-			goto err;
```

### File: `drivers/net/ethernet/intel/i40e/i40e_xsk.c`

**Changed lines:**
```diff
-				   virt_to_page(xdp->data_hard_start), 0, size);
+				   virt_to_page(xdp->data_hard_start),
+				   XDP_PACKET_HEADROOM, size);
```

### File: `drivers/net/ethernet/intel/ice/ice_xsk.c`

**Changed lines:**
```diff
-				   virt_to_page(xdp->data_hard_start), 0, size);
+				   virt_to_page(xdp->data_hard_start),
+				   XDP_PACKET_HEADROOM, size);
```

### File: `drivers/net/ethernet/intel/ice/ice_base.c`

**Changed lines:**
```diff
-		if (!xdp_rxq_info_is_reg(&ring->xdp_rxq))
-			/* coverity[check_return] */
-			__xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
-					   ring->q_index,
-					   ring->q_vector->napi.napi_id,
-					   ring->vsi->rx_buf_len);
+		if (!xdp_rxq_info_is_reg(&ring->xdp_rxq)) {
+			err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+						 ring->q_index,
+						 ring->q_vector->napi.napi_id,
+						 ring->rx_buf_len);
+			if (err)
+				return err;
+		}
-			xdp_rxq_info_unreg_mem_model(&ring->xdp_rxq);
+			xdp_rxq_info_unreg(&ring->xdp_rxq);
+			err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+						 ring->q_index,
+						 ring->q_vector->napi.napi_id,
+						 ring->rx_buf_len);
+			if (err)
+				return err;
-			if (!xdp_rxq_info_is_reg(&ring->xdp_rxq))
-				/* coverity[check_return] */
-				__xdp_rxq_info_reg(&ring->xdp_rxq,
-						   ring->netdev,
-						   ring->q_index,
-						   ring->q_vector->napi.napi_id,
-						   ring->vsi->rx_buf_len);
+			if (!xdp_rxq_info_is_reg(&ring->xdp_rxq)) {
+				err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+							 ring->q_index,
+							 ring->q_vector->napi.napi_id,
+							 ring->rx_buf_len);
+				if (err)
+					return err;
+			}
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
+	if (rxq->mem.type == MEM_TYPE_XSK_BUFF_POOL)
+		xsk_buff_get_tail(xdp)->data_end += offset;
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
-	int ret;
-	if (ring->vsi->type == I40E_VSI_MAIN)
-		xdp_rxq_info_unreg_mem_model(&ring->xdp_rxq);
+	ring->rx_buf_len = vsi->rx_buf_len;
+
+	/* XDP RX-queue info only needed for RX rings exposed to XDP */
+	if (ring->vsi->type != I40E_VSI_MAIN)
+		goto skip;
+
+	if (!xdp_rxq_info_is_reg(&ring->xdp_rxq)) {
+		err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+					 ring->queue_index,
+					 ring->q_vector->napi.napi_id,
+					 ring->rx_buf_len);
+		if (err)
+			return err;
+	}
-		ring->rx_buf_len =
-		  xsk_pool_get_rx_frame_size(ring->xsk_pool);
-		ret = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
+		ring->rx_buf_len = xsk_pool_get_rx_frame_size(ring->xsk_pool);
+		err = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
-		if (ret)
-			return ret;
+		if (err)
+			return err;
-		ring->rx_buf_len = vsi->rx_buf_len;
-		if (ring->vsi->type == I40E_VSI_MAIN) {
-			ret = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
-							 MEM_TYPE_PAGE_SHARED,
-							 NULL);
-			if (ret)
-				return ret;
-		}
+		err = xdp_rxq_info_reg_mem_model(&ring->xdp_rxq,
+						 MEM_TYPE_PAGE_SHARED,
+						 NULL);
+		if (err)
+			return err;
+skip:
```

### File: `drivers/net/ethernet/intel/i40e/i40e_txrx.c`

**Changed lines:**
```diff
-	int err;
-	/* XDP RX-queue info only needed for RX rings exposed to XDP */
-	if (rx_ring->vsi->type == I40E_VSI_MAIN) {
-		err = xdp_rxq_info_reg(&rx_ring->xdp_rxq, rx_ring->netdev,
-				       rx_ring->queue_index, rx_ring->q_vector->napi.napi_id);
-		if (err < 0)
-			return err;
-	}
-
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
+		xdp_rxq_info_unreg(&ring->xdp_rxq);
+		err = __xdp_rxq_info_reg(&ring->xdp_rxq, ring->netdev,
+					 ring->queue_index,
+					 ring->q_vector->napi.napi_id,
+					 ring->rx_buf_len);
+		if (err)
+			return err;
```

### File: `drivers/net/fjes/fjes_hw.c`

**Changed lines:**
```diff
-	if (!(hw->hw_info.req_buf))
-		return -ENOMEM;
+	if (!(hw->hw_info.req_buf)) {
+		result = -ENOMEM;
+		goto free_ep_info;
+	}
-	if (!(hw->hw_info.res_buf))
-		return -ENOMEM;
+	if (!(hw->hw_info.res_buf)) {
+		result = -ENOMEM;
+		goto free_req_buf;
+	}
-		return result;
+		goto free_res_buf;
-				return result;
+				goto free_epbuf;
-				return result;
+				goto free_epbuf;
+
+free_epbuf:
+	for (epidx = 0; epidx < hw->max_epid ; epidx++) {
+		if (epidx == hw->my_epid)
+			continue;
+		fjes_hw_free_epbuf(&hw->ep_shm_info[epidx].tx);
+		fjes_hw_free_epbuf(&hw->ep_shm_info[epidx].rx);
+	}
+	fjes_hw_free_shared_status_region(hw);
+free_res_buf:
+	kfree(hw->hw_info.res_buf);
+	hw->hw_info.res_buf = NULL;
+free_req_buf:
+	kfree(hw->hw_info.req_buf);
+	hw->hw_info.req_buf = NULL;
+free_ep_info:
+	kfree(hw->ep_shm_info);
+	hw->ep_shm_info = NULL;
+	return result;
```

### File: `tools/testing/selftests/drivers/net/bonding/bond_options.sh`

**Changed lines:**
```diff
-		prio_test "mode active-backup arp_interval 100 arp_ip_target ${g_ip4} primary eth1 primary_reselect $primary_reselect"
+		prio_test "mode $mode arp_interval 100 arp_ip_target ${g_ip4} primary eth1 primary_reselect $primary_reselect"
-		prio_test "mode active-backup arp_interval 100 ns_ip6_target ${g_ip6} primary eth1 primary_reselect $primary_reselect"
+		prio_test "mode $mode arp_interval 100 ns_ip6_target ${g_ip6} primary eth1 primary_reselect $primary_reselect"
-		prio_arp $mode
-		prio_ns $mode
+	prio_arp "active-backup"
+	prio_ns "active-backup"
```

### File: `drivers/net/ethernet/freescale/fec_main.c`

**Changed lines:**
```diff
+			netif_stop_queue(ndev);
+			netif_stop_queue(ndev);
```

### File: `drivers/net/ethernet/engleder/tsnep_main.c`

**Changed lines:**
```diff
-					 length, false);
+					 length - ETH_FCS_LEN, false);
-		xsk_buff_set_size(entry->xdp, length);
+		xsk_buff_set_size(entry->xdp, length - ETH_FCS_LEN);
```

### File: `drivers/net/ethernet/engleder/tsnep_main.c`

**Changed lines:**
```diff
+
+	/* set need wakeup flag immediately if ring is not filled completely,
+	 * first polling would be too late as need wakeup signalisation would
+	 * be delayed for an indefinite time
+	 */
+	if (xsk_uses_need_wakeup(rx->xsk_pool)) {
+		int desc_available = tsnep_rx_desc_available(rx);
+
+		if (desc_available)
+			xsk_set_rx_need_wakeup(rx->xsk_pool);
+		else
+			xsk_clear_rx_need_wakeup(rx->xsk_pool);
+	}
```
