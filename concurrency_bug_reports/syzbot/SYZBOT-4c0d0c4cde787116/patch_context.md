# Patch Context: SYZBOT-4c0d0c4cde787116

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8c245fe7dde3bf776253550fc914a36293db4ff3

### Commit Message
```
[PATCH 01/48] ieee802154: Fix build error

If REGMAP_SPI is m and IEEE802154_MCR20A is y,

	mcr20a.c:(.text+0x3ed6c5b): undefined reference to `__devm_regmap_init_spi'
	ld: mcr20a.c:(.text+0x3ed6cb5): undefined reference to `__devm_regmap_init_spi'

Select REGMAP_SPI for IEEE802154_MCR20A to fix it.

Fixes: 8c6ad9cc5157 ("ieee802154: Add NXP MCR20A IEEE 802.15.4 transceiver driver")
Signed-off-by: Jinjie Ruan <ruanjinjie@huawei.com>
Link: https://lore.kernel.org/20240909131740.1296608-1-ruanjinjie@huawei.com
Signed-off-by: Stefan Schmidt <stefan@datenfreihafen.org>
---
 drivers/net/ieee802154/Kconfig | 1 +
 1 file changed, 1 insertion(+)
```

### File: `drivers/net/ieee802154/Kconfig`

**Changed lines:**
```diff
+	select REGMAP_SPI
```

### File: `drivers/net/ethernet/microchip/sparx5/sparx5_packet.c`

**Changed lines:**
```diff
+	/*
+	 * Bit 270-271 are occasionally unexpectedly set by the hardware,
+	 * clear bits before extracting timestamp
+	 */
-		((u64)xtr_hdr[2] << 24) |
+		((u64)(xtr_hdr[2] & GENMASK(5, 0)) << 24) |
```

### File: `net/mac802154/scan.c`

**Changed lines:**
```diff
+	enum nl802154_scan_types scan_req_type;
+	scan_req_type = scan_req->type;
-	if (scan_req->type == NL802154_SCAN_ACTIVE) {
+	if (scan_req_type == NL802154_SCAN_ACTIVE) {
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tx.c`

**Changed lines:**
```diff
-	mlx5e_dma_unmap_wqe_err(sq, 1);
- mlx5_vsc_gw_read_block_fast() was called with length = 1310716.
- mlx5_vsc_gw_read_fast() reads 4 bytes at a time. It was not used to
- On average mlx5_vsc_gw_read_fast() took 35284.4ns.
- In total mlx5_vsc_wait_on_flag() called vsc_read() 54707 times.
- Total time to read crdump was 35284.4ns * 53813 ~= 1.898s.
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/lib/pci_vsc.c`

**Changed lines:**
```diff
+/* Reading VSC registers can take relatively long time.
+ * Yield the cpu every 128 registers read.
+ */
+#define VSC_GW_READ_BLOCK_COUNT 128
+
+	unsigned int count = 0;
+		if (++count == VSC_GW_READ_BLOCK_COUNT) {
+			cond_resched();
+			count = 0;
+		}
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/tir.c`

**Changed lines:**
```diff
+	if (!builder)
+		return NULL;
+
```

### File: `include/linux/mlx5/mlx5_ifc.h`

**Changed lines:**
```diff
-	u8	   reserved_at_260[0x120];
+	u8	   reserved_at_260[0x20];
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/hws/mlx5hws_send.c`

**Changed lines:**
```diff
+static void hws_send_ring_destroy_sq(struct mlx5_core_dev *mdev,
+				     struct mlx5hws_send_ring_sq *sq)
+{
+	mlx5_core_destroy_sq(mdev, sq->sqn);
+}
+
-		hws_send_ring_close_sq(sq);
+		hws_send_ring_destroy_sq(mdev, sq);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/hws/mlx5hws_bwc_complex.c`

**Changed lines:**
```diff
-		if (ret == E2BIG) {
+		if (ret == -E2BIG) {
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/hws/mlx5hws_definer.c`

**Changed lines:**
```diff
-	return E2BIG;
+	return -E2BIG;
-		if (ret == E2BIG)
+		if (ret == -E2BIG)
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/hws/mlx5hws_matcher.c`

**Changed lines:**
```diff
-			if (ret == E2BIG)
+			if (ret == -E2BIG)
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en.h`

**Changed lines:**
```diff
-	u16 hd_per_wq;
+	u32 hd_per_wq;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_accel/ipsec.c`

**Changed lines:**
```diff
-	xfrm_state_check_expire(x);
+
+	if (x->km.state != XFRM_STATE_VALID) {
+		spin_unlock_bh(&x->lock);
+		return;
+	}
+
+	xfrm_state_check_expire(x);
```

### File: `include/uapi/linux/netfilter/nf_tables.h`

**Changed lines:**
```diff
- * @NFTA_FLOWTABLE_HOOK: netfilter hook configuration(NLA_U32)
+ * @NFTA_FLOWTABLE_HOOK: netfilter hook configuration (NLA_NESTED)
```

### File: `drivers/net/ieee802154/mcr20a.c`

**Changed lines:**
```diff
-			       irq_type, dev_name(&spi->dev), lp);
+			       irq_type | IRQF_NO_AUTOEN, dev_name(&spi->dev), lp);
-	/* disable_irq by default and wait for starting hardware */
-	disable_irq(spi->irq);
-
```

### File: `drivers/net/wwan/qcom_bam_dmux.c`

**Changed lines:**
```diff
-		return ret;
+		goto err_disable_pm;
-		return ret;
+		goto err_disable_pm;
-		return ret;
+		goto err_disable_pm;
+
+err_disable_pm:
+	pm_runtime_disable(dev);
+	pm_runtime_dont_use_autosuspend(dev);
+	return ret;
```

### File: `tools/testing/selftests/net/netfilter/nft_audit.sh`

**Changed lines:**
```diff
+lsplit='s/^\(.*\) entries=\([^ ]*\) \(.*\)$/pfx="\1"\nval="\2"\nsfx="\3"/'
+summarize_logs() {
+	sum=0
+	while read line; do
+		eval $(sed "$lsplit" <<< "$line")
+		[[ $sum -gt 0 ]] && {
+			[[ "$pfx $sfx" == "$tpfx $tsfx" ]] && {
+				let "sum += val"
+				continue
+			}
+			echo "$tpfx entries=$sum $tsfx"
+		}
+		tpfx="$pfx"
+		tsfx="$sfx"
+		sum=$val
+	done
+	echo "$tpfx entries=$sum $tsfx"
+}
+
-	res=$(diff -a -u <(echo "$2") - <&3)
+	res=$(diff -a -u <(echo "$2") <(summarize_logs <&3))
-'table=t1 family=2 entries=3 op=nft_reset_rule
-table=t1 family=2 entries=3 op=nft_reset_rule
-table=t1 family=2 entries=3 op=nft_reset_rule'
+'table=t1 family=2 entries=9 op=nft_reset_rule'
-'table=t2 family=2 entries=189 op=nft_reset_rule
-table=t2 family=2 entries=188 op=nft_reset_rule
-table=t2 family=2 entries=126 op=nft_reset_rule'
+'table=t2 family=2 entries=503 op=nft_reset_rule'
-'table=t2 family=2 entries=3 op=nft_reset_rule
-table=t2 family=2 entries=3 op=nft_reset_rule
-table=t2 family=2 entries=186 op=nft_reset_rule
-table=t2 family=2 entries=188 op=nft_reset_rule
-table=t2 family=2 entries=129 op=nft_reset_rule'
+'table=t2 family=2 entries=509 op=nft_reset_rule'
-'table=t1 family=2 entries=3 op=nft_reset_rule
-table=t1 family=2 entries=3 op=nft_reset_rule
-table=t1 family=2 entries=3 op=nft_reset_rule
-table=t2 family=2 entries=3 op=nft_reset_rule
-table=t2 family=2 entries=3 op=nft_reset_rule
-table=t2 family=2 entries=180 op=nft_reset_rule
-table=t2 family=2 entries=188 op=nft_reset_rule
-table=t2 family=2 entries=135 op=nft_reset_rule'
+'table=t1 family=2 entries=9 op=nft_reset_rule
+table=t2 family=2 entries=509 op=nft_reset_rule'
-'table=t2 family=2 entries=342 op=nft_reset_obj
-table=t2 family=2 entries=158 op=nft_reset_obj'
+'table=t2 family=2 entries=500 op=nft_reset_obj'
-table=t2 family=2 entries=341 op=nft_reset_obj
-table=t2 family=2 entries=159 op=nft_reset_obj'
... (truncated)
```

### File: `net/ipv4/netfilter/nf_dup_ipv4.c`

**Changed lines:**
```diff
+	local_bh_disable();
-		return;
+		goto out;
-		return;
+		goto out;
+out:
+	local_bh_enable();
```

### File: `net/ipv6/netfilter/nf_dup_ipv6.c`

**Changed lines:**
```diff
+	local_bh_disable();
-		return;
+		goto out;
-		return;
+		goto out;
+out:
+	local_bh_enable();
```

### File: `tools/testing/selftests/net/netfilter/conntrack_dump_flush.c`

**Changed lines:**
```diff
+	return MNL_CB_OK;
```

### File: `net/bluetooth/mgmt.c`

**Changed lines:**
```diff
-	if (cmd->cmd_complete) {
-		u8 *status = data;
+	struct cmd_lookup *match = data;
+
+	/* dequeue cmd_sync entries using cmd as data as that is about to be
+	 * removed/freed.
+	 */
+	hci_cmd_sync_dequeue(match->hdev, NULL, cmd, NULL);
-		cmd->cmd_complete(cmd, *status);
+	if (cmd->cmd_complete) {
+		cmd->cmd_complete(cmd, match->mgmt_status);
-	u8 status = MGMT_STATUS_INVALID_INDEX;
+	struct cmd_lookup match = { NULL, hdev, MGMT_STATUS_INVALID_INDEX };
-	mgmt_pending_foreach(0, hdev, cmd_complete_rsp, &status);
+	mgmt_pending_foreach(0, hdev, cmd_complete_rsp, &match);
-	u8 status, zero_cod[] = { 0, 0, 0 };
+	u8 zero_cod[] = { 0, 0, 0 };
-		status = MGMT_STATUS_INVALID_INDEX;
+		match.mgmt_status = MGMT_STATUS_INVALID_INDEX;
-		status = MGMT_STATUS_NOT_POWERED;
+		match.mgmt_status = MGMT_STATUS_NOT_POWERED;
-	mgmt_pending_foreach(0, hdev, cmd_complete_rsp, &status);
+	mgmt_pending_foreach(0, hdev, cmd_complete_rsp, &match);
```

### File: `net/bluetooth/hci_core.c`

**Changed lines:**
```diff
+	if (conn && hci_dev_test_flag(hdev, HCI_MGMT))
+		mgmt_device_connected(hdev, conn, NULL, 0);
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
-	if (!ev->status && !test_bit(HCI_CONN_MGMT_CONNECTED, &conn->flags)) {
+	if (!ev->status) {
```

### File: `net/bluetooth/l2cap_core.c`

**Changed lines:**
```diff
-	struct hci_dev *hdev = conn->hcon->hdev;
-	struct hci_conn *hcon = conn->hcon;
-
-	hci_dev_lock(hdev);
-	if (hci_dev_test_flag(hdev, HCI_MGMT))
-		mgmt_device_connected(hdev, hcon, NULL, 0);
-	hci_dev_unlock(hdev);
-
```

### File: `drivers/bluetooth/btmrvl_sdio.c`

**Changed lines:**
```diff
-					       0, "bt_wake", card);
+					       IRQF_NO_AUTOEN, "bt_wake", card);
-			disable_irq(cfg->irq_bt);
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
-	/* If no side requires MITM protection; auto-accept */
+	/* If no side requires MITM protection; use JUST_CFM method */
-		/* If we're not the initiators request authorization to
-		 * proceed from user space (mgmt_user_confirm with
-		 * confirm_hint set to 1). The exception is if neither
-		 * side had MITM or if the local IO capability is
-		 * NoInputNoOutput, in which case we do auto-accept
+		/* If we're not the initiator of request authorization and the
+		 * local IO capability is not NoInputNoOutput, use JUST_WORKS
+		 * method (mgmt_user_confirm with confirm_hint set to 1).
-		    conn->io_capability != HCI_IO_NO_INPUT_OUTPUT &&
-		    (loc_mitm || rem_mitm)) {
+		    conn->io_capability != HCI_IO_NO_INPUT_OUTPUT) {
-> ...
```

### File: `net/dsa/dsa.c`

**Changed lines:**
```diff
+	LIST_HEAD(close_list);
+	dsa_switch_for_each_cpu_port(dp, ds)
+		list_add(&dp->conduit->close_list, &close_list);
+
+	dev_close_many(&close_list, true);
+
+		netif_device_detach(user_dev);
```

### File: `include/linux/netdevice.h`

**Changed lines:**
```diff
+static inline unsigned int
+netif_get_gro_max_size(const struct net_device *dev, const struct sk_buff *skb)
+{
+	/* pairs with WRITE_ONCE() in netif_set_gro(_ipv4)_max_size() */
+	return skb->protocol == htons(ETH_P_IPV6) ?
+	       READ_ONCE(dev->gro_max_size) :
+	       READ_ONCE(dev->gro_ipv4_max_size);
+}
+
```

### File: `net/core/gro.c`

**Changed lines:**
```diff
-	unsigned int gro_max_size;
-	/* pairs with WRITE_ONCE() in netif_set_gro(_ipv4)_max_size() */
-	gro_max_size = p->protocol == htons(ETH_P_IPV6) ?
-			READ_ONCE(p->dev->gro_max_size) :
-			READ_ONCE(p->dev->gro_ipv4_max_size);
-
-	if (unlikely(p->len + len >= gro_max_size || NAPI_GRO_CB(skb)->flush))
+	if (unlikely(p->len + len >= netif_get_gro_max_size(p->dev, p) ||
+		     NAPI_GRO_CB(skb)->flush))
```

### File: `include/linux/netdevice.h`

**Changed lines:**
```diff
+static inline unsigned int
+netif_get_gso_max_size(const struct net_device *dev, const struct sk_buff *skb)
+{
+	/* pairs with WRITE_ONCE() in netif_set_gso(_ipv4)_max_size() */
+	return skb->protocol == htons(ETH_P_IPV6) ?
+	       READ_ONCE(dev->gso_max_size) :
+	       READ_ONCE(dev->gso_ipv4_max_size);
+}
+
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
-	if (unlikely(skb->len >= READ_ONCE(dev->gso_max_size)))
+	if (unlikely(skb->len >= netif_get_gso_max_size(dev, skb)))
```

### File: `drivers/net/ethernet/lantiq_etop.c`

**Changed lines:**
```diff
-	len = skb->len < ETH_ZLEN ? ETH_ZLEN : skb->len;
+	if (skb_put_padto(skb, ETH_ZLEN))
+		return NETDEV_TX_OK;
+	len = skb->len;
```

### File: `drivers/net/pcs/pcs-xpcs-wx.c`

**Changed lines:**
```diff
-	txgbe_write_pma(xpcs, TXGBE_RX_EQ_ATTN_CTL, val);
+	txgbe_write_pma(xpcs, TXGBE_RX_GEN_CTL3, val);
```

### File: `drivers/net/ethernet/freescale/fec.h`

**Changed lines:**
```diff
+	struct {
+		int pps_enable;
+	} ptp_saved_state;
+
+void fec_ptp_restore_state(struct fec_enet_private *fep);
+void fec_ptp_save_state(struct fec_enet_private *fep);
```

### File: `drivers/net/ethernet/freescale/fec_main.c`

**Changed lines:**
```diff
+	fec_ptp_save_state(fep);
+
-	if (fep->bufdesc_ex)
+	if (fep->bufdesc_ex) {
+		fec_ptp_restore_state(fep);
+	}
+	fec_ptp_save_state(fep);
+
+
+		fec_ptp_start_cyclecounter(ndev);
+		fec_ptp_restore_state(fep);
```

### File: `drivers/net/ethernet/freescale/fec_ptp.c`

**Changed lines:**
```diff
+void fec_ptp_save_state(struct fec_enet_private *fep)
+{
+	unsigned long flags;
+
+	spin_lock_irqsave(&fep->tmreg_lock, flags);
+
+	fep->ptp_saved_state.pps_enable = fep->pps_enable;
+
+	spin_unlock_irqrestore(&fep->tmreg_lock, flags);
+}
+
+/* Restore PTP functionality after a reset */
+void fec_ptp_restore_state(struct fec_enet_private *fep)
+{
+	unsigned long flags;
+
+	spin_lock_irqsave(&fep->tmreg_lock, flags);
+
+	/* Reset turned it off, so adjust our status flag */
+	fep->pps_enable = 0;
+
+	spin_unlock_irqrestore(&fep->tmreg_lock, flags);
+
+	/* Restart PPS if needed */
+	if (fep->ptp_saved_state.pps_enable) {
+		/* Re-enable PPS */
+		fec_ptp_enable_pps(fep, 1);
+	}
+}
+
```

### File: `drivers/net/ethernet/freescale/fec.h`

**Changed lines:**
```diff
+		u64 ns_sys, ns_phc;
+		u32 at_corr;
+		u8 at_inc_corr;
```

### File: `drivers/net/ethernet/freescale/fec_ptp.c`

**Changed lines:**
```diff
+	u32 atime_inc_corr;
+	fep->ptp_saved_state.ns_phc = timecounter_read(&fep->tc);
+	fep->ptp_saved_state.ns_sys = ktime_get_ns();
+
+	fep->ptp_saved_state.at_corr = readl(fep->hwp + FEC_ATIME_CORR);
+	atime_inc_corr = readl(fep->hwp + FEC_ATIME_INC) & FEC_T_INC_CORR_MASK;
+	fep->ptp_saved_state.at_inc_corr = (u8)(atime_inc_corr >> FEC_T_INC_CORR_OFFSET);
+
+	u32 atime_inc = readl(fep->hwp + FEC_ATIME_INC) & FEC_T_INC_MASK;
+	u32 counter;
+	u64 ns;
+	writel(fep->ptp_saved_state.at_corr, fep->hwp + FEC_ATIME_CORR);
+	atime_inc |= ((u32)fep->ptp_saved_state.at_inc_corr) << FEC_T_INC_CORR_OFFSET;
+	writel(atime_inc, fep->hwp + FEC_ATIME_INC);
+
+	ns = ktime_get_ns() - fep->ptp_saved_state.ns_sys + fep->ptp_saved_state.ns_phc;
+	counter = ns & fep->cc.mask;
+	writel(counter, fep->hwp + FEC_ATIME);
+	timecounter_init(&fep->tc, &fep->cc, ns);
+
```

### File: `drivers/net/ethernet/microchip/fdma/Kconfig`

**Changed lines:**
```diff
-	bool "FDMA API"
+	bool "FDMA API" if COMPILE_TEST
```

### File: `drivers/net/ethernet/ti/cpsw_ale.c`

**Changed lines:**
```diff
+ * @num_fields: number of fields in the reg_fields array
+	int num_fields;
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw),
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw),
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw_nu),
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw_nu),
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw_nu),
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw_nu),
+		.num_fields = ARRAY_SIZE(ale_fields_cpsw_nu),
-	for (i = 0; i < ALE_FIELDS_MAX; i++) {
+	for (i = 0; i < ale->params.num_fields; i++) {
+	params->num_fields = ale_dev_id->num_fields;
```

### File: `drivers/net/ethernet/ti/cpsw_ale.h`

**Changed lines:**
```diff
+	int			num_fields;
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
-		} else {
+		} else if (shinfo->gso_type & SKB_GSO_UDP_L4) {
- 20 bytes of IPv4 header
- 60 bytes TCP header
- a small gso_size like 8
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
-		if (shinfo->gso_type & SKB_GSO_DODGY)
-			gso_segs = DIV_ROUND_UP(skb->len - hdr_len,
-						shinfo->gso_size);
+		if (unlikely(shinfo->gso_type & SKB_GSO_DODGY)) {
+			int payload = skb->len - hdr_len;
+			/* Malicious packet. */
+			if (payload <= 0)
+				return;
+			gso_segs = DIV_ROUND_UP(payload, shinfo->gso_size);
+		}
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwmac4_core.c`

**Changed lines:**
```diff
+#include <linux/iopoll.h>
-	int i, timeout = 10;
+	int ret;
-	for (i = 0; i < timeout; i++) {
-		val = readl(ioaddr + GMAC_VLAN_TAG);
-		if (!(val & GMAC_VLAN_TAG_CTRL_OB))
-			return 0;
-		udelay(1);
+	ret = readl_poll_timeout(ioaddr + GMAC_VLAN_TAG, val,
+				 !(val & GMAC_VLAN_TAG_CTRL_OB),
+				 1000, 500000);
+	if (ret) {
+		netdev_err(dev, "Timeout accessing MAC_VLAN_Tag_Filter\n");
+		return -EBUSY;
-	netdev_err(dev, "Timeout accessing MAC_VLAN_Tag_Filter\n");
-
-	return -EBUSY;
+	return 0;
```

### File: `net/ipv4/ip_gre.c`

**Changed lines:**
```diff
-		tnl_params = (const struct iphdr *)skb->data;
-
-		if (!pskb_network_may_pull(skb, pull_len))
+		if (!pskb_may_pull(skb, pull_len))
+		tnl_params = (const struct iphdr *)skb->data;
+
- consist of two or more segments
- the head_skb holds the protocol headers plus first gso_size
- one or more frag_list skbs hold exactly one segment
- all but the last must be gso_size
```

### File: `net/ipv4/tcp_offload.c`

**Changed lines:**
```diff
-	if (skb_shinfo(skb)->gso_type & SKB_GSO_FRAGLIST)
-		return __tcp4_gso_segment_list(skb, features);
+	if (skb_shinfo(skb)->gso_type & SKB_GSO_FRAGLIST) {
+		struct tcphdr *th = tcp_hdr(skb);
+
+		if (skb_pagelen(skb) - th->doff * 4 == skb_shinfo(skb)->gso_size)
+			return __tcp4_gso_segment_list(skb, features);
+
+		skb->ip_summed = CHECKSUM_NONE;
+	}
```

### File: `net/ipv6/tcpv6_offload.c`

**Changed lines:**
```diff
-	if (skb_shinfo(skb)->gso_type & SKB_GSO_FRAGLIST)
-		return __tcp6_gso_segment_list(skb, features);
+	if (skb_shinfo(skb)->gso_type & SKB_GSO_FRAGLIST) {
+		struct tcphdr *th = tcp_hdr(skb);
+
+		if (skb_pagelen(skb) - th->doff * 4 == skb_shinfo(skb)->gso_size)
+			return __tcp6_gso_segment_list(skb, features);
+
+		skb->ip_summed = CHECKSUM_NONE;
+	}
```

### File: `include/linux/virtio_net.h`

**Changed lines:**
```diff
+		if (skb_transport_offset(skb) < nh_min_len)
+			return -EINVAL;
-		nh_min_len = max_t(u32, nh_min_len, skb_transport_offset(skb));
+		nh_min_len = skb_transport_offset(skb);
```

### File: `tools/testing/selftests/net/rds/Makefile`

**Changed lines:**
```diff
-	include.sh \
+TEST_FILES := include.sh
+
```

### File: `tools/testing/selftests/net/rds/test.py`

### File: `drivers/net/ppp/ppp_generic.c`

**Changed lines:**
```diff
-	spin_lock(&pchb->downl);
+	spin_lock_bh(&pchb->downl);
-	spin_unlock(&pchb->downl);
+	spin_unlock_bh(&pchb->downl);
```

### File: `drivers/net/phy/realtek.c`

**Changed lines:**
```diff
+	if (index >= RTL8211F_LED_COUNT)
+		return -EINVAL;
+
```

### File: `drivers/net/ethernet/ti/am65-cpsw-nuss.c`

**Changed lines:**
```diff
-	for (i = 0; i < common->rx_ch_num_flows; i--)
+	for (i = 0; i < common->rx_ch_num_flows; i++)
```

### File: `drivers/net/vrf.c`

**Changed lines:**
```diff
+		rcu_read_lock_bh();
+		rcu_read_unlock_bh();
```

### File: `net/bridge/br_mdb.c`

**Changed lines:**
```diff
-	if (!mp) {
+	if (!mp || (!mp->ports && !mp->host_joined)) {
- consist of two or more segments
- the head_skb holds the protocol headers plus first gso_size
- one or more frag_list skbs hold exactly one segment
- all but the last must be gso_size
```

### File: `net/ipv4/udp_offload.c`

**Changed lines:**
```diff
-	if (skb_shinfo(gso_skb)->gso_type & SKB_GSO_FRAGLIST)
-		return __udp_gso_segment_list(gso_skb, features, is_ipv6);
+	if (skb_shinfo(gso_skb)->gso_type & SKB_GSO_FRAGLIST) {
+		 /* Detect modified geometry and pass those to skb_segment. */
+		if (skb_pagelen(gso_skb) - sizeof(*uh) == skb_shinfo(gso_skb)->gso_size)
+			return __udp_gso_segment_list(gso_skb, features, is_ipv6);
+
+		 /* Setup csum, as fraglist skips this in udp4_gro_receive. */
+		gso_skb->csum_start = skb_transport_header(gso_skb) - gso_skb->head;
+		gso_skb->csum_offset = offsetof(struct udphdr, check);
+		gso_skb->ip_summed = CHECKSUM_PARTIAL;
+
+		uh = udp_hdr(gso_skb);
+		if (is_ipv6)
+			uh->check = ~udp_v6_check(gso_skb->len,
+						  &ipv6_hdr(gso_skb)->saddr,
+						  &ipv6_hdr(gso_skb)->daddr, 0);
+		else
+			uh->check = ~udp_v4_check(gso_skb->len,
+						  ip_hdr(gso_skb)->saddr,
+						  ip_hdr(gso_skb)->daddr, 0);
+	}
```

### File: `drivers/net/phy/qt2025.rs`

**Changed lines:**
```diff
-    DeviceId, Driver,
+    Driver,
-        DeviceId::new_with_driver::<PhyQT2025>(),
+        phy::DeviceId::new_with_driver::<PhyQT2025>(),
```

### File: `net/ncsi/ncsi-manage.c`

**Changed lines:**
```diff
+	disable_work_sync(&ndp->work);
+
```

### File: `Documentation/networking/napi.rst`

**Changed lines:**
```diff
-mask interrupts). Note that PREEMPT_RT forces all interrupts
-to be threaded so the interrupt may need to be marked ``IRQF_NO_THREAD``
-to avoid issues on real-time kernel configurations.
+mask interrupts). napi_schedule_irqoff() will fall back to napi_schedule() if
+IRQs are threaded (such as if ``PREEMPT_RT`` is enabled).
```

### File: `Documentation/devicetree/bindings/net/xlnx,axi-ethernet.yaml`

**Changed lines:**
```diff
+    minItems: 1
-        reg = <0x00 0x40000000 0x00 0x40000>;
+        reg = <0x40000000 0x40000>;
```

### File: `net/sctp/socket.c`

**Changed lines:**
```diff
-		if (sctp_autobind(sk))
+		if (sctp_autobind(sk)) {
+			inet_sk_set_state(sk, SCTP_SS_CLOSED);
+		}
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4d145e3f830ba2c2745b42bfba5c2f8fcb8d078a

### Commit Message
```
[PATCH 1/8] i2c: rcar: bring hardware to known state when probing

When probing, the hardware is not brought into a known state. This may
be a problem when a hypervisor restarts Linux without resetting the
hardware, leaving an old state running. Make sure the hardware gets
initialized, especially interrupts should be cleared and disabled.

Reported-by: Dirk Behme <dirk.behme@de.bosch.com>
Reported-by: Geert Uytterhoeven <geert+renesas@glider.be>
Closes: https://lore.kernel.org/r/20240702045535.2000393-1-dirk.behme@de.bosch.com
Fixes: 6ccbe607132b ("i2c: add Renesas R-Car I2C driver")
Signed-off-by: Wolfram Sang <wsa+renesas@sang-engineering.com>
Signed-off-by: Andi Shyti <andi.shyti@kernel.org>
---
 drivers/i2c/busses/i2c-rcar.c | 17 ++++++++++++-----
 1 file changed, 12 insertions(+), 5 deletions(-)
```

### File: `drivers/i2c/busses/i2c-rcar.c`

**Changed lines:**
```diff
+static void rcar_i2c_reset_slave(struct rcar_i2c_priv *priv)
+{
+	rcar_i2c_write(priv, ICSIER, 0);
+	rcar_i2c_write(priv, ICSSR, 0);
+	rcar_i2c_write(priv, ICSCR, SDBS);
+	rcar_i2c_write(priv, ICSAR, 0); /* Gen2: must be 0 if not using slave */
+}
+
-	rcar_i2c_write(priv, ICSIER, 0);
-	rcar_i2c_write(priv, ICSSR, 0);
+	rcar_i2c_reset_slave(priv);
-	rcar_i2c_write(priv, ICSCR, SDBS);
-	rcar_i2c_write(priv, ICSAR, 0); /* Gen2: must be 0 if not using slave */
-	rcar_i2c_write(priv, ICSAR, 0); /* Gen2: must be 0 if not using slave */
+	/* Bring hardware to known state */
+	rcar_i2c_init(priv);
+	rcar_i2c_reset_slave(priv);
```

### File: `drivers/i2c/busses/i2c-rcar.c`

**Changed lines:**
```diff
-		priv->flags &= ~ID_P_NO_RXDMA;
+		priv->flags &= ~ID_P_NO_RXDMA;
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-ALTERA I2C CONTROLLER DRIVER
-M:	Thor Thayer <thor.thayer@linux.intel.com>
-S:	Maintained
-F:	Documentation/devicetree/bindings/i2c/i2c-altera.txt
-F:	drivers/i2c/busses/i2c-altera.c
-
-ALTERA SYSTEM MANAGER DRIVER
-M:	Thor Thayer <thor.thayer@linux.intel.com>
-S:	Maintained
-F:	drivers/mfd/altera-sysmgr.c
-F:	include/linux/mfd/altera-sysmgr.h
-
-ALTERA SYSTEM RESOURCE DRIVER FOR ARRIA10 DEVKIT
-M:	Thor Thayer <thor.thayer@linux.intel.com>
-S:	Maintained
-F:	drivers/gpio/gpio-altera-a10sr.c
-F:	drivers/mfd/altera-a10sr.c
-F:	drivers/reset/reset-a10sr.c
-F:	include/dt-bindings/reset/altr,rst-mgr-a10sr.h
-F:	include/linux/mfd/altera-a10sr.h
-
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Conghui Chen <conghui.chen@intel.com>
+R:	"Chen, Jian Jun" <jian.jun.chen@intel.com>
```

### File: `drivers/i2c/Kconfig`

**Changed lines:**
```diff
-	tristate "I2C eeprom testunit driver"
+	tristate "I2C testunit driver"
```

### File: `drivers/i2c/i2c-core-base.c`

**Changed lines:**
```diff
+	{ "smbus_host_notify", 0 },
```

### File: `drivers/i2c/busses/i2c-rcar.c`

**Changed lines:**
```diff
+	/* Don't reset if a slave instance is currently running */
+	if (priv->slave)
+		return -EISCONN;
+
+	/* R-Car Gen3+ needs a reset before every transfer */
+
+		/* hard reset disturbs HostNotify local target, so disable it */
+		priv->flags &= ~ID_P_HOST_NOTIFY;
```

### File: `drivers/i2c/i2c-slave-testunit.c`

**Changed lines:**
```diff
+
+		/*
+		 * Reset reg_idx to avoid that work gets queued again in case of
+		 * STOP after a following read message. But do not clear TU regs
+		 * here because we still need them in the workqueue!
+		 */
+		tu->reg_idx = 0;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6

### Commit Message
```
[PATCH 01/17] sched_ext: Build fix for !CONFIG_SMP

move_remote_task_to_local_dsq() is only defined on SMP configs but
scx_disaptch_from_dsq() was calling move_remote_task_to_local_dsq() on UP
configs too causing build failures. Add a dummy
move_remote_task_to_local_dsq() which triggers a warning.

Signed-off-by: Tejun Heo <tj@kernel.org>
Fixes: 4c30f5ce4f7a ("sched_ext: Implement scx_bpf_dispatch[_vtime]_from_dsq()")
Reported-by: kernel test robot <lkp@intel.com>
Closes: https://lore.kernel.org/oe-kbuild-all/202409241108.jaocHiDJ-lkp@intel.com/
---
 kernel/sched/ext.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+static inline void move_remote_task_to_local_dsq(struct task_struct *p, u64 enq_flags, struct rq *src_rq, struct rq *dst_rq) { WARN_ON_ONCE(1); }
```

### File: `tools/sched_ext/include/scx/compat.bpf.h`

**Changed lines:**
```diff
+/* v6.12: 819513666966 ("sched_ext: Add cgroup support") */
+#define __COMPAT_scx_bpf_task_cgroup(p)						\
+	(bpf_ksym_exists(scx_bpf_task_cgroup) ?					\
+	 scx_bpf_task_cgroup((p)) : NULL)
+
+/* v6.12: 4c30f5ce4f7a ("sched_ext: Implement scx_bpf_dispatch[_vtime]_from_dsq()") */
+#define __COMPAT_scx_bpf_dispatch_from_dsq_set_slice(it, slice)			\
+	(bpf_ksym_exists(scx_bpf_dispatch_from_dsq_set_slice) ?			\
+	 scx_bpf_dispatch_from_dsq_set_slice((it), (slice)) : (void)0)
+#define __COMPAT_scx_bpf_dispatch_from_dsq_set_vtime(it, vtime)			\
+	(bpf_ksym_exists(scx_bpf_dispatch_from_dsq_set_vtime) ?			\
+	 scx_bpf_dispatch_from_dsq_set_vtime((it), (vtime)) : (void)0)
+#define __COMPAT_scx_bpf_dispatch_from_dsq(it, p, dsq_id, enq_flags)		\
+	(bpf_ksym_exists(scx_bpf_dispatch_from_dsq) ?				\
+	 scx_bpf_dispatch_from_dsq((it), (p), (dsq_id), (enq_flags)) : false)
+#define __COMPAT_scx_bpf_dispatch_vtime_from_dsq(it, p, dsq_id, enq_flags)	\
+	(bpf_ksym_exists(scx_bpf_dispatch_vtime_from_dsq) ?			\
+	 scx_bpf_dispatch_vtime_from_dsq((it), (p), (dsq_id), (enq_flags)) : false)
+
```

### File: `tools/sched_ext/scx_flatcg.bpf.c`

**Changed lines:**
```diff
-	cgrp = scx_bpf_task_cgroup(p);
+	cgrp = __COMPAT_scx_bpf_task_cgroup(p);
-	cgrp = scx_bpf_task_cgroup(p);
+	cgrp = __COMPAT_scx_bpf_task_cgroup(p);
-	cgrp = scx_bpf_task_cgroup(p);
+	cgrp = __COMPAT_scx_bpf_task_cgroup(p);
-	cgrp = scx_bpf_task_cgroup(p);
+	cgrp = __COMPAT_scx_bpf_task_cgroup(p);
-	cgrp = scx_bpf_task_cgroup(p);
+	cgrp = __COMPAT_scx_bpf_task_cgroup(p);
```

### File: `tools/sched_ext/scx_qmap.bpf.c`

**Changed lines:**
```diff
-			scx_bpf_dispatch_from_dsq_set_slice(
+			__COMPAT_scx_bpf_dispatch_from_dsq_set_slice(
-			scx_bpf_dispatch_from_dsq_set_vtime(
+			__COMPAT_scx_bpf_dispatch_from_dsq_set_vtime(
-			scx_bpf_dispatch_vtime_from_dsq(
+			__COMPAT_scx_bpf_dispatch_vtime_from_dsq(
-		if (scx_bpf_dispatch_from_dsq(BPF_FOR_EACH_ITER, p,
-					      SCX_DSQ_LOCAL_ON | cpu,
-					      SCX_ENQ_PREEMPT)) {
+		if (__COMPAT_scx_bpf_dispatch_from_dsq(BPF_FOR_EACH_ITER, p,
+						       SCX_DSQ_LOCAL_ON | cpu,
+						       SCX_ENQ_PREEMPT)) {
- LSP macros to help language servers.
- bpf_cpumask_weight() declaration and cast_mask() helper.
- Cosmetic updates to scx_flatcg.bpf.c.
```

### File: `tools/sched_ext/include/scx/common.bpf.h`

**Changed lines:**
```diff
+#ifdef LSP
+#define __bpf__
+#include "../vmlinux/vmlinux.h"
+#else
+#endif
+
+u32 bpf_cpumask_weight(const struct cpumask *cpumask) __ksym;
+
+/*
+ * Access a cpumask in read-only mode (typically to check bits).
+ */
+const struct cpumask *cast_mask(struct bpf_cpumask *mask)
+{
+	return (const struct cpumask *)mask;
+}
```

### File: `tools/sched_ext/include/scx/user_exit_info.h`

**Changed lines:**
```diff
+#ifdef LSP
+#include "../vmlinux/vmlinux.h"
+#else
+#endif
```

### File: `tools/sched_ext/scx_flatcg.bpf.c`

**Changed lines:**
```diff
-			 * We can be oppotunistic here and not grab the
+			 * We can be opportunistic here and not grab the
-	delta = cgc->cvtime_delta;
-	__sync_fetch_and_sub(&cgc->cvtime_delta, delta);
+	delta = __sync_fetch_and_sub(&cgc->cvtime_delta, cgc->cvtime_delta);
```

### File: `tools/sched_ext/scx_flatcg.bpf.c`

**Changed lines:**
```diff
-#define CGROUP_MAX_RETRIES 1024
+enum {
+	FALLBACK_DSQ		= 0,
+	CGROUP_MAX_RETRIES	= 1024,
+};
-			scx_bpf_dispatch(p, SCX_DSQ_GLOBAL, SCX_SLICE_DFL, enq_flags);
+			scx_bpf_dispatch(p, FALLBACK_DSQ, SCX_SLICE_DFL, enq_flags);
-	if (scx_bpf_consume(SCX_DSQ_GLOBAL)) {
+	if (scx_bpf_consume(FALLBACK_DSQ)) {
-	 * Technically incorrect as cgroup ID is full 64bit while dq ID is
+	 * Technically incorrect as cgroup ID is full 64bit while dsq ID is
+s32 BPF_STRUCT_OPS_SLEEPABLE(fcg_init)
+{
+	return scx_bpf_create_dsq(FALLBACK_DSQ, -1);
+}
+
+	       .init			= (void *)fcg_init,
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
-static struct scx_dispatch_q *find_non_local_dsq(u64 dsq_id)
-{
-	lockdep_assert(rcu_read_lock_any_held());
-
-	if (dsq_id == SCX_DSQ_GLOBAL)
-		return &scx_dsq_global;
-	else
-		return find_user_dsq(dsq_id);
-}
-
-	dsq = find_non_local_dsq(dsq_id);
+	if (dsq_id == SCX_DSQ_GLOBAL)
+		dsq = &scx_dsq_global;
+	else
+		dsq = find_user_dsq(dsq_id);
+
-	dsq = find_non_local_dsq(dsq_id);
+	dsq = find_user_dsq(dsq_id);
-		dsq = find_non_local_dsq(dsq_id);
+		dsq = find_user_dsq(dsq_id);
-	kit->dsq = find_non_local_dsq(dsq_id);
+	kit->dsq = find_user_dsq(dsq_id);
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+static struct scx_dispatch_q *find_user_dsq(u64 dsq_id)
+{
+	return rhashtable_lookup_fast(&dsq_hash, &dsq_id, dsq_hash_params);
+}
+
-static struct scx_dispatch_q *find_user_dsq(u64 dsq_id)
-{
-	return rhashtable_lookup_fast(&dsq_hash, &dsq_id, dsq_hash_params);
-}
-
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
-/* dispatch queues */
-static struct scx_dispatch_q __cacheline_aligned_in_smp scx_dsq_global;
+/*
+ * Dispatch queues.
+ *
+ * The global DSQ (%SCX_DSQ_GLOBAL) is split per-node for scalability. This is
+ * to avoid live-locking in bypass mode where all tasks are dispatched to
+ * %SCX_DSQ_GLOBAL and all CPUs consume from it. If per-node split isn't
+ * sufficient, it can be further split.
+ */
+static struct scx_dispatch_q **global_dsqs;
+static struct scx_dispatch_q *find_global_dsq(struct task_struct *p)
+{
+	return global_dsqs[cpu_to_node(task_cpu(p))];
+}
+
-			dsq = &scx_dsq_global;
+			dsq = find_global_dsq(p);
-			return &scx_dsq_global;
+			return find_global_dsq(p);
-		dsq = &scx_dsq_global;
+		dsq = find_global_dsq(p);
-		return &scx_dsq_global;
+		return find_global_dsq(p);
-	dispatch_enqueue(&scx_dsq_global, p, enq_flags);
+	dispatch_enqueue(find_global_dsq(p), p, enq_flags);
+static bool consume_global_dsq(struct rq *rq)
+{
+	int node = cpu_to_node(cpu_of(rq));
+
+	return consume_dispatch_q(rq, global_dsqs[node]);
+}
+
-		dispatch_enqueue(&scx_dsq_global, p, enq_flags | SCX_ENQ_CLEAR_OPSS);
+		dispatch_enqueue(find_global_dsq(p), p,
+				 enq_flags | SCX_ENQ_CLEAR_OPSS);
-	if (consume_dispatch_q(rq, &scx_dsq_global))
+	if (consume_global_dsq(rq))
-		if (consume_dispatch_q(rq, &scx_dsq_global))
+		if (consume_global_dsq(rq))
-	int i, cpu, ret;
+	int i, cpu, node, ret;
+	if (!global_dsqs) {
+		struct scx_dispatch_q **dsqs;
+
+		dsqs = kcalloc(nr_node_ids, sizeof(dsqs[0]), GFP_KERNEL);
+		if (!dsqs) {
+			ret = -ENOMEM;
+			goto err_unlock;
+		}
... (truncated)
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+	SCX_SLICE_BYPASS		= SCX_SLICE_DFL / 4,
+	bool bypassing = scx_rq_bypassing(rq);
-	if (scx_rq_bypassing(rq))
+	if (bypassing)
-	p->scx.slice = SCX_SLICE_DFL;
+	p->scx.slice = bypassing ? SCX_SLICE_BYPASS : SCX_SLICE_DFL;
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+	check_hotplug_seq(ops);
-	check_hotplug_seq(ops);
-
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
-	SCX_OPS_PREPPING,
-	[SCX_OPS_PREPPING]	= "prepping",
-	 * Set scx_ops, transition to PREPPING and clear exit info to arm the
+	 * Set scx_ops, transition to ENABLING and clear exit info to arm the
-	WARN_ON_ONCE(scx_ops_set_enable_state(SCX_OPS_PREPPING) !=
+	WARN_ON_ONCE(scx_ops_set_enable_state(SCX_OPS_ENABLING) !=
-	/*
-	 * From here on, the disable path must assume that tasks have ops
-	 * enabled and need to be recovered.
-	 *
-	 * Transition to ENABLING fails iff the BPF scheduler has already
-	 * triggered scx_bpf_error(). Returning an error code here would lose
-	 * the recorded error information. Exit indicating success so that the
-	 * error is notified through ops.exit() with all the details.
-	 */
-	if (!scx_ops_tryset_enable_state(SCX_OPS_ENABLING, SCX_OPS_PREPPING)) {
-		preempt_enable();
-		spin_unlock_irq(&scx_tasks_lock);
-		WARN_ON_ONCE(atomic_read(&scx_exit_kind) == SCX_EXIT_NONE);
-		ret = 0;
-		goto err_disable_unlock_all;
-	}
-
-	/* see above ENABLING transition for the explanation on exiting with 0 */
+	/*
+	 * Returning an error code here would lose the recorded error
+	 * information. Exit indicating success so that the error is notified
+	 * through ops.exit() with all the details.
+	 */
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+	/*
+	 * Once __scx_ops_enabled is set, %current can be switched to SCX
+	 * anytime. This can lead to stalls as some BPF schedulers (e.g.
+	 * userspace scheduling) may not function correctly before all tasks are
+	 * switched. Init in bypass mode to guarantee forward progress.
+	 */
+	scx_ops_bypass(true);
+
-
+	spin_unlock_irq(&scx_tasks_lock);
-	 * All tasks are prepped but are still ops-disabled. Ensure that
-	 * %current can't be scheduled out and switch everyone.
-	 * preempt_disable() is necessary because we can't guarantee that
-	 * %current won't be starved if scheduled out while switching.
+	 * All tasks are prepped but the tasks are not enabled. Switch everyone.
-	preempt_disable();
+	WRITE_ONCE(scx_switching_all, !(ops->flags & SCX_OPS_SWITCH_PARTIAL));
-	WRITE_ONCE(scx_switching_all, !(ops->flags & SCX_OPS_SWITCH_PARTIAL));
-
+	spin_lock_irq(&scx_tasks_lock);
-
-	preempt_enable();
+
+	scx_ops_bypass(false);
+	scx_ops_bypass(false);
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+		scx_set_task_state(p, SCX_TASK_READY);
+
-	 * We're fully committed and can't fail. The PREPPED -> ENABLED
+	 * We're fully committed and can't fail. The task READY -> ENABLED
-		scx_set_task_state(p, SCX_TASK_READY);
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+static bool scx_ops_init_task_enabled;
-	if (scx_enabled())
+	if (scx_ops_init_task_enabled)
-	if (scx_enabled()) {
+	if (scx_ops_init_task_enabled) {
+	scx_ops_init_task_enabled = false;
+
-	static_branch_enable_cpuslocked(&__scx_ops_enabled);
+	WARN_ON_ONCE(scx_ops_init_task_enabled);
+	scx_ops_init_task_enabled = true;
-	 * All tasks are prepped but the tasks are not enabled. Switch everyone.
+	 * All tasks are READY. It's safe to turn on scx_enabled() and switch
+	 * all eligible tasks.
+	static_branch_enable_cpuslocked(&__scx_ops_enabled);
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
+static bool scx_cgroup_enabled;
-	if (scx_ops_enable_state() == SCX_OPS_DISABLED ||
-	    cgroup_warned_missing_idle)
+	if (!scx_cgroup_enabled || cgroup_warned_missing_idle)
-	if (SCX_HAS_OP(cgroup_init)) {
-		struct scx_cgroup_init_args args = { .weight = tg->scx_weight };
+	if (scx_cgroup_enabled) {
+		if (SCX_HAS_OP(cgroup_init)) {
+			struct scx_cgroup_init_args args =
+				{ .weight = tg->scx_weight };
-		ret = SCX_CALL_OP_RET(SCX_KF_UNLOCKED, cgroup_init,
-				      tg->css.cgroup, &args);
-		if (!ret)
+			ret = SCX_CALL_OP_RET(SCX_KF_UNLOCKED, cgroup_init,
+					      tg->css.cgroup, &args);
+			if (ret)
+				ret = ops_sanitize_err("cgroup_init", ret);
+		}
+		if (ret == 0)
-		else
-			ret = ops_sanitize_err("cgroup_init", ret);
-	if (!scx_enabled())
+	if (!scx_cgroup_enabled)
-	if (!scx_enabled())
+	if (!scx_cgroup_enabled)
-	if (!scx_enabled())
+	if (!scx_cgroup_enabled)
-	if (tg->scx_weight != weight) {
+	if (scx_cgroup_enabled && tg->scx_weight != weight) {
+	WARN_ON_ONCE(!scx_cgroup_enabled);
+	scx_cgroup_enabled = false;
+
+	WARN_ON_ONCE(scx_cgroup_enabled);
+	scx_cgroup_enabled = true;
+
- As cgroup disabling no longer requires modifying a static_key which
- cgroup can now be independently disabled before tasks are moved back to
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
-	 * Avoid racing against fork and cgroup changes. See scx_ops_enable()
-	 * for explanation on the locking order.
+	 * Shut down cgroup support before tasks so that the cgroup attach path
+	 * doesn't race against scx_ops_exit_task().
-	percpu_down_write(&scx_fork_rwsem);
-	cpus_read_lock();
+	scx_cgroup_exit();
+	scx_cgroup_unlock();
-	scx_ops_init_task_enabled = false;
-
-	spin_lock_irq(&scx_tasks_lock);
-	scx_task_iter_init(&sti);
+	percpu_down_write(&scx_fork_rwsem);
+
+	scx_ops_init_task_enabled = false;
+
+	spin_lock_irq(&scx_tasks_lock);
+	scx_task_iter_init(&sti);
+	percpu_up_write(&scx_fork_rwsem);
-	static_branch_disable_cpuslocked(&__scx_ops_enabled);
+	static_branch_disable(&__scx_ops_enabled);
-		static_branch_disable_cpuslocked(&scx_has_op[i]);
-	static_branch_disable_cpuslocked(&scx_ops_enq_last);
-	static_branch_disable_cpuslocked(&scx_ops_enq_exiting);
-	static_branch_disable_cpuslocked(&scx_ops_cpu_preempt);
-	static_branch_disable_cpuslocked(&scx_builtin_idle_enabled);
+		static_branch_disable(&scx_has_op[i]);
+	static_branch_disable(&scx_ops_enq_last);
+	static_branch_disable(&scx_ops_enq_exiting);
+	static_branch_disable(&scx_ops_cpu_preempt);
+	static_branch_disable(&scx_builtin_idle_enabled);
-	scx_cgroup_exit();
-
-	scx_cgroup_unlock();
-	cpus_read_unlock();
-	percpu_up_write(&scx_fork_rwsem);
-
- Move the first block of static_key manipulations outside of scx_fork_rwsem
- Drop scx_cgroup_rwsem and scx_fork_rwsem between the two task iteration
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
-			goto err_disable_unlock_cpus;
+			cpus_read_unlock();
+			goto err_disable;
-	/*
-	 * Lock out forks, cgroup on/offlining and moves before opening the
-	 * floodgate so that they don't wander into the operations prematurely.
-	 *
-	 * We don't need to keep the CPUs stable but static_branch_*() requires
-	 * cpus_read_lock() and scx_cgroup_rwsem must nest inside
-	 * cpu_hotplug_lock because of the following dependency chain:
-	 *
-	 *   cpu_hotplug_lock --> cgroup_threadgroup_rwsem --> scx_cgroup_rwsem
-	 *
-	 * So, we need to do cpus_read_lock() before scx_cgroup_lock() and use
-	 * static_branch_*_cpuslocked().
-	 *
-	 * Note that cpu_hotplug_lock must nest inside scx_fork_rwsem due to the
-	 * following dependency chain:
-	 *
-	 *   scx_fork_rwsem --> pernet_ops_rwsem --> cpu_hotplug_lock
-	 */
-	percpu_down_write(&scx_fork_rwsem);
-	cpus_read_lock();
-	scx_cgroup_lock();
-
-			static_branch_enable_cpuslocked(&scx_has_op[i]);
+			static_branch_enable(&scx_has_op[i]);
-		static_branch_enable_cpuslocked(&scx_ops_enq_last);
+		static_branch_enable(&scx_ops_enq_last);
-		static_branch_enable_cpuslocked(&scx_ops_enq_exiting);
+		static_branch_enable(&scx_ops_enq_exiting);
-		static_branch_enable_cpuslocked(&scx_ops_cpu_preempt);
+		static_branch_enable(&scx_ops_cpu_preempt);
-		static_branch_enable_cpuslocked(&scx_builtin_idle_enabled);
+		static_branch_enable(&scx_builtin_idle_enabled);
-		static_branch_disable_cpuslocked(&scx_builtin_idle_enabled);
+		static_branch_disable(&scx_builtin_idle_enabled);
-	 * All cgroups should be initialized before letting in tasks. cgroup
-	 * on/offlining and task migrations are already locked out.
+	 * Lock out forks, cgroup on/offlining and moves before opening the
+	 * floodgate so that they don't wander into the operations prematurely.
-	ret = scx_cgroup_init();
-	if (ret)
-		goto err_disable_unlock_all;
+	percpu_down_write(&scx_fork_rwsem);
+	 *
+	 * All cgroups should be initialized before scx_ops_init_task() so that
+	 * the BPF scheduler can reliably track each task's cgroup membership
+	 * from scx_ops_init_task(). Lock out cgroup on/offlining and task
+	 * migrations while tasks are being initialized so that
... (truncated)
```

### File: `kernel/sched/ext.c`

**Changed lines:**
```diff
-	if ((wake_flags & SCX_WAKE_SYNC) && p->nr_cpus_allowed > 1 &&
+	if ((wake_flags & SCX_WAKE_SYNC) &&
-	if (p->nr_cpus_allowed == 1) {
-		if (test_and_clear_cpu_idle(prev_cpu)) {
-			cpu = prev_cpu;
-			goto cpu_found;
-		} else {
-			return prev_cpu;
-		}
-	}
-
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f23aa4c0761a70bfd046dd5755281667f0769a94

### Commit Message
```
[PATCH] HID: bpf: fix cfi stubs for hid_bpf_ops

With the introduction of commit e42ac1418055 ("bpf: Check unsupported ops
from the bpf_struct_ops's cfi_stubs"), a HID-BPF struct_ops containing
a .hid_hw_request() or a .hid_hw_output_report() was failing to load
as the cfi stubs were not defined.

Fix that by defining those simple static functions and restore HID-BPF
functionality.

This was detected with the HID selftests suddenly failing on Linus' tree.

Cc: stable@vger.kernel.org # v6.11+
Fixes: 9286675a2aed ("HID: bpf: add HID-BPF hooks for hid_hw_output_report")
Fixes: 8bd0488b5ea5 ("HID: bpf: add HID-BPF hooks for hid_hw_raw_requests")
Signed-off-by: Benjamin Tissoires <bentiss@kernel.org>
Signed-off-by: Jiri Kosina <jkosina@suse.com>
---
 drivers/hid/bpf/hid_bpf_struct_ops.c | 14 ++++++++++++++
 1 file changed, 14 insertions(+)
```

### File: `drivers/hid/bpf/hid_bpf_struct_ops.c`

**Changed lines:**
```diff
+static int __hid_bpf_hw_request(struct hid_bpf_ctx *ctx, unsigned char reportnum,
+				enum hid_report_type rtype, enum hid_class_request reqtype,
+				u64 source)
+{
+	return 0;
+}
+
+static int __hid_bpf_hw_output_report(struct hid_bpf_ctx *ctx, u64 source)
+{
+	return 0;
+}
+
+	.hid_hw_request = __hid_bpf_hw_request,
+	.hid_hw_output_report = __hid_bpf_hw_output_report,
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2f87d0916ce0d2925cedbc9e8f5d6291ba2ac7b2

### Commit Message
```
[PATCH 1/2] ring-buffer: Fix refcount setting of boot mapped buffers

A ring buffer which has its buffered mapped at boot up to fixed memory
should not be freed. Other buffers can be. The ref counting setup was
wrong for both. It made the not mapped buffers ref count have zero, and the
boot mapped buffer a ref count of 1. But an normally allocated buffer
should be 1, where it can be removed.

Keep the ref count of a normal boot buffer with its setup ref count (do
not decrement it), and increment the fixed memory boot mapped buffer's ref
count.

Cc: Mathieu Desnoyers <mathieu.desnoyers@efficios.com>
Link: https://lore.kernel.org/20241011165224.33dd2624@gandalf.local.home
Fixes: e645535a954ad ("tracing: Add option to use memmapped memory for trace boot instance")
Reviewed-by: Masami Hiramatsu (Google) <mhiramat@kernel.org>
Signed-off-by: Steven Rostedt (Google) <rostedt@goodmis.org>
---
 kernel/trace/trace.c | 6 +++---
 1 file changed, 3 insertions(+), 3 deletions(-)
```

### File: `kernel/trace/trace.c`

**Changed lines:**
```diff
-		if (start)
+		if (start) {
-		else
-			trace_array_put(tr);
+			tr->ref++;
+		}
```

### File: `kernel/trace/ring_buffer.c`

**Changed lines:**
```diff
+		struct buffer_data_page *old_free_data_page;
+		struct list_head old_pages;
+		unsigned long flags;
+		raw_spin_lock_irqsave(&cpu_buffer->reader_lock, flags);
+
-		/* Now walk the list and free all the old sub buffers */
-		list_for_each_entry_safe(bpage, tmp, cpu_buffer->pages, list) {
-			list_del_init(&bpage->list);
-			free_buffer_page(bpage);
-		}
-		/* The above loop stopped an the last page needing to be freed */
-		bpage = list_entry(cpu_buffer->pages, struct buffer_page, list);
-		free_buffer_page(bpage);
-
-		/* Free the current reader page */
-		free_buffer_page(cpu_buffer->reader_page);
+		/*
+		 * Collect buffers from the cpu_buffer pages list and the
+		 * reader_page on old_pages, so they can be freed later when not
+		 * under a spinlock. The pages list is a linked list with no
+		 * head, adding old_pages turns it into a regular list with
+		 * old_pages being the head.
+		 */
+		list_add(&old_pages, cpu_buffer->pages);
+		list_add(&cpu_buffer->reader_page->list, &old_pages);
-		/* The cpu_buffer pages are a link list with no head */
+		/* Install the new pages, remove the head from the list */
-		cpu_buffer->new_pages.next->prev = cpu_buffer->new_pages.prev;
-		cpu_buffer->new_pages.prev->next = cpu_buffer->new_pages.next;
-
-		/* Clear the new_pages list */
-		INIT_LIST_HEAD(&cpu_buffer->new_pages);
+		list_del_init(&cpu_buffer->new_pages);
-		free_pages((unsigned long)cpu_buffer->free_page, old_order);
+		old_free_data_page = cpu_buffer->free_page;
+		raw_spin_unlock_irqrestore(&cpu_buffer->reader_lock, flags);
+
+		/* Free old sub buffers */
+		list_for_each_entry_safe(bpage, tmp, &old_pages, list) {
+			list_del_init(&bpage->list);
+			free_buffer_page(bpage);
+		}
+		free_pages((unsigned long)old_free_data_page, old_order);
+
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8cf0b93919e13d1e8d4466eb4080a4c4d9d66d7b

### Commit Message
```
[PATCH] Linux 6.12-rc2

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

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7475e51b87969e01a6812eac713a1c8310372e8a

### Commit Message
```
[PATCH 01/78] selftests: bpf: xskxceiver: ksft_print_msg: fix format
 type error

Crossbuilding selftests/bpf for architecture arm64, format specifies
type error show up like.

xskxceiver.c:912:34: error: format specifies type 'int' but the argument
has type '__u64' (aka 'unsigned long long') [-Werror,-Wformat]
 ksft_print_msg("[%s] expected meta_count [%d], got meta_count [%d]\n",
                                                                ~~
                                                                %llu
                __func__, pkt->pkt_nb, meta->count);
                                       ^~~~~~~~~~~
xskxceiver.c:929:55: error: format specifies type 'unsigned long long' but
 the argument has type 'u64' (aka 'unsigned long') [-Werror,-Wformat]
 ksft_print_msg("Frag invalid addr: %llx len: %u\n", addr, len);
                                    ~~~~             ^~~~

Fixing the issues by casting to (unsigned long long) and changing the
specifiers to be %llu from %d and %u, since with u64s it might be %llx
or %lx, depending on architecture.

Signed-off-by: Anders Roxell <anders.roxell@linaro.org>
Link: https://lore.kernel.org/r/20231109174328.1774571-1-anders.roxell@linaro.org
Signed-off-by: Alexei Starovoitov <ast@kernel.org>
---
 tools/testing/selftests/bpf/xskxceiver.c | 19 ++++++++++++-------
 1 file changed, 12 insertions(+), 7 deletions(-)
```

### File: `tools/testing/selftests/bpf/xskxceiver.c`

**Changed lines:**
```diff
-		ksft_print_msg("[%s] expected meta_count [%d], got meta_count [%d]\n",
-			       __func__, pkt->pkt_nb, meta->count);
+		ksft_print_msg("[%s] expected meta_count [%d], got meta_count [%llu]\n",
+			       __func__, pkt->pkt_nb,
+			       (unsigned long long)meta->count);
-		ksft_print_msg("Frag invalid addr: %llx len: %u\n", addr, len);
+		ksft_print_msg("Frag invalid addr: %llx len: %u\n",
+			       (unsigned long long)addr, len);
-		ksft_print_msg("Frag crosses frame boundary addr: %llx len: %u\n", addr, len);
+		ksft_print_msg("Frag crosses frame boundary addr: %llx len: %u\n",
+			       (unsigned long long)addr, len);
-			ksft_print_msg("Last completion address: %llx\n", addr);
+			ksft_print_msg("Last completion address: %llx\n",
+				       (unsigned long long)addr);
-		ksft_print_msg("[%s] tx_invalid_descs incorrect. Got [%u] expected [%u]\n",
-			       __func__, stats.tx_invalid_descs,
+		ksft_print_msg("[%s] tx_invalid_descs incorrect. Got [%llu] expected [%u]\n",
+			       __func__,
+			       (unsigned long long)stats.tx_invalid_descs,
```

### File: `include/linux/bpf.h`

**Changed lines:**
```diff
+static bool bpf_is_ldimm64(const struct bpf_insn *insn)
+{
+	return insn->code == (BPF_LD | BPF_IMM | BPF_DW);
+}
+
-	return insn->code == (BPF_LD | BPF_IMM | BPF_DW) &&
-	       insn->src_reg == BPF_PSEUDO_FUNC;
+	return bpf_is_ldimm64(insn) && insn->src_reg == BPF_PSEUDO_FUNC;
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
-	int ret;
+	int ret, insn_sz;
-	ret = push_insn(t, t + 1, FALLTHROUGH, env, false);
+	insn_sz = bpf_is_ldimm64(&insns[t]) ? 2 : 1;
+	ret = push_insn(t, t + insn_sz, FALLTHROUGH, env, false);
-	mark_prune_point(env, t + 1);
+	mark_prune_point(env, t + insn_sz);
-	mark_jmp_point(env, t + 1);
+	mark_jmp_point(env, t + insn_sz);
-	int ret, off;
+	int ret, off, insn_sz;
-	    BPF_CLASS(insn->code) != BPF_JMP32)
-		return push_insn(t, t + 1, FALLTHROUGH, env, false);
+	    BPF_CLASS(insn->code) != BPF_JMP32) {
+		insn_sz = bpf_is_ldimm64(insn) ? 2 : 1;
+		return push_insn(t, t + insn_sz, FALLTHROUGH, env, false);
+	}
+		struct bpf_insn *insn = &env->prog->insnsi[i];
+
+		if (bpf_is_ldimm64(insn)) {
+			if (insn_state[i + 1] != 0) {
+				verbose(env, "jump into the middle of ldimm64 insn %d\n", i);
+				ret = -EINVAL;
+				goto err_free;
+			}
+			i++; /* skip second half of ldimm64 */
+		}
```

### File: `tools/testing/selftests/bpf/verifier/ld_imm64.c`

**Changed lines:**
```diff
-	.errstr = "invalid BPF_LD_IMM insn",
-	.errstr_unpriv = "R1 pointer comparison",
+	.errstr = "jump into the middle of ldimm64 insn 1",
+	.errstr_unpriv = "jump into the middle of ldimm64 insn 1",
-	.errstr = "invalid BPF_LD_IMM insn",
-	.errstr_unpriv = "R1 pointer comparison",
+	.errstr = "jump into the middle of ldimm64 insn 1",
+	.errstr_unpriv = "jump into the middle of ldimm64 insn 1",
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
+ * Return -ENOENT if we exhausted all instructions within given state.
+ *
+ * It's legal to have a bit of a looping with the same starting and ending
+ * insn index within the same state, e.g.: 3->4->5->3, so just because current
+ * instruction index is the same as state's first_idx doesn't mean we are
+ * done. If there is still some jump history left, we should keep going. We
+ * need to take into account that we might have a jump history between given
+ * state's parent and itself, due to checkpointing. In this case, we'll have
+ * history entry recording a jump from last instruction of parent state and
+ * first instruction of given state.
+	if (i == st->first_insn_idx) {
+		if (cnt == 0)
+			return -ENOENT;
+		if (cnt == 1 && st->jmp_history[0].idx == i)
+			return -ENOENT;
+	}
+
-			if (i == first_idx)
-				break;
+			if (i == -ENOENT)
+				break;
```

### File: `tools/testing/selftests/bpf/progs/verifier_precision.c`

**Changed lines:**
```diff
+
+SEC("?raw_tp")
+__success __log_level(2)
+/*
+ * Without the bug fix there will be no history between "last_idx 3 first_idx 3"
+ * and "parent state regs=" lines. "R0_w=6" parts are here to help anchor
+ * expected log messages to the one specific mark_chain_precision operation.
+ *
+ * This is quite fragile: if verifier checkpointing heuristic changes, this
+ * might need adjusting.
+ */
+__msg("2: (07) r0 += 1                       ; R0_w=6")
+__msg("3: (35) if r0 >= 0xa goto pc+1")
+__msg("mark_precise: frame0: last_idx 3 first_idx 3 subseq_idx -1")
+__msg("mark_precise: frame0: regs=r0 stack= before 2: (07) r0 += 1")
+__msg("mark_precise: frame0: regs=r0 stack= before 1: (07) r0 += 1")
+__msg("mark_precise: frame0: regs=r0 stack= before 4: (05) goto pc-4")
+__msg("mark_precise: frame0: regs=r0 stack= before 3: (35) if r0 >= 0xa goto pc+1")
+__msg("mark_precise: frame0: parent state regs= stack=:  R0_rw=P4")
+__msg("3: R0_w=6")
+__naked int state_loop_first_last_equal(void)
+{
+	asm volatile (
+		"r0 = 0;"
+	"l0_%=:"
+		"r0 += 1;"
+		"r0 += 1;"
+		/* every few iterations we'll have a checkpoint here with
+		 * first_idx == last_idx, potentially confusing precision
+		 * backtracking logic
+		 */
+		"if r0 >= 10 goto l1_%=;"	/* checkpoint + mark_precise */
+		"goto l0_%=;"
+	"l1_%=:"
+		"exit;"
+		::: __clobber_common
+	);
+}
+
+char _license[] SEC("license") = "GPL";
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
-static int push_insn(int t, int w, int e, struct bpf_verifier_env *env,
-		     bool loop_ok)
+static int push_insn(int t, int w, int e, struct bpf_verifier_env *env)
-		if (loop_ok && env->bpf_capable)
+		if (env->bpf_capable)
-	ret = push_insn(t, t + insn_sz, FALLTHROUGH, env, false);
+	ret = push_insn(t, t + insn_sz, FALLTHROUGH, env);
-		ret = push_insn(t, t + insns[t].imm + 1, BRANCH, env,
-				/* It's ok to allow recursion from CFG point of
-				 * view. __check_func_call() will do the actual
-				 * check.
-				 */
-				bpf_pseudo_func(insns + t));
+		ret = push_insn(t, t + insns[t].imm + 1, BRANCH, env);
-		return push_insn(t, t + insn_sz, FALLTHROUGH, env, false);
+		return push_insn(t, t + insn_sz, FALLTHROUGH, env);
-		ret = push_insn(t, t + off + 1, FALLTHROUGH, env,
-				true);
+		ret = push_insn(t, t + off + 1, FALLTHROUGH, env);
-		ret = push_insn(t, t + 1, FALLTHROUGH, env, true);
+		ret = push_insn(t, t + 1, FALLTHROUGH, env);
-		return push_insn(t, t + insn->off + 1, BRANCH, env, true);
+		return push_insn(t, t + insn->off + 1, BRANCH, env);
```

### File: `tools/testing/selftests/bpf/progs/verifier_loops1.c`

**Changed lines:**
```diff
-SEC("tracepoint")
+SEC("socket")
-__failure __msg("back-edge")
+__success
+__failure_unpriv __msg_unpriv("back-edge")
-__failure __msg("back-edge")
+__failure
+/* verifier limitation in detecting max stack depth */
+__msg("the call stack of 8 frames is too deep !")
```

### File: `tools/testing/selftests/bpf/verifier/calls.c`

**Changed lines:**
```diff
-	.errstr = "back-edge from insn 0 to 0",
+	.errstr = "the call stack of 9 frames is too deep",
-	.errstr = "back-edge",
+	.errstr = "the call stack of 9 frames is too deep",
-	.errstr = "back-edge",
+	.errstr = "the call stack of 9 frames is too deep",
```

### File: `tools/testing/selftests/bpf/progs/verifier_cfg.c`

**Changed lines:**
```diff
+SEC("socket")
+__description("conditional loop (2)")
+__success
+__failure_unpriv __msg_unpriv("back-edge from insn 10 to 11")
+__naked void conditional_loop2(void)
+{
+	asm volatile ("					\
+	r9 = 2 ll;					\
+	r3 = 0x20 ll;					\
+	r4 = 0x35 ll;					\
+	r8 = r4;					\
+	goto l1_%=;					\
+l0_%=:	r9 -= r3;					\
+	r9 -= r4;					\
+	r9 -= r8;					\
+l1_%=:	r8 += r4;					\
+	if r8 < 0x64 goto l0_%=;			\
+	r0 = r9;					\
+	exit;						\
+"	::: __clobber_all);
+}
+
+SEC("socket")
+__description("unconditional loop after conditional jump")
+__failure __msg("infinite loop detected")
+__failure_unpriv __msg_unpriv("back-edge from insn 3 to 2")
+__naked void uncond_loop_after_cond_jmp(void)
+{
+	asm volatile ("					\
+	r0 = 0;						\
+	if r0 > 0 goto l1_%=;				\
+l0_%=:	r0 = 1;						\
+	goto l0_%=;					\
+l1_%=:	exit;						\
+"	::: __clobber_all);
+}
+
+
+__naked __noinline __used
+static unsigned long never_ending_subprog()
+{
+	asm volatile ("					\
+	r0 = r1;					\
+	goto -1;					\
+"	::: __clobber_all);
+}
+
+SEC("socket")
+__description("unconditional loop after conditional jump")
+/* infinite loop is detected *after* check_cfg() */
... (truncated)
```

### File: `drivers/ptp/ptp_chardev.c`

**Changed lines:**
```diff
+	if (!tsevq)
+		return -EINVAL;
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
+	sock_set_flag(sk, SOCK_RCU_FREE);
-	sock_set_flag(sk, SOCK_RCU_FREE);
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-R:	Grygorii Strashko <grygorii.strashko@ti.com>
+R:	Siddharth Vadapalli <s-vadapalli@ti.com>
+R:	Ravi Gunasekaran <r-gunasekaran@ti.com>
+R:	Roger Quadros <rogerq@kernel.org>
```

### File: `drivers/net/ipvlan/ipvlan_core.c`

**Changed lines:**
```diff
-static int ipvlan_process_v4_outbound(struct sk_buff *skb)
+static noinline_for_stack int ipvlan_process_v4_outbound(struct sk_buff *skb)
-static int ipvlan_process_v6_outbound(struct sk_buff *skb)
+
+static noinline_for_stack int
+ipvlan_route_v6_outbound(struct net_device *dev, struct sk_buff *skb)
-	struct net_device *dev = skb->dev;
-	struct net *net = dev_net(dev);
-	struct dst_entry *dst;
-	int err, ret = NET_XMIT_DROP;
+	struct dst_entry *dst;
+	int err;
-	dst = ip6_route_output(net, NULL, &fl6);
-	if (dst->error) {
-		ret = dst->error;
+	dst = ip6_route_output(dev_net(dev), NULL, &fl6);
+	err = dst->error;
+	if (err) {
-		goto err;
+		return err;
+	return 0;
+}
+
+static int ipvlan_process_v6_outbound(struct sk_buff *skb)
+{
+	struct net_device *dev = skb->dev;
+	int err, ret = NET_XMIT_DROP;
+
+	err = ipvlan_route_v6_outbound(dev, skb);
+	if (unlikely(err)) {
+		DEV_STATS_INC(dev, tx_errors);
+		kfree_skb(skb);
+		return err;
+	}
-	err = ip6_local_out(net, skb->sk, skb);
+	err = ip6_local_out(dev_net(dev), skb->sk, skb);
-	goto out;
-err:
-	DEV_STATS_INC(dev, tx_errors);
-	kfree_skb(skb);
-out:
```

### File: `drivers/net/ppp/ppp_synctty.c`

**Changed lines:**
```diff
-	if (p[0] == PPP_ALLSTATIONS && p[1] == PPP_UI) {
+	if (skb->len >= 2 && p[0] == PPP_ALLSTATIONS && p[1] == PPP_UI) {
```

### File: `drivers/net/ethernet/ti/icssg/icssg_prueth.c`

**Changed lines:**
```diff
-		icss_iep_put(prueth->iep0);
-		prueth->iep0 = NULL;
-		prueth->iep1 = NULL;
-		goto free_pool;
+		goto put_iep0;
+	icss_iep_put(prueth->iep1);
+
+put_iep0:
+	icss_iep_put(prueth->iep0);
+	prueth->iep0 = NULL;
+	prueth->iep1 = NULL;
```

### File: `drivers/net/ethernet/ti/icssg/icssg_prueth.c`

**Changed lines:**
```diff
-		pruss_put(prueth->pruss);
+		goto put_pruss;
+
+put_pruss:
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3pf/hclge_main.c`

**Changed lines:**
```diff
-	mutex_lock(&hdev->vport_lock);
-
-
-	mutex_unlock(&hdev->vport_lock);
+	mutex_lock(&hdev->vport_lock);
+		mutex_unlock(&hdev->vport_lock);
+	} else if (!is_kill && test_bit(vlan_id, vport->vlan_del_fail_bmap)) {
+		clear_bit(vlan_id, vport->vlan_del_fail_bmap);
+	mutex_unlock(&hdev->vport_lock);
-		if (!is_kill)
+		if (!is_kill) {
-		else if (is_kill && vlan_id != 0)
+		} else if (is_kill && vlan_id != 0) {
+			mutex_lock(&hdev->vport_lock);
+			mutex_unlock(&hdev->vport_lock);
+		}
+		mutex_lock(&hdev->vport_lock);
+		mutex_unlock(&hdev->vport_lock);
+	mutex_lock(&hdev->vport_lock);
-			if (ret && ret != -EINVAL)
+			if (ret && ret != -EINVAL) {
+				mutex_unlock(&hdev->vport_lock);
+			}
-			if (sync_cnt >= HCLGE_MAX_SYNC_COUNT)
+			if (sync_cnt >= HCLGE_MAX_SYNC_COUNT) {
+				mutex_unlock(&hdev->vport_lock);
+			}
+	mutex_unlock(&hdev->vport_lock);
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3vf/hclgevf_main.c`

**Changed lines:**
```diff
+	} else if (!is_kill && test_bit(vlan_id, hdev->vlan_del_fail_bmap)) {
+		clear_bit(vlan_id, hdev->vlan_del_fail_bmap);
+	if (bitmap_empty(hdev->vlan_del_fail_bmap, VLAN_N_VID))
+		return;
+
+	rtnl_lock();
-			return;
+			break;
-			return;
+			break;
+	rtnl_unlock();
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3vf/hclgevf_mbx.c`

**Changed lines:**
```diff
+	/* ensure additional_info will be seen after received_resp */
+	smp_rmb();
+
+
+	/* ensure additional_info will be seen before setting received_resp */
+	smp_wmb();
+
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3pf/hclge_main.c`

**Changed lines:**
```diff
+		clear_bit(HNAE3_DEV_SUPPORT_FEC_B, ae_dev->caps);
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3_debugfs.c`

**Changed lines:**
```diff
-	sprintf(result[j++], "%s", dim_state_str[dim->state]);
+	sprintf(result[j++], "%s", dim->state < ARRAY_SIZE(dim_state_str) ?
+		dim_state_str[dim->state] : "unknown");
-	sprintf(result[j++], "%s", dim_cqe_mode_str[dim->mode]);
+	sprintf(result[j++], "%s", dim->mode < ARRAY_SIZE(dim_cqe_mode_str) ?
+		dim_cqe_mode_str[dim->mode] : "unknown");
-		dim_tune_stat_str[dim->tune_state]);
+		dim->tune_state < ARRAY_SIZE(dim_tune_stat_str) ?
+		dim_tune_stat_str[dim->tune_state] : "unknown");
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3_enet.c`

**Changed lines:**
```diff
-	u8 mac_addr_temp[ETH_ALEN];
+	u8 mac_addr_temp[ETH_ALEN] = {0};
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3vf/hclgevf_main.c`

**Changed lines:**
```diff
+static void hclgevf_reset_timer(struct timer_list *t)
+{
+	struct hclgevf_dev *hdev = from_timer(hdev, t, reset_timer);
+
+	hclgevf_clear_event_cause(hdev, HCLGEVF_VECTOR0_EVENT_RST);
+	hclgevf_reset_task_schedule(hdev);
+}
+
+#define HCLGEVF_RESET_DELAY	5
+
-		hclgevf_reset_task_schedule(hdev);
+		mod_timer(&hdev->reset_timer,
+			  jiffies + msecs_to_jiffies(HCLGEVF_RESET_DELAY));
+	timer_setup(&hdev->reset_timer, hclgevf_reset_timer, 0);
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3vf/hclgevf_main.h`

**Changed lines:**
```diff
+	struct timer_list reset_timer;
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3pf/hclge_main.c`

**Changed lines:**
```diff
+static int hclge_update_port_info(struct hclge_dev *hdev);
+		if (state == HCLGE_LINK_STATUS_UP)
+			hclge_update_port_info(hdev);
+
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+TI ICSSG ETHERNET DRIVER (ICSSG)
+R:	MD Danish Anwar <danishanwar@ti.com>
+R:	Roger Quadros <rogerq@kernel.org>
+L:	linux-arm-kernel@lists.infradead.org (moderated for non-subscribers)
+L:	netdev@vger.kernel.org
+S:	Maintained
+F:	Documentation/devicetree/bindings/net/ti,icss*.yaml
+F:	drivers/net/ethernet/ti/icssg/*
+
```

### File: `include/linux/mdio.h`

**Changed lines:**
```diff
- * IEEE 802.3-2018 45.2.7.14 "EEE "link partner ability 1 register (7.61)
+ * IEEE 802.3-2018 45.2.7.14 "EEE link partner ability 1" register (7.61)
```

### File: `net/core/gso_test.c`

**Changed lines:**
```diff
-		unsigned int total_size = 0, total_true_size = 0, alloc_size = 0;
+		unsigned int total_size = 0, total_true_size = 0;
-		page = alloc_page(GFP_KERNEL);
-		KUNIT_ASSERT_NOT_NULL(test, page);
-		page_ref_add(page, tcase->nr_frag_skbs - 1);
-
+			page = alloc_page(GFP_KERNEL);
+			KUNIT_ASSERT_NOT_NULL(test, page);
+
-			frag_skb = build_skb(page_address(page) + alloc_size,
+			frag_skb = build_skb(page_address(page),
-			alloc_size += frag_size + shinfo_size;
-		KUNIT_ASSERT_LE(test, alloc_size, PAGE_SIZE);
-
```

### File: `net/tipc/netlink_compat.c`

**Changed lines:**
```diff
+	memset(tlv, 0, TLV_SPACE(len));
```

### File: `drivers/net/ethernet/marvell/mvneta.c`

**Changed lines:**
```diff
+		struct mvneta_port *pp = netdev_priv(netdev);
-		data += ETH_GSTRING_LEN * ARRAY_SIZE(mvneta_statistics);
-		page_pool_ethtool_stats_get_strings(data);
+		if (!pp->bm_priv) {
+			data += ETH_GSTRING_LEN * ARRAY_SIZE(mvneta_statistics);
+			page_pool_ethtool_stats_get_strings(data);
+		}
-	for (i = 0; i < rxq_number; i++)
-		page_pool_get_stats(pp->rxqs[i].page_pool, &stats);
+	for (i = 0; i < rxq_number; i++) {
+		if (pp->rxqs[i].page_pool)
+			page_pool_get_stats(pp->rxqs[i].page_pool, &stats);
+	}
-	mvneta_ethtool_pp_stats(pp, data);
+	if (!pp->bm_priv)
+		mvneta_ethtool_pp_stats(pp, data);
-	if (sset == ETH_SS_STATS)
-		return ARRAY_SIZE(mvneta_statistics) +
-		       page_pool_ethtool_stats_get_count();
+	if (sset == ETH_SS_STATS) {
+		int count = ARRAY_SIZE(mvneta_statistics);
+		struct mvneta_port *pp = netdev_priv(dev);
+
+		if (!pp->bm_priv)
+			count += page_pool_ethtool_stats_get_count();
+
+		return count;
+	}
```

### File: `drivers/net/ppp/ppp_synctty.c`

**Changed lines:**
```diff
+		if (val > U16_MAX) {
+			err = -EINVAL;
+			break;
+		}
```

### File: `drivers/net/ethernet/intel/ice/ice_dpll.c`

**Changed lines:**
```diff
+		ice_dpll_update_state(pf, d, true);
-	ice_dpll_update_state(pf, &d->eec, true);
-	ice_dpll_update_state(pf, &d->pps, true);
```

### File: `drivers/net/ethernet/intel/ice/ice_dpll.c`

**Changed lines:**
```diff
-	if (prio > ICE_DPLL_PRIO_MAX) {
-		NL_SET_ERR_MSG_FMT(extack, "prio out of supported range 0-%d",
-				   ICE_DPLL_PRIO_MAX);
-		return -EINVAL;
-	}
-
```

### File: `drivers/net/ethernet/intel/ice/ice_dpll.h`

**Changed lines:**
```diff
-#define ICE_DPLL_PRIO_MAX	0xF
```

### File: `drivers/net/ethernet/intel/ice/ice_dpll.c`

**Changed lines:**
```diff
+	unsigned long caps;
+		caps = 0;
-			pins[i].prop.capabilities |=
-				DPLL_PIN_CAPABILITIES_PRIORITY_CAN_CHANGE;
+			caps |= (DPLL_PIN_CAPABILITIES_PRIORITY_CAN_CHANGE |
+				 DPLL_PIN_CAPABILITIES_STATE_CAN_CHANGE);
+			ret = ice_cgu_get_output_pin_state_caps(hw, i, &caps);
+			if (ret)
+				return ret;
-		pins[i].prop.capabilities |=
-			DPLL_PIN_CAPABILITIES_STATE_CAN_CHANGE;
+		pins[i].prop.capabilities = caps;
```

### File: `drivers/net/ethernet/intel/ice/ice_ptp_hw.c`

**Changed lines:**
```diff
+
+/**
+ * ice_cgu_get_output_pin_state_caps - get output pin state capabilities
+ * @hw: pointer to the hw struct
+ * @pin_id: id of a pin
+ * @caps: capabilities to modify
+ *
+ * Return:
+ * * 0 - success, state capabilities were modified
+ * * negative - failure, capabilities were not modified
+ */
+int ice_cgu_get_output_pin_state_caps(struct ice_hw *hw, u8 pin_id,
+				      unsigned long *caps)
+{
+	bool can_change = true;
+
+	switch (hw->device_id) {
+	case ICE_DEV_ID_E810C_SFP:
+		if (pin_id == ZL_OUT2 || pin_id == ZL_OUT3)
+			can_change = false;
+		break;
+	case ICE_DEV_ID_E810C_QSFP:
+		if (pin_id == ZL_OUT2 || pin_id == ZL_OUT3 || pin_id == ZL_OUT4)
+			can_change = false;
+		break;
+	case ICE_DEV_ID_E823L_10G_BASE_T:
+	case ICE_DEV_ID_E823L_1GBE:
+	case ICE_DEV_ID_E823L_BACKPLANE:
+	case ICE_DEV_ID_E823L_QSFP:
+	case ICE_DEV_ID_E823L_SFP:
+	case ICE_DEV_ID_E823C_10G_BASE_T:
+	case ICE_DEV_ID_E823C_BACKPLANE:
+	case ICE_DEV_ID_E823C_QSFP:
+	case ICE_DEV_ID_E823C_SFP:
+	case ICE_DEV_ID_E823C_SGMII:
+		if (hw->cgu_part_number ==
+		    ICE_AQC_GET_LINK_TOPO_NODE_NR_ZL30632_80032 &&
+		    pin_id == ZL_OUT2)
+			can_change = false;
+		else if (hw->cgu_part_number ==
+			 ICE_AQC_GET_LINK_TOPO_NODE_NR_SI5383_5384 &&
+			 pin_id == SI_OUT1)
+			can_change = false;
+		break;
+	default:
+		return -EINVAL;
+	}
+	if (can_change)
+		*caps |= DPLL_PIN_CAPABILITIES_STATE_CAN_CHANGE;
+	else
... (truncated)
```

### File: `drivers/net/ethernet/intel/ice/ice_ptp_hw.h`

**Changed lines:**
```diff
+int ice_cgu_get_output_pin_state_caps(struct ice_hw *hw, u8 pin_id,
+				      unsigned long *caps);
```

### File: `drivers/net/ethernet/intel/ice/ice_ddp.c`

**Changed lines:**
```diff
- * ice_download_pkg
+ * ice_download_pkg_with_sig_seg
-ice_download_pkg(struct ice_hw *hw, struct ice_pkg_hdr *pkg_hdr)
+ice_download_pkg_with_sig_seg(struct ice_hw *hw, struct ice_pkg_hdr *pkg_hdr)
+
+	return state;
+}
+
+/**
+ * ice_dwnld_cfg_bufs
+ * @hw: pointer to the hardware structure
+ * @bufs: pointer to an array of buffers
+ * @count: the number of buffers in the array
+ *
+ * Obtains global config lock and downloads the package configuration buffers
+ * to the firmware.
+ */
+static enum ice_ddp_state
+ice_dwnld_cfg_bufs(struct ice_hw *hw, struct ice_buf *bufs, u32 count)
+{
+	enum ice_ddp_state state;
+	struct ice_buf_hdr *bh;
+	int status;
+
+	if (!bufs || !count)
+		return ICE_DDP_PKG_ERR;
+
+	/* If the first buffer's first section has its metadata bit set
+	 * then there are no buffers to be downloaded, and the operation is
+	 * considered a success.
+	 */
+	bh = (struct ice_buf_hdr *)bufs;
+	if (le32_to_cpu(bh->section_entry[0].type) & ICE_METADATA_BUF)
+		return ICE_DDP_PKG_SUCCESS;
+
+	status = ice_acquire_global_cfg_lock(hw, ICE_RES_WRITE);
+	if (status) {
+		if (status == -EALREADY)
+			return ICE_DDP_PKG_ALREADY_LOADED;
+		return ice_map_aq_err_to_ddp_state(hw->adminq.sq_last_status);
+	}
+
+	state = ice_dwnld_cfg_bufs_no_lock(hw, bufs, 0, count, true);
+	if (!state)
+		state = ice_post_dwnld_pkg_actions(hw);
+
+	ice_release_global_cfg_lock(hw);
+
+	return state;
+}
... (truncated)
```

### File: `drivers/ptp/ptp_chardev.c`

**Changed lines:**
```diff
-	if (!tsevq)
-		return -EINVAL;
```

### File: `drivers/ptp/ptp_chardev.c`

**Changed lines:**
```diff
-		queue->head = (queue->head + 1) % PTP_MAX_TIMESTAMPS;
+		/* Paired with READ_ONCE() in queue_cnt() */
+		WRITE_ONCE(queue->head, (queue->head + 1) % PTP_MAX_TIMESTAMPS);
```

### File: `drivers/ptp/ptp_clock.c`

**Changed lines:**
```diff
+	/* Both WRITE_ONCE() are paired with READ_ONCE() in queue_cnt() */
-		queue->head = (queue->head + 1) % PTP_MAX_TIMESTAMPS;
+		WRITE_ONCE(queue->head, (queue->head + 1) % PTP_MAX_TIMESTAMPS);
-	queue->tail = (queue->tail + 1) % PTP_MAX_TIMESTAMPS;
+	WRITE_ONCE(queue->tail, (queue->tail + 1) % PTP_MAX_TIMESTAMPS);
```

### File: `drivers/ptp/ptp_private.h`

**Changed lines:**
```diff
-static inline int queue_cnt(struct timestamp_event_queue *q)
+static inline int queue_cnt(const struct timestamp_event_queue *q)
-	int cnt = q->tail - q->head;
+	/*
+	 * Paired with WRITE_ONCE() in enqueue_external_timestamp(),
+	 * ptp_read(), extts_fifo_show().
+	 */
+	int cnt = READ_ONCE(q->tail) - READ_ONCE(q->head);
```

### File: `drivers/ptp/ptp_sysfs.c`

**Changed lines:**
```diff
-		queue->head = (queue->head + 1) % PTP_MAX_TIMESTAMPS;
+		/* Paired with READ_ONCE() in queue_cnt() */
+		WRITE_ONCE(queue->head, (queue->head + 1) % PTP_MAX_TIMESTAMPS);
```

### File: `drivers/net/bonding/bond_main.c`

**Changed lines:**
```diff
+	bool was_up = !!(bond_dev->flags & IFF_UP);
+
+	dev_close(bond_dev);
+
+	if (was_up)
+		dev_open(bond_dev, NULL);
```

### File: `drivers/net/ethernet/cortina/gemini.c`

**Changed lines:**
```diff
-		.max_l3_len = 1542,
-		.val = CONFIG0_MAXLEN_1542,
+		.max_l3_len = 1548,
+		.val = CONFIG0_MAXLEN_1548,
```

### File: `drivers/net/ethernet/cortina/gemini.h`

**Changed lines:**
```diff
-#define  CONFIG0_MAXLEN_1542	3
+#define  CONFIG0_MAXLEN_1548	3
```

### File: `drivers/net/ethernet/cortina/gemini.c`

**Changed lines:**
```diff
+	int ret;
-	if (skb->ip_summed != CHECKSUM_NONE) {
+	if (skb->len >= ETH_FRAME_LEN) {
+		/* Hardware offloaded checksumming isn't working on frames
+		 * bigger than 1514 bytes. A hypothesis about this is that the
+		 * checksum buffer is only 1518 bytes, so when the frames get
+		 * bigger they get truncated, or the last few bytes get
+		 * overwritten by the FCS.
+		 *
+		 * Just use software checksumming and bypass on bigger frames.
+		 */
+		if (skb->ip_summed == CHECKSUM_PARTIAL) {
+			ret = skb_checksum_help(skb);
+			if (ret)
+				return ret;
+		}
+		word1 |= TSS_BYPASS_BIT;
+	} else if (skb->ip_summed == CHECKSUM_PARTIAL) {
+		/* We do not switch off the checksumming on non TCP/UDP
+		 * frames: as is shown from tests, the checksumming engine
+		 * is smart enough to see that a frame is not actually TCP
+		 * or UDP and then just pass it through without any changes
+		 * to the frame.
+		 */
```

### File: `drivers/net/ethernet/cortina/gemini.c`

**Changed lines:**
```diff
-static netdev_features_t gmac_fix_features(struct net_device *netdev,
-					   netdev_features_t features)
-{
-	if (netdev->mtu + ETH_HLEN + VLAN_HLEN > MTU_SIZE_BIT_MASK)
-		features &= ~GMAC_OFFLOAD_FEATURES;
-
-	return features;
-}
-
-	.ndo_fix_features	= gmac_fix_features,
-	/* We can handle jumbo frames up to 10236 bytes so, let's accept
-	 * payloads of 10236 bytes minus VLAN and ethernet header
+	/* We can receive jumbo frames up to 10236 bytes but only
+	 * transmit 2047 bytes so, let's accept payloads of 2047
+	 * bytes minus VLAN and ethernet header
-	netdev->max_mtu = 10236 - VLAN_ETH_HLEN;
+	netdev->max_mtu = MTU_SIZE_BIT_MASK - VLAN_ETH_HLEN;
```

### File: `drivers/net/ethernet/cortina/gemini.h`

**Changed lines:**
```diff
-#define MTU_SIZE_BIT_MASK	0x1fff
+#define MTU_SIZE_BIT_MASK	0x7ff /* Max MTU 2047 bytes */
```

### File: `drivers/net/ethernet/realtek/r8169_main.c`

**Changed lines:**
```diff
+	unsigned dash_enabled:1;
-static enum rtl_dash_type rtl_check_dash(struct rtl8169_private *tp)
+static bool rtl_dash_is_enabled(struct rtl8169_private *tp)
+{
+	switch (tp->dash_type) {
+	case RTL_DASH_DP:
+		return r8168dp_check_dash(tp);
+	case RTL_DASH_EP:
+		return r8168ep_check_dash(tp);
+	default:
+		return false;
+	}
+}
+
+static enum rtl_dash_type rtl_get_dash_type(struct rtl8169_private *tp)
-		return r8168dp_check_dash(tp) ? RTL_DASH_DP : RTL_DASH_NONE;
+		return RTL_DASH_DP;
-		return r8168ep_check_dash(tp) ? RTL_DASH_EP : RTL_DASH_NONE;
+		return RTL_DASH_EP;
-	if (tp->dash_type == RTL_DASH_NONE) {
+	if (!tp->dash_enabled) {
-	if (tp->dash_type != RTL_DASH_NONE)
+	if (tp->dash_enabled)
-	if (tp->dash_type != RTL_DASH_NONE)
+	if (tp->dash_enabled)
-	if (system_state == SYSTEM_POWER_OFF &&
-	    tp->dash_type == RTL_DASH_NONE) {
+	if (system_state == SYSTEM_POWER_OFF && !tp->dash_enabled) {
-	tp->dash_type = rtl_check_dash(tp);
+	tp->dash_type = rtl_get_dash_type(tp);
+	tp->dash_enabled = rtl_dash_is_enabled(tp);
-	if (tp->dash_type == RTL_DASH_NONE) {
+	if (!tp->dash_enabled) {
-		netdev_info(dev, "DASH enabled\n");
+		netdev_info(dev, "DASH %s\n",
+			    tp->dash_enabled ? "enabled" : "disabled");
```

### File: `drivers/net/ethernet/realtek/r8169_main.c`

**Changed lines:**
```diff
+
+	if (tp->dash_type != RTL_DASH_NONE)
+		rtl8168_driver_stop(tp);
+	if (tp->dash_type != RTL_DASH_NONE)
+		rtl8168_driver_start(tp);
+
```

### File: `net/unix/af_unix.c`

**Changed lines:**
```diff
-
+	else
+		skb_get(oob_skb);
-	if (!(state->flags & MSG_PEEK)) {
+	if (!(state->flags & MSG_PEEK))
-		kfree_skb(oob_skb);
-	}
+
+	consume_skb(oob_skb);
```

### File: `net/netfilter/nft_set_rbtree.c`

**Changed lines:**
```diff
-	struct nftables_pernet *nft_net;
-	nft_net = nft_pernet(net);
```

### File: `net/bridge/netfilter/nf_conntrack_bridge.c`

**Changed lines:**
```diff
-	int err;
+	int err = 0;
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
-static inline void nft_reg_store64(u32 *dreg, u64 val)
+static inline void nft_reg_store64(u64 *dreg, u64 val)
-	put_unaligned(val, (u64 *)dreg);
+	put_unaligned(val, dreg);
```

### File: `net/netfilter/nft_byteorder.c`

**Changed lines:**
```diff
+		u64 *dst64 = (void *)dst;
-				nft_reg_store64(&dst[i],
+				nft_reg_store64(&dst64[i],
-				nft_reg_store64(&dst[i], src64);
+				nft_reg_store64(&dst64[i], src64);
```

### File: `net/netfilter/nft_meta.c`

**Changed lines:**
```diff
-		nft_reg_store64(dest, ktime_get_real_ns());
+		nft_reg_store64((u64 *)dest, ktime_get_real_ns());
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-			break;
+			return err;
-	return err;
+
+	return 0;
```

### File: `net/netfilter/ipset/ip_set_core.c`

**Changed lines:**
```diff
+#define ip_set_dereference_nfnl(p)	\
+	rcu_dereference_check(p, lockdep_nfnl_is_held(NFNL_SUBSYS_IPSET))
-	struct ip_set *set;
-	rcu_read_lock();
-	/* ip_set_list itself needs to be protected */
-	set = rcu_dereference(inst->ip_set_list)[index];
-	rcu_read_unlock();
-
-	return set;
+	/* ip_set_list and the set pointer need to be protected */
+	return ip_set_dereference_nfnl(inst->ip_set_list)[index];
+	/* Make sure all readers of the old set pointers are completed. */
+	synchronize_rcu();
+
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-static struct nft_trans_gc *nft_trans_gc_catchall(struct nft_trans_gc *gc,
-						  unsigned int gc_seq,
-						  bool sync)
+struct nft_trans_gc *nft_trans_gc_catchall_async(struct nft_trans_gc *gc,
+						 unsigned int gc_seq)
-	struct nft_set_elem_catchall *catchall, *next;
+	struct nft_set_elem_catchall *catchall;
-	struct nft_elem_priv *elem_priv;
-	list_for_each_entry_safe(catchall, next, &set->catchall_list, list) {
+	list_for_each_entry_rcu(catchall, &set->catchall_list, list) {
-		if (sync)
-			gc = nft_trans_gc_queue_sync(gc, GFP_ATOMIC);
-		else
-			gc = nft_trans_gc_queue_async(gc, gc_seq, GFP_ATOMIC);
-
+		gc = nft_trans_gc_queue_async(gc, gc_seq, GFP_ATOMIC);
-		elem_priv = catchall->elem;
-		if (sync) {
-			nft_setelem_data_deactivate(gc->net, gc->set, elem_priv);
-			nft_setelem_catchall_destroy(catchall);
-		}
-
-		nft_trans_gc_elem_add(gc, elem_priv);
+		nft_trans_gc_elem_add(gc, catchall->elem);
-struct nft_trans_gc *nft_trans_gc_catchall_async(struct nft_trans_gc *gc,
-						 unsigned int gc_seq)
-{
-	return nft_trans_gc_catchall(gc, gc_seq, false);
-}
-
-	return nft_trans_gc_catchall(gc, 0, true);
+	struct nft_set_elem_catchall *catchall, *next;
+	const struct nft_set *set = gc->set;
+	struct nft_elem_priv *elem_priv;
+	struct nft_set_ext *ext;
+
+	WARN_ON_ONCE(!lockdep_commit_lock_is_held(gc->net));
+
+	list_for_each_entry_safe(catchall, next, &set->catchall_list, list) {
+		ext = nft_set_elem_ext(set, catchall->elem);
+
+		if (!nft_set_elem_expired(ext))
+			continue;
+
+		gc = nft_trans_gc_queue_sync(gc, GFP_KERNEL);
+		if (!gc)
+			return NULL;
+
+		elem_priv = catchall->elem;
+		nft_setelem_data_deactivate(gc->net, gc->set, elem_priv);
... (truncated)
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
+read_again:
-read_again:
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
+	limit = min(priv->dma_conf.dma_rx_size - 1, (unsigned int)limit);
```

### File: `drivers/net/ethernet/broadcom/tg3.c`

**Changed lines:**
```diff
-			tp->rx_dropped++;
+			tnapi->rx_dropped++;
-	tp->tx_dropped++;
+	tnapi->tx_dropped++;
-	int err;
+	int err, i;
+
+		for (i = 0; i < TG3_IRQ_MAX_VECS; ++i) {
+			struct tg3_napi *tnapi = &tp->napi[i];
+
+			tnapi->rx_dropped = 0;
+			tnapi->tx_dropped = 0;
+		}
+	unsigned long rx_dropped;
+	unsigned long tx_dropped;
+	int i;
-	stats->rx_dropped = tp->rx_dropped;
-	stats->tx_dropped = tp->tx_dropped;
+	/* Aggregate per-queue counters. The per-queue counters are updated
+	 * by a single writer, race-free. The result computed by this loop
+	 * might not be 100% accurate (counters can be updated in the middle of
+	 * the loop) but the next tg3_get_nstats() will recompute the current
+	 * value so it is acceptable.
+	 *
+	 * Note that these counters wrap around at 4G on 32bit machines.
+	 */
+	rx_dropped = (unsigned long)(old_stats->rx_dropped);
+	tx_dropped = (unsigned long)(old_stats->tx_dropped);
+
+	for (i = 0; i < tp->irq_cnt; i++) {
+		struct tg3_napi *tnapi = &tp->napi[i];
+
+		rx_dropped += tnapi->rx_dropped;
+		tx_dropped += tnapi->tx_dropped;
+	}
+
+	stats->rx_dropped = rx_dropped;
+	stats->tx_dropped = tx_dropped;
```

### File: `drivers/net/ethernet/broadcom/tg3.h`

**Changed lines:**
```diff
+	unsigned long			rx_dropped;
+	unsigned long			tx_dropped;
-	unsigned long			rx_dropped;
-	unsigned long			tx_dropped;
```

### File: `drivers/net/ethernet/broadcom/tg3.c`

**Changed lines:**
```diff
-	if (IS_ERR(segs) || !segs)
+	if (IS_ERR(segs) || !segs) {
+		tnapi->tx_dropped++;
+	}
```

### File: `drivers/net/ethernet/amd/pds_core/adminq.c`

**Changed lines:**
```diff
-	pds_core_intr_mask(&pdsc->intr_ctrl[irq], PDS_CORE_INTR_MASK_CLEAR);
+	pds_core_intr_mask(&pdsc->intr_ctrl[qcq->intx], PDS_CORE_INTR_MASK_CLEAR);
```

### File: `drivers/net/ethernet/amd/pds_core/core.h`

**Changed lines:**
```diff
-#define PDSC_QUEUE_NAME_MAX_SZ  32
+#define PDSC_QUEUE_NAME_MAX_SZ  16
```

### File: `drivers/net/ethernet/amd/pds_core/dev.c`

**Changed lines:**
```diff
+	int n;
-	snprintf(drv.driver_ver_str, sizeof(drv.driver_ver_str),
-		 "%s %s", PDS_CORE_DRV_NAME, utsname()->release);
+	/* Catching the return quiets a Wformat-truncation complaint */
+	n = snprintf(drv.driver_ver_str, sizeof(drv.driver_ver_str),
+		     "%s %s", PDS_CORE_DRV_NAME, utsname()->release);
+	if (n > sizeof(drv.driver_ver_str))
+		dev_dbg(pdsc->dev, "release name truncated, don't care\n");
```

### File: `drivers/net/ethernet/amd/pds_core/devlink.c`

**Changed lines:**
```diff
-	char buf[16];
+	char buf[32];
```

### File: `drivers/net/ethernet/google/gve/gve_main.c`

**Changed lines:**
```diff
-		else
+		else if (budget)
+	if (!budget)
+		return 0;
+
+	if (!budget)
+		return 0;
+
```

### File: `drivers/net/ethernet/google/gve/gve_rx.c`

**Changed lines:**
```diff
-	/* If budget is 0, do all the work */
-	if (budget == 0)
-		budget = INT_MAX;
-
```

### File: `drivers/net/ethernet/google/gve/gve_tx.c`

**Changed lines:**
```diff
-	/* If budget is 0, do all the work */
-	if (budget == 0)
-		budget = INT_MAX;
-
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
+#define MPTCP_MAX_GSO_SIZE (GSO_LEGACY_MAX_SIZE - (MAX_TCP_HEADER + 1))
+
+	if (unlikely(ssk->sk_gso_max_size > MPTCP_MAX_GSO_SIZE))
+		ssk->sk_gso_max_size = MPTCP_MAX_GSO_SIZE;
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
-		/* be sure to set the current sk state before tacking actions
-		 * depending on sk_state, that is processing MPTCP_ERROR_REPORT
+		/* be sure to set the current sk state before taking actions
+		 * depending on sk_state (MPTCP_ERROR_REPORT)
+		 * On sk release avoid actions depending on the first subflow
-		if (__test_and_clear_bit(MPTCP_CONNECTED, &msk->cb_flags))
+		if (__test_and_clear_bit(MPTCP_CONNECTED, &msk->cb_flags) && msk->first)
```

### File: `net/mptcp/pm_netlink.c`

**Changed lines:**
```diff
-		remove_anno_list_by_saddr(msk, &entry->addr);
-		if (alist.nr < MPTCP_RM_IDS_MAX)
+		if ((remove_anno_list_by_saddr(msk, &entry->addr) ||
+		     lookup_subflow_by_saddr(&msk->conn_list, &entry->addr)) &&
+		    alist.nr < MPTCP_RM_IDS_MAX)
```

### File: `net/mptcp/sockopt.c`

**Changed lines:**
```diff
+		bool slow;
+		slow = lock_sock_fast(ssk);
+		unlock_sock_fast(ssk, slow);
```

### File: `tools/testing/selftests/net/mptcp/mptcp_join.sh`

**Changed lines:**
```diff
-		chk_join_nr 0 0 0
+		chk_join_nr 0 0 0 0 0 0 1
```

### File: `net/ncsi/ncsi-aen.c`

**Changed lines:**
```diff
-	if (had_link)
-		netif_carrier_off(ndp->ndev.dev);
-	else
-		netif_carrier_on(ndp->ndev.dev);
-
```

### File: `Documentation/devicetree/bindings/net/ethernet-controller.yaml`

**Changed lines:**
```diff
-            RGMII Receive Clock Delay defined in pico seconds.This is used for
+            RGMII Receive Clock Delay defined in pico seconds. This is used for
-            RGMII Transmit Clock Delay defined in pico seconds.This is used for
+            RGMII Transmit Clock Delay defined in pico seconds. This is used for
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
-	snprintf(res, IFNAMSIZ, name, i);
+	/* 'res' and 'name' could overlap, use 'buf' as an intermediate buffer */
+	strscpy(buf, name, IFNAMSIZ);
+	snprintf(res, IFNAMSIZ, buf, i);
```

### File: `include/linux/bpf.h`

**Changed lines:**
```diff
-extern bool bpf_global_ma_set, bpf_global_percpu_ma_set;
+extern bool bpf_global_ma_set;
```

### File: `kernel/bpf/core.c`

**Changed lines:**
```diff
-struct bpf_mem_alloc bpf_global_ma, bpf_global_percpu_ma;
-bool bpf_global_ma_set, bpf_global_percpu_ma_set;
+struct bpf_mem_alloc bpf_global_ma;
+bool bpf_global_ma_set;
-	ret = bpf_mem_alloc_init(&bpf_global_percpu_ma, 0, true);
-	bpf_global_percpu_ma_set = !ret;
-	return !bpf_global_ma_set || !bpf_global_percpu_ma_set;
+	return ret;
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
+#include <linux/bpf_mem_alloc.h>
+struct bpf_mem_alloc bpf_global_percpu_ma;
+static bool bpf_global_percpu_ma_set;
+
+static DEFINE_MUTEX(bpf_percpu_ma_lock);
-				if (meta.func_id == special_kfunc_list[KF_bpf_percpu_obj_new_impl] && !bpf_global_percpu_ma_set)
-					return -ENOMEM;
+				if (meta.func_id == special_kfunc_list[KF_bpf_percpu_obj_new_impl]) {
+					if (!bpf_global_percpu_ma_set) {
+						mutex_lock(&bpf_percpu_ma_lock);
+						if (!bpf_global_percpu_ma_set) {
+							err = bpf_mem_alloc_init(&bpf_global_percpu_ma, 0, true);
+							if (!err)
+								bpf_global_percpu_ma_set = true;
+						}
+						mutex_unlock(&bpf_percpu_ma_lock);
+						if (err)
+							return err;
+					}
+				}
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/dr_send.c`

**Changed lines:**
```diff
-	u32 max_send_sge;
-static int dr_qp_get_args_update_send_wqe_size(struct dr_qp_init_attr *attr)
-{
-	return roundup_pow_of_two(sizeof(struct mlx5_wqe_ctrl_seg) +
-				  sizeof(struct mlx5_wqe_flow_update_ctrl_seg) +
-				  sizeof(struct mlx5_wqe_header_modify_argument_update_seg));
-}
-
-/* We calculate for specific RC QP with the required functionality */
-static int dr_qp_calc_rc_send_wqe(struct dr_qp_init_attr *attr)
-{
-	int update_arg_size;
-	int inl_size = 0;
-	int tot_size;
-	int size;
-
-	update_arg_size = dr_qp_get_args_update_send_wqe_size(attr);
-
-	size = sizeof(struct mlx5_wqe_ctrl_seg) +
-	       sizeof(struct mlx5_wqe_raddr_seg);
-	inl_size = size + ALIGN(sizeof(struct mlx5_wqe_inline_seg) +
-				DR_STE_SIZE, 16);
-
-	size += attr->max_send_sge * sizeof(struct mlx5_wqe_data_seg);
-
-	size = max(size, update_arg_size);
-
-	tot_size = max(size, inl_size);
-
-	return ALIGN(tot_size, MLX5_SEND_WQE_BB);
-}
-
-	int wqe_size;
-	wqe_size = dr_qp_calc_rc_send_wqe(attr);
-	dr_qp->max_inline_data = min(wqe_size -
-				     (sizeof(struct mlx5_wqe_ctrl_seg) +
-				      sizeof(struct mlx5_wqe_raddr_seg) +
-				      sizeof(struct mlx5_wqe_inline_seg)),
-				     (2 * MLX5_SEND_WQE_BB -
-				      (sizeof(struct mlx5_wqe_ctrl_seg) +
-				       sizeof(struct mlx5_wqe_raddr_seg) +
-				       sizeof(struct mlx5_wqe_inline_seg))));
-static int dr_set_data_inl_seg(struct mlx5dr_qp *dr_qp,
-			       struct dr_data_seg *data_seg, void *wqe)
-{
-	int inline_header_size = sizeof(struct mlx5_wqe_ctrl_seg) +
-				sizeof(struct mlx5_wqe_raddr_seg) +
-				sizeof(struct mlx5_wqe_inline_seg);
-	struct mlx5_wqe_inline_seg *seg;
-	int left_space;
... (truncated)
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/eq.c`

**Changed lines:**
```diff
+	int cpu;
+	cpu = cpumask_first(mlx5_irq_get_affinity_mask(irq));
+	cpumask_clear_cpu(cpu, &table->used_cpus);
+	struct mlx5_irq_pool *pool = mlx5_irq_pool_get(dev);
+	struct irq_affinity_desc af_desc = {};
-	irq = mlx5_irq_affinity_irq_request_auto(dev, &table->used_cpus, vecidx);
-	if (IS_ERR(irq)) {
-		/* In case SF irq pool does not exist, fallback to the PF irqs*/
-		if (PTR_ERR(irq) == -ENOENT)
-			return comp_irq_request_pci(dev, vecidx);
+	/* In case SF irq pool does not exist, fallback to the PF irqs*/
+	if (!mlx5_irq_pool_is_sf_pool(pool))
+		return comp_irq_request_pci(dev, vecidx);
+	af_desc.is_managed = 1;
+	cpumask_copy(&af_desc.mask, cpu_online_mask);
+	cpumask_andnot(&af_desc.mask, &af_desc.mask, &table->used_cpus);
+	irq = mlx5_irq_affinity_request(pool, &af_desc);
+	if (IS_ERR(irq))
-	}
+
+	cpumask_or(&table->used_cpus, &table->used_cpus, mlx5_irq_get_affinity_mask(irq));
+	mlx5_core_dbg(pool->dev, "IRQ %u mapped to cpu %*pbl, %u EQs on this irq\n",
+		      pci_irq_vector(dev->pdev, mlx5_irq_get_index(irq)),
+		      cpumask_pr_args(mlx5_irq_get_affinity_mask(irq)),
+		      mlx5_irq_read_locked(irq) / MLX5_EQ_REFS_PER_IRQ);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/irq_affinity.c`

**Changed lines:**
```diff
-
-/**
- * mlx5_irq_affinity_irq_request_auto - request one IRQ for mlx5 device.
- * @dev: mlx5 device that is requesting the IRQ.
- * @used_cpus: cpumask of bounded cpus by the device
- * @vecidx: vector index to request an IRQ for.
- *
- * Each IRQ is bounded to at most 1 CPU.
- * This function is requesting an IRQ according to the default assignment.
- * The default assignment policy is:
- * - request the least loaded IRQ which is not bound to any
- *   CPU of the previous IRQs requested.
- *
- * On success, this function updates used_cpus mask and returns an irq pointer.
- * In case of an error, an appropriate error pointer is returned.
- */
-struct mlx5_irq *mlx5_irq_affinity_irq_request_auto(struct mlx5_core_dev *dev,
-						    struct cpumask *used_cpus, u16 vecidx)
-{
-	struct mlx5_irq_pool *pool = mlx5_irq_pool_get(dev);
-	struct irq_affinity_desc af_desc = {};
-	struct mlx5_irq *irq;
-
-	if (!mlx5_irq_pool_is_sf_pool(pool))
-		return ERR_PTR(-ENOENT);
-
-	af_desc.is_managed = 1;
-	cpumask_copy(&af_desc.mask, cpu_online_mask);
-	cpumask_andnot(&af_desc.mask, &af_desc.mask, used_cpus);
-	irq = mlx5_irq_affinity_request(pool, &af_desc);
-
-	if (IS_ERR(irq))
-		return irq;
-
-	cpumask_or(used_cpus, used_cpus, mlx5_irq_get_affinity_mask(irq));
-	mlx5_core_dbg(pool->dev, "IRQ %u mapped to cpu %*pbl, %u EQs on this irq\n",
-		      pci_irq_vector(dev->pdev, mlx5_irq_get_index(irq)),
-		      cpumask_pr_args(mlx5_irq_get_affinity_mask(irq)),
-		      mlx5_irq_read_locked(irq) / MLX5_EQ_REFS_PER_IRQ);
-
-	return irq;
-}
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/steering/dr_action.c`

**Changed lines:**
```diff
-	return (MLX5_CAP_ESW_FLOWTABLE(dev, fdb_multi_path_any_table_limit_regc) ||
+	return (MLX5_CAP_GEN(dev, steering_format_version) < MLX5_STEERING_FORMAT_CONNECTX_6DX ||
+		MLX5_CAP_ESW_FLOWTABLE(dev, fdb_multi_path_any_table_limit_regc) ||
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/lib/clock.c`

**Changed lines:**
```diff
-	return mlx5_ptp_adjtime(ptp, delta);
+	struct mlx5_clock *clock = container_of(ptp, struct mlx5_clock, ptp_info);
+	struct mlx5_core_dev *mdev;
+
+	mdev = container_of(clock, struct mlx5_core_dev, clock);
+
+	return mlx5_ptp_adjtime_real_time(mdev, delta);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/tc_tun.c`

**Changed lines:**
```diff
-	e->encap_size = ipv4_encap_size;
-	e->encap_header = encap_header;
-
+	e->encap_size = ipv4_encap_size;
+	e->encap_header = encap_header;
-	e->encap_size = ipv6_encap_size;
-	e->encap_header = encap_header;
-
+	e->encap_size = ipv6_encap_size;
+	e->encap_header = encap_header;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/tc_tun.c`

**Changed lines:**
```diff
-	e->encap_size = ipv4_encap_size;
-	kfree(e->encap_header);
-	e->encap_header = encap_header;
-
-		goto release_neigh;
+		goto free_encap;
+	e->encap_size = ipv4_encap_size;
+	kfree(e->encap_header);
+	e->encap_header = encap_header;
+
-	e->encap_size = ipv6_encap_size;
-	kfree(e->encap_header);
-	e->encap_header = encap_header;
-
-		goto release_neigh;
+		goto free_encap;
+	e->encap_size = ipv6_encap_size;
+	kfree(e->encap_header);
+	e->encap_header = encap_header;
+
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tc.c`

**Changed lines:**
```diff
-	OFFLOAD(IP_DSCP, 16,  0xc00f, ip6, 0, ip_dscp),
+	OFFLOAD(IP_DSCP, 16,  0x0fc0, ip6, 0, ip_dscp),
-static unsigned long mask_to_le(unsigned long mask, int size)
+static u32 mask_field_get(void *mask, struct mlx5_fields *f)
-	__be32 mask_be32;
-	__be16 mask_be16;
-
-	if (size == 32) {
-		mask_be32 = (__force __be32)(mask);
-		mask = (__force unsigned long)cpu_to_le32(be32_to_cpu(mask_be32));
-	} else if (size == 16) {
-		mask_be32 = (__force __be32)(mask);
-		mask_be16 = *(__be16 *)&mask_be32;
-		mask = (__force unsigned long)cpu_to_le16(be16_to_cpu(mask_be16));
+	switch (f->field_bsize) {
+	case 32:
+		return be32_to_cpu(*(__be32 *)mask) & f->field_mask;
+	case 16:
+		return be16_to_cpu(*(__be16 *)mask) & (u16)f->field_mask;
+	default:
+		return *(u8 *)mask & (u8)f->field_mask;
+}
-	return mask;
+static void mask_field_clear(void *mask, struct mlx5_fields *f)
+{
+	switch (f->field_bsize) {
+	case 32:
+		*(__be32 *)mask &= ~cpu_to_be32(f->field_mask);
+		break;
+	case 16:
+		*(__be16 *)mask &= ~cpu_to_be16((u16)f->field_mask);
+		break;
+	default:
+		*(u8 *)mask &= ~(u8)f->field_mask;
+		break;
+	}
-	u32 *s_masks_p, *a_masks_p, s_mask, a_mask;
-	unsigned long mask, field_mask;
+	void *s_masks_p, *a_masks_p;
+	unsigned long mask;
+	u32 s_mask, a_mask;
-		/* avoid seeing bits set from previous iterations */
-		s_mask = 0;
-		a_mask = 0;
-
-		s_mask = *s_masks_p & f->field_mask;
-		a_mask = *a_masks_p & f->field_mask;
+		s_mask = mask_field_get(s_masks_p, f);
+		a_mask = mask_field_get(a_masks_p, f);
-			*s_masks_p &= ~f->field_mask;
... (truncated)
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/eswitch_offloads.c`

**Changed lines:**
```diff
-	if (rep->vport == MLX5_VPORT_UPLINK && on_esw->offloads.ft_ipsec_tx_pol) {
+	if (rep->vport == MLX5_VPORT_UPLINK &&
+	    on_esw == from_esw && on_esw->offloads.ft_ipsec_tx_pol) {
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tx.c`

**Changed lines:**
```diff
-	dev_kfree_skb_any(skb);
+	dev_kfree_skb_any(skb);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_tx.c`

**Changed lines:**
```diff
-		mlx5e_ptpsq_track_metadata(sq->ptpsq, metadata_index);
+		mlx5e_ptpsq_track_metadata(sq->ptpsq, metadata_index);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/ptp.c`

**Changed lines:**
```diff
+				    u8 *md_buff,
+				    u8 *md_buff_sz,
-	mlx5e_ptp_metadata_fifo_push(&ptpsq->metadata_freelist, metadata_id);
+	md_buff[*md_buff_sz++] = metadata_id;
-static bool mlx5e_ptp_poll_ts_cq(struct mlx5e_cq *cq, int budget)
+static bool mlx5e_ptp_poll_ts_cq(struct mlx5e_cq *cq, int napi_budget)
-	struct mlx5_cqwq *cqwq = &cq->wq;
+	int budget = min(napi_budget, MLX5E_TX_CQ_POLL_BUDGET);
+	u8 metadata_buff[MLX5E_TX_CQ_POLL_BUDGET];
+	u8 metadata_buff_sz = 0;
+	struct mlx5_cqwq *cqwq;
+	cqwq = &cq->wq;
+
-		mlx5e_ptp_handle_ts_cqe(ptpsq, cqe, budget);
+		mlx5e_ptp_handle_ts_cqe(ptpsq, cqe,
+					metadata_buff, &metadata_buff_sz, napi_budget);
+	while (metadata_buff_sz > 0)
+		mlx5e_ptp_metadata_fifo_push(&ptpsq->metadata_freelist,
+					     metadata_buff[--metadata_buff_sz]);
+
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/pci_irq.c`

**Changed lines:**
```diff
-	char name[MLX5_MAX_IRQ_NAME];
+	char name[MLX5_MAX_IRQ_FORMATTED_NAME];
-	snprintf(irq->name, MLX5_MAX_IRQ_NAME,
-		 "%s@pci:%s", name, pci_name(dev->pdev));
+	snprintf(irq->name, MLX5_MAX_IRQ_FORMATTED_NAME,
+		 MLX5_IRQ_NAME_FORMAT_STR, name, pci_name(dev->pdev));
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/pci_irq.h`

**Changed lines:**
```diff
+#define MLX5_IRQ_NAME_FORMAT_STR ("%s@pci:%s")
+#define MLX5_MAX_IRQ_FORMATTED_NAME \
+	(MLX5_MAX_IRQ_NAME + sizeof(MLX5_IRQ_NAME_FORMAT_STR))
-Wformat-truncation with W=1. Looking closely, It doesn't need to be 255B,
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en/reporter_rx.c`

**Changed lines:**
```diff
-	char icosq_str[MLX5E_REPORTER_PER_Q_MAX_LEN] = {};
+	char icosq_str[32] = {};
-		 "RX timeout on channel: %d, %sRQ: 0x%x, CQ: 0x%x",
+		 "RX timeout on channel: %d, %s RQ: 0x%x, CQ: 0x%x",
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_ethtool.c`

**Changed lines:**
```diff
+	int count;
-	snprintf(drvinfo->fw_version, sizeof(drvinfo->fw_version),
-		 "%d.%d.%04d (%.16s)",
-		 fw_rev_maj(mdev), fw_rev_min(mdev), fw_rev_sub(mdev),
-		 mdev->board_id);
+	count = snprintf(drvinfo->fw_version, sizeof(drvinfo->fw_version),
+			 "%d.%d.%04d (%.16s)", fw_rev_maj(mdev),
+			 fw_rev_min(mdev), fw_rev_sub(mdev), mdev->board_id);
+	if (count == sizeof(drvinfo->fw_version))
+		snprintf(drvinfo->fw_version, sizeof(drvinfo->fw_version),
+			 "%d.%d.%04d", fw_rev_maj(mdev),
+			 fw_rev_min(mdev), fw_rev_sub(mdev));
+
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_rep.c`

**Changed lines:**
```diff
+	int count;
-	snprintf(drvinfo->fw_version, sizeof(drvinfo->fw_version),
-		 "%d.%d.%04d (%.16s)",
-		 fw_rev_maj(mdev), fw_rev_min(mdev),
-		 fw_rev_sub(mdev), mdev->board_id);
+	count = snprintf(drvinfo->fw_version, sizeof(drvinfo->fw_version),
+			 "%d.%d.%04d (%.16s)", fw_rev_maj(mdev),
+			 fw_rev_min(mdev), fw_rev_sub(mdev), mdev->board_id);
+	if (count == sizeof(drvinfo->fw_version))
+		snprintf(drvinfo->fw_version, sizeof(drvinfo->fw_version),
+			 "%d.%d.%04d", fw_rev_maj(mdev),
+			 fw_rev_min(mdev), fw_rev_sub(mdev));
```

### File: `include/net/tc_act/tc_ct.h`

**Changed lines:**
```diff
+static inline struct nf_conntrack_helper *tcf_ct_helper(const struct tc_action *a)
+{
+	return to_ct_params(a)->helper;
+}
+
+static inline struct nf_conntrack_helper *tcf_ct_helper(const struct tc_action *a)
+{
+	return NULL;
+}
```

### File: `net/sched/act_ct.c`

**Changed lines:**
```diff
+		if (tcf_ct_helper(act))
+			return -EOPNOTSUPP;
+
```

### File: `drivers/net/macvlan.c`

**Changed lines:**
```diff
-		if (change & IFF_PROMISC)
+		if (!macvlan_passthru(vlan->port) && change & IFF_PROMISC)
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ec462100ef9142344ddbf86f2c3008b97acddbe

### Commit Message
```
[PATCH 1/3] parisc: get rid of private asm/unaligned.h

Declarations local to arch/*/kernel/*.c are better off *not* in a public
header - arch/parisc/kernel/unaligned.h is just fine for those
bits.

With that done parisc asm/unaligned.h is reduced to include
of asm-generic/unaligned.h and can be removed - unaligned.h is in
mandatory-y in include/asm-generic/Kbuild.

Acked-by: Helge Deller <deller@gmx.de>
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 arch/parisc/include/asm/unaligned.h | 11 -----------
 arch/parisc/kernel/traps.c          |  2 ++
 arch/parisc/kernel/unaligned.c      |  1 +
 arch/parisc/kernel/unaligned.h      |  3 +++
 4 files changed, 6 insertions(+), 11 deletions(-)
 delete mode 100644 arch/parisc/include/asm/unaligned.h
 create mode 100644 arch/parisc/kernel/unaligned.h
```

### File: `arch/parisc/include/asm/unaligned.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0 */
-#ifndef _ASM_PARISC_UNALIGNED_H
-#define _ASM_PARISC_UNALIGNED_H
-
-#include <asm-generic/unaligned.h>
-
-struct pt_regs;
-void handle_unaligned(struct pt_regs *regs);
-int check_unaligned(struct pt_regs *regs);
-
-#endif /* _ASM_PARISC_UNALIGNED_H */
```

### File: `arch/parisc/kernel/traps.c`

**Changed lines:**
```diff
+#include "unaligned.h"
+
```

### File: `arch/parisc/kernel/unaligned.c`

**Changed lines:**
```diff
+#include "unaligned.h"
```

### File: `arch/parisc/kernel/unaligned.h`

**Changed lines:**
```diff
+struct pt_regs;
+void handle_unaligned(struct pt_regs *regs);
+int check_unaligned(struct pt_regs *regs);
- it relied upon the users having pulled asm/unaligned.h before asm/mmu.h
```

### File: `arch/arc/include/asm/mmu.h`

**Changed lines:**
```diff
+struct pt_regs;
```

### File: `arch/arc/include/asm/unaligned.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-/*
- * Copyright (C) 2004, 2007-2010, 2011-2012 Synopsys, Inc. (www.synopsys.com)
- */
-
-#ifndef _ASM_ARC_UNALIGNED_H
-#define _ASM_ARC_UNALIGNED_H
-
-/* ARC700 can't handle unaligned Data accesses. */
-
-#include <asm-generic/unaligned.h>
-#include <asm/ptrace.h>
-
-#ifdef CONFIG_ARC_EMUL_UNALIGNED
-int misaligned_fixup(unsigned long address, struct pt_regs *regs,
-		     struct callee_regs *cregs);
-#else
-static inline int
-misaligned_fixup(unsigned long address, struct pt_regs *regs,
-		 struct callee_regs *cregs)
-{
-	/* Not fixed */
-	return 1;
-}
-#endif
-
-#endif /* _ASM_ARC_UNALIGNED_H */
```

### File: `arch/arc/kernel/traps.c`

**Changed lines:**
```diff
+#include "unaligned.h"
```

### File: `arch/arc/kernel/unaligned.c`

**Changed lines:**
```diff
+#include "unaligned.h"
```

### File: `arch/arc/kernel/unaligned.h`

**Changed lines:**
```diff
+struct pt_regs;
+struct callee_regs;
+
+#ifdef CONFIG_ARC_EMUL_UNALIGNED
+int misaligned_fixup(unsigned long address, struct pt_regs *regs,
+		     struct callee_regs *cregs);
+#else
+static inline int
+misaligned_fixup(unsigned long address, struct pt_regs *regs,
+		 struct callee_regs *cregs)
+{
+	/* Not fixed */
+	return 1;
+}
+#endif
+
```

### File: `Documentation/arch/arm/mem_alignment.rst`

**Changed lines:**
```diff
-are better to use the macros provided by include/asm/unaligned.h.  The
+are better to use the macros provided by include/linux/unaligned.h.  The
```

### File: `Documentation/core-api/unaligned-memory-access.rst`

**Changed lines:**
```diff
-put_unaligned() macros provided by the <asm/unaligned.h> header file.
+put_unaligned() macros provided by the <linux/unaligned.h> header file.
```

### File: `Documentation/translations/zh_CN/core-api/unaligned-memory-access.rst`

**Changed lines:**
```diff
-避免非对齐访问的最简单方法是使用<asm/unaligned.h>头文件提供的get_unaligned()和
+避免非对齐访问的最简单方法是使用<linux/unaligned.h>头文件提供的get_unaligned()和
```

### File: `arch/alpha/kernel/traps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arc/include/asm/io.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arc/kernel/traps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arc/kernel/unwind.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/aes-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/crc32-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/ghash-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/poly1305-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/sha2-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/include/asm/uaccess.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/mm/alignment.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/aes-ce-ccm-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/aes-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/ghash-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/poly1305-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha1-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha2-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha3-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha512-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sm3-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sm3-neon-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/loongarch/crypto/crc32-loongarch.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/microblaze/include/asm/flat.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/mips/boot/compressed/decompress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/mips/crypto/crc32-mips.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/mips/crypto/poly1305-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/nios2/kernel/misaligned.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/parisc/boot/compressed/misc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/parisc/kernel/traps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/parisc/kernel/unaligned.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/powerpc/crypto/aes-gcm-p10-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/powerpc/crypto/poly1305-p10-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/powerpc/platforms/pseries/papr_scm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sh/include/asm/flat.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sh/kernel/dwarf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sh/kernel/module.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sparc/crypto/crc32c_glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/um/drivers/virt-pci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/um/include/asm/uaccess.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/x86/crypto/camellia_glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/x86/crypto/ghash-clmulni-intel_glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/x86/lib/insn.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h> /* __ignore_sync_check__ */
+#include <linux/unaligned.h> /* __ignore_sync_check__ */
```

### File: `arch/xtensa/include/asm/flat.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `block/partitions/ldm.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `block/partitions/msdos.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `block/t10-pi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/aes_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/blake2b_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/blowfish_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/camellia_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/cast5_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/cast6_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/chacha_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/crc32_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/crc32c_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/crc64_rocksoft_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/ecc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/michael_mic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/nhpoly1305.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/poly1305_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/polyval-generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/serpent_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sha256_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sha3_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sha512_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm3_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm4_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/twofish_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/vmac.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/xxhash_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/apei/apei-base.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/apei/einj-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/battery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/cppc_acpi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ata/libata-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ata/libata-sata.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ata/libata-scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/auxdisplay/ht16k33.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/base/regmap/regmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/aoe/aoecmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/aoe/aoenet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/drbd/drbd_nl.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/pktcdvd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/ath3k.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btbcm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btintel.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btintel_pcie.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btmtk.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btmtksdio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btmtkuart.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btnxpuart.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btrsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btrtl.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btusb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/h4_recv.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_bcm4377.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_bcsp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_h4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_nokia.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_qca.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_vhci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/char/tpm/tpm2-sessions.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/char/tpm/tpm2-space.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/clk/clk-si5341.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/comedi/drivers/usbduxsigma.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/counter/104-quad-8.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/counter/i8254.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cpufreq/cppc_cpufreq.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/allwinner/sun4i-ss/sun4i-ss-hash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/caam/caamalg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/caam/caamalg_qi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/caam/caamalg_qi2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/inside-secure/safexcel_cipher.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/rockchip/rk3288_crypto_ahash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/stm32/stm32-crc32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/core/mbox.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/core/trace.h`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/pci.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/pmem.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/security.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firewire/net.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/arm_scmi/common.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/arm_scmi/protocols.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/dmi_scan.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/fdtparams.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/libstub/riscv-stub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/libstub/riscv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/libstub/zboot.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/fpga/microchip-spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/fsi/fsi-occ.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/amd/amdgpu/atom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/cadence/cdns-mhdp8546-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/cadence/cdns-mhdp8546-hdcp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/samsung-dsim.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/sil-sii8620.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/tc358775.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/ti-sn65dsi86.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/i915/display/intel_dsi_vbt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/nouveau/include/nvif/os.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/radeon/atom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/udl/udl_transfer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/greybus/es2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/greybus/gb-beagleplay.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-alps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-goodix-spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-google-hammer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-kye.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-letsketch.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-logitech-dj.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-logitech-hidpp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-nintendo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-playstation.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-sony.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-uclogic-params.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-uclogic-rdesc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/i2c-hid/i2c-hid-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/surface-hid/surface_hid.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/surface-hid/surface_hid_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/surface-hid/surface_kbd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/usbhid/hid-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/wacom.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/adt7310.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/aquacomputer_d5next.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/asus-ec-sensors.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/asus_rog_ryujin.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/dell-smm-hwmon.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/gigabyte_waterforce.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/nzxt-kraken2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/nzxt-kraken3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/nzxt-smart2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/occ/common.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/occ/p8_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/i2c/busses/i2c-nvidia-gpu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/adxl355_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/adxl367.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/adxl380.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/bma400_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/bmi088-accel-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/dmard09.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/sca3300.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ad4130.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ad_sigma_delta.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/axp20x_adc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/intel_mrfld_adc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ltc2497.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/max11100.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/max11410.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/mcp3422.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/mcp3911.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/mt6360-adc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/pac1921.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/pac1934.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/qcom-spmi-rradc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-ads124s08.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-ads1298.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-ads131e08.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-tsc2046.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/addac/ad74115.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/addac/ad74413r.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/amplifiers/ada4250.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/cdc/ad7746.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/bme680_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/pms7003.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/scd30_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/scd30_serial.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/scd4x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/sps30_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/common/st_sensors/st_sensors_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad3552r.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5064.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5446.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5449.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5593r.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5624r_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5766.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad7293.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ltc2632.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/mcp4821.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/adf4377.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/admv1013.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/admv1014.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/admv4420.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/adrf6780.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/gyro/adis16130.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/health/afe4403.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/humidity/ens210.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/humidity/hdc3020.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/imu/adis.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/imu/bmi323/bmi323_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/apds9306.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/gp2ap020a00f.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/ltr390.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/ltrf216a.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/si1133.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/tsl2591.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/zopt2201.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/magnetometer/rm3100-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/magnetometer/yamaha-yas530.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/bmp280-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/dlhl60d.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/hp206c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/hsc030pa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/mprls0025pa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/ms5611_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/ms5611_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/sdp500.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/st_pressure_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/zpa2326.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/aw96103.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/cros_ec_mkbp_proximity.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/hx9023s.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/irsd200.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/temperature/ltc2983.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/temperature/max31856.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/temperature/max31865.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/adafruit-seesaw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/adc-joystick.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/iforce/iforce-main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/iforce/iforce-packets.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/spaceball.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/keyboard/applespi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/keyboard/cros_ec_keyb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/misc/ims-pcu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/misc/iqs7222.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/cyapa_gen3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/cyapa_gen5.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/cyapa_gen6.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/elan_i2c_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/elan_i2c_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/elantech.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/rmi4/rmi_f01.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/rmi4/rmi_f34.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/rmi4/rmi_f34v7.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/tablet/aiptek.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/tablet/kbtab.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/ads7846.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/atmel_mxt_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/chipone_icn8505.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/cy8ctma140.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/cyttsp5.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/edt-ft5x06.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/eeti_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/elants_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/exc3000.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/goodix.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/goodix_berlin_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/goodix_berlin_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/hideep.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/hycon-hy46xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/hynitron_cstxxx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/ili210x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/ilitek_ts_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/iqs5xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/iqs7211.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/melfas_mip4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/novatek-nvt-ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/pixcir_i2c_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/raydium_i2c_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/s6sy761.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/silead.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/sis_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/surface3_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/wacom_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/wdt87xx_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/zet6223.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/zforce_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/isdn/hardware/mISDN/avmfritz.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/leds/rgb/leds-mt6370-rgb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/macintosh/adb-iop.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/md/dm-crypt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/md/dm-vdo/murmurhash3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/md/dm-vdo/numeric.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/dvb-frontends/mxl5xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ccs/ccs-reg-access.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/hi556.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/hi846.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/hi847.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx208.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx258.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx290.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx319.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx334.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx335.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx355.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx412.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ir-kbd-i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/og01a1b.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov01a10.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov08x40.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov2740.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov5670.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov5675.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov8856.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov8858.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov9282.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov9734.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/thp7312.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/vgxy61.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/pci/bt8xx/bttv-cards.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/chips-media/coda/coda-jpeg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/renesas/rcar_jpu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/hantro_g1_mpeg2_dec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/hantro_h1_jpeg_enc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/rockchip_vpu2_hw_jpeg_enc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/rockchip_vpu2_hw_mpeg2_dec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/radio/radio-raremono.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/radio/si470x/radio-si470x.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/rc/ir_toy.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/rc/redrat3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/tuners/xc2028.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/tuners/xc4000.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/usb/dvb-usb/m920x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/usb/uvc/uvc_driver.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/usb/uvc/uvc_video.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/v4l2-core/v4l2-cci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/v4l2-core/v4l2-jpeg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/memstick/host/rtsx_usb_ms.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/gateworks-gsc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/iqs62x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/ntxec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/rave-sp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/si476x-cmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/altera-stapl/altera.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/bcm-vk/bcm_vk_sg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/cardreader/rtsx_pcr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/lattice-ecp3-config.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/mei/platform-vsc.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/mei/vsc-fw-loader.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/atmel-mci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/mmc_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/mvsdio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/rtsx_pci_sdmmc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/rtsx_usb_sdmmc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mtd/nand/raw/intel-nand-controller.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mtd/nand/raw/marvell_nand.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-regmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-ring.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-tx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/etas_es58x/es581_4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/etas_es58x/es58x_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/etas_es58x/es58x_fd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/f81604.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/mcba_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/peak_usb/pcan_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/dsa/b53/b53_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/dsa/microchip/ksz_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/adi/adin1110.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp_ethtool.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/broadcom/genet/bcmgenet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/de2104x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/tulip.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/tulip_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/freescale/enetc/enetc_pf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/intel/e100.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/intel/ice/ice_fw_update.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/mediatek/mtk_wed_mcu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/meta/fbnic/fbnic_devlink.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/crypto/ipsec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp6000_pcie.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_cppcore.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_cpplib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_hwinfo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_nsp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_rtsym.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/packetengines/hamachi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/packetengines/yellowfin.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/realtek/r8169_main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/smsc/smsc9420.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ieee802154/cc2520.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/mctp/mctp-i3c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/air_en8811h.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/aquantia/aquantia_firmware.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/bcm-phy-ptp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/mscc/mscc_ptp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_async.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_deflate.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_mppe.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_synctty.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/slip/slhc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/usb/net1080.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/usb/sierra_net.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/base.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/mac80211-ops.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/pcu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/phy.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/reset.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath6kl/htc_mbox.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/ar9003_eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/debug.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/eeprom_4k.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/eeprom_9287.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/eeprom_def.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/hif_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/hw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/carl9170/mac.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/hw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/key.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/b43/main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/b43legacy/main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/fweh.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/pcie.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/sdio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/xtlv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlegacy/3945.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlegacy/4965.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlwifi/dvm/led.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlwifi/dvm/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlwifi/mvm/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/marvell/libertas/cfg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/marvell/libertas/cmdresp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/marvell/mwifiex/cmdevt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt76/mt76x0/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt76/mt76x02_eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt76/mt76x2/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt7601u/dma.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt7601u/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/purelifi/plfxlc/usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/zydas/zd1211rw/zd_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/nfcmrvl/fw_dnld.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/nxp-nci/firmware.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/nxp-nci/i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/pn544/i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/common/auth.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/auth.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/hwmon.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/pr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/rdma.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/trace.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/admin-cmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/auth.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/rdma.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/trace.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/pci/vpd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/pcmcia/cistpl.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/peci/controller/peci-aspeed.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/peci/request.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/arm64/acer-aspire1-ec.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/chrome/cros_ec_proto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/chrome/cros_ec_proto_test.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/chrome/wilco_ec/properties.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/cznic/turris-omnia-mcu-gpio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/cznic/turris-omnia-mcu.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_msgb.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_packet_layer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_parser.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_request_layer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/trace.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface3_power.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface_acpi_notify.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface_aggregator_tabletsw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface_platform_profile.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/asus-tf103c-dock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/dell/dell-wmi-ddv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/msi-wmi-platform.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/quickstart.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/axp288_fuel_gauge.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/bq27xxx_battery_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/cros_peripheral_charger.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/max1720x_battery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/rk817_charger.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/surface_battery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/surface_charger.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ptp/ptp_clockmatrix.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ptp/ptp_fc3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/rtc/rtc-max31335.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/rtc/rtc-pm8xxx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/aacraid/aachba.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/csiostor/csio_lnode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/csiostor/csio_scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/lunmgt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/superpipe.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/vlun.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/device_handler/scsi_dh_alua.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/hpsa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/ipr.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_disc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_elsct.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_encode.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_lport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_rport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libiscsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libsas/sas_expander.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/lpfc/lpfc_nvme.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/lpfc/lpfc_nvmet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/lpfc/lpfc_scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/megaraid/megaraid_sas_base.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mpi3mr/mpi3mr.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mpt3sas/mpt3sas_scsih.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mpt3sas/mpt3sas_warpdrive.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mvsas/mv_sas.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/myrb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/myrs.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/qla2xxx/qla_dsd.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/qla2xxx/qla_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/qla2xxx/tcm_qla2xxx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_common.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_debug.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_error.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_lib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_proto_test.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_scan.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_trace.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsicam.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/sd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/sd_zbc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/ses.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/smartpqi/smartpqi_init.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/smartpqi/smartpqi_sas_transport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/smartpqi/smartpqi_sis.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/sr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/st.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/soc/qcom/socinfo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-airoha-snfi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-dln2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-npcm-pspi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-orion.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-rpc-if.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-sh-msiof.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-uniphier.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-xcomm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/media/av7110/av7110.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8192e/rtl819x_BAProc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_ap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_ieee80211.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_mlme_ext.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_recv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/os_dep/recv_linux.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/iscsi/cxgbit/cxgbit_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/iscsi/iscsi_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/iscsi/iscsi_target_tmr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/sbp/sbp_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_alua.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_device.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_fabric_lib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_file.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_iblock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_pr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_pscsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_sbc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_spc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_transport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_xcopy.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_cmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_conf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_io.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_sess.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/thermal/qcom/qcom-spmi-adc-tm5.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/tty/serial/max3100.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/tty/vt/vc_screen.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/core/ufs-mcq.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/core/ufs-sysfs.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/core/ufshcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/host/ufs-exynos.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/atm/cxacru.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/atm/ueagle-atm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/class/cdc-acm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/class/cdc-wdm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/core/hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/fotg210/fotg210-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/composite.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_fs.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_mass_storage.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_printer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_tcm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/rndis.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/storage_common.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/uvc_video.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/legacy/tcm_usb_gadget.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/u_os_desc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/bdc/bdc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/bdc/bdc_ep.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/bdc/bdc_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/cdns2/cdns2-ep0.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/dummy_hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/fsl_udc_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/goku_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/mv_udc_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/net2272.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/net2280.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/omap_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/pxa25x_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/snps_udc_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/ehci-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/isp1362-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/ohci-da8xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/ohci-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/oxu210hp-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/sl811-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/xhci-hub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/xhci-pci-renesas.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/isp1760/isp1760-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/misc/usb-ljca.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/musb/musb_virthub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/phy/phy-fsl-usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/aircable.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/ch341.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/cypress_m8.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/kl5kusb105.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/mct_u232.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/mxuport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/pl2303.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/quatech2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/typec/ucsi/ucsi.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/typec/ucsi/ucsi_ccg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/typec/ucsi/ucsi_stm32g0.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/vhost/scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/aty/mach64_accel.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/c2p_iplan2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/c2p_planar.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/matrox/matroxfb_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/metronomefb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/udlfb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/watchdog/ziirave_wdt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/adfs/map.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/bset.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/siphash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/varint.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/binfmt_flat.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/accessors.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/accessors.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/disk-io.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/uuid-tree.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ceph/export.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ceph/super.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/crypto/keyring.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ecryptfs/crypto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ecryptfs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ecryptfs/mmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/erofs/zmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/exfat/cache.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/exfat/fatent.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/exfat/nls.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/f2fs/dir.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/f2fs/recovery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/fat/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/hfsplus/wrapper.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/hpfs/hpfs_fn.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/isofs/isofs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/lockd/mon.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/nls/nls_ucs2_utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ntfs3/lib/decompress_common.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/orangefs/orangefs-kernel.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/reiserfs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/reiserfs/reiserfs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/smb/client/cifspdu.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/smb/client/compress/lz77.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/smb/server/unicode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/xfs/xfs_linux.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/asm-generic/Kbuild`

**Changed lines:**
```diff
-mandatory-y += unaligned.h
```

### File: `include/asm-generic/uaccess.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/chacha.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/internal/ecc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/internal/poly1305.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sha1_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sha256_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sha512_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sm3_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/utils.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ceph/decode.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ceph/libceph.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/etherdevice.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ieee80211.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/mtd/map.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ptp_classify.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/sunrpc/xdr.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/tpm.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/unaligned.h`

**Changed lines:**
```diff
-#ifndef __ASM_GENERIC_UNALIGNED_H
-#define __ASM_GENERIC_UNALIGNED_H
+#ifndef __LINUX_UNALIGNED_H
+#define __LINUX_UNALIGNED_H
-#endif /* __ASM_GENERIC_UNALIGNED_H */
+#endif /* __LINUX_UNALIGNED_H */
```

### File: `include/net/bluetooth/l2cap.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/calipso.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/cipso_ipv4.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/ieee80211_radiotap.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/mac80211.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/mac802154.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/rdma/ib_hdrs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/rdma/iba.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/scsi/scsi_transport_fc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/target/target_core_backend.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `kernel/bpf/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `kernel/debug/gdbstub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/842/842.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/aes.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/blake2s-generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/chacha.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/chacha20poly1305-selftest.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/chacha20poly1305.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/curve25519-fiat32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/curve25519-hacl64.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/des.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/memneq.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/poly1305-donna32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/poly1305-donna64.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/poly1305.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/sha1.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/sha256.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/decompress_unlz4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/decompress_unlzo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/hexdump.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lz4/lz4_compress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lz4/lz4_decompress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lz4/lz4defs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lzo/lzo1x_compress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lzo/lzo1x_decompress_safe.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/pldmfw/pldmfw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/random32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/siphash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/string.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/vsprintf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/xxhash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/xz/xz_private.h`

**Changed lines:**
```diff
-#	include <asm/unaligned.h>
+#	include <linux/unaligned.h>
```

### File: `lib/zstd/common/mem.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>  /* get_unaligned, put_unaligned* */
+#include <linux/unaligned.h>  /* get_unaligned, put_unaligned* */
```

### File: `net/802/garp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/802/mrp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/batman-adv/distributed-arp-table.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/bnep/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/coredump.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/eir.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/hci_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/hci_sock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/mgmt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/mgmt_util.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/rfcomm/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bridge/br_fdb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bridge/br_stp_bpdu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/caif/cfrfml.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/drop_monitor.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/net-traces.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/netpoll.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/sock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/tso.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/dccp/ccids/ccid3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/dccp/options.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv4/cipso_ipv4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv4/ip_options.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv4/tcp_input.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv6/addrconf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv6/calipso.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/key.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/mesh.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/mesh_hwmp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/michael.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/mlme.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/ocb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/status.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/tkip.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/tx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/wep.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/wpa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac802154/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac802154/tx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mptcp/crypto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/ipvs/ip_vs_ftp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/ipvs/ip_vs_sync.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>		/* Used for ntoh_seq and hton_seq */
+#include <linux/unaligned.h>		/* Used for ntoh_seq and hton_seq */
```

### File: `net/netfilter/nf_conntrack_proto_tcp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/nf_synproxy_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/nft_byteorder.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/nft_exthdr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/phonet/af_phonet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/sched/em_cmp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/sunrpc/xprtrdma/svc_rdma_recvfrom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/sunrpc/xprtrdma/svc_rdma_sendto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/tls/trace.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/wireless/radiotap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/xfrm/xfrm_user.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `security/apparmor/policy_unpack.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `security/keys/trusted-keys/trusted_tpm2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/i2c/cs8427.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/pci/hda/hda_eld.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/pci/hda/tas2781_hda_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/adau1701.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/adau17x1.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/pcm6240.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/peb2466.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/sigmadsp-i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tas2781-fmwlib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tas2781-i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tas571x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tlv320aic31xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/wm5102.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/wm8958-dsp2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/sof/iomem-utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/sof/sof-utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/arch/x86/lib/insn.c`

**Changed lines:**
```diff
-#include "../include/asm-generic/unaligned.h" /* __ignore_sync_check__ */
+#include "../include/linux/unaligned.h" /* __ignore_sync_check__ */
```

### File: `tools/include/linux/unaligned.h`

**Changed lines:**
```diff
-#ifndef __ASM_GENERIC_UNALIGNED_H
-#define __ASM_GENERIC_UNALIGNED_H
+#ifndef __LINUX_UNALIGNED_H
+#define __LINUX_UNALIGNED_H
-#endif /* __ASM_GENERIC_UNALIGNED_H */
+#endif /* __LINUX_UNALIGNED_H */
```

### File: `tools/perf/check-headers.sh`

**Changed lines:**
```diff
-check include/asm-generic/unaligned.h '-I "^#include <linux/unaligned/packed_struct.h>" -I "^#include <asm/byteorder.h>" -I "^#pragma GCC diagnostic"'
+check include/linux/unaligned.h '-I "^#include <linux/unaligned/packed_struct.h>" -I "^#include <asm/byteorder.h>" -I "^#pragma GCC diagnostic"'
```

### File: `tools/perf/util/arm-spe-decoder/arm-spe-pkt-decoder.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/perf/util/intel-pt-decoder/intel-pt-pkt-decoder.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/testing/cxl/test/mem.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/testing/selftests/bpf/progs/test_tcp_custom_syncookie.h`

**Changed lines:**
```diff
-/* asm-generic/unaligned.h */
+/* linux/unaligned.h */
```

## Section 9
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0c559323bbaabee7346c12e74b497e283aaafef5

### Commit Message
```
[PATCH 1/8] rust: kernel: sort Rust modules

Rust modules are intended to be sorted, thus do so.

This makes `rustfmtcheck` to pass again.

Fixes: 570172569238 ("Merge tag 'rust-6.12' of https://github.com/Rust-for-Linux/linux")
Reviewed-by: Alice Ryhl <aliceryhl@google.com>
Link: https://lore.kernel.org/r/20240926124751.345471-1-ojeda@kernel.org
Signed-off-by: Miguel Ojeda <ojeda@kernel.org>
---
 rust/kernel/lib.rs | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `rust/kernel/lib.rs`

**Changed lines:**
```diff
-pub mod sizes;
+pub mod sizes;
```

### File: `rust/kernel/sync/locked_by.rs`

**Changed lines:**
```diff
-// SAFETY: `LockedBy` serialises the interior mutability it provides, so it is `Sync` as long as the
-// data it protects is `Send`.
+// SAFETY: If `T` is not `Sync`, then parallel shared access to this `LockedBy` allows you to use
+// `access_mut` to hand out `&mut T` on one thread at the time. The requirement that `T: Send` is
+// sufficient to allow that.
+//
+// If `T` is `Sync`, then the `access` method also becomes available, which allows you to obtain
+// several `&T` from several threads at once. However, this is okay as `T` is `Sync`.
-    pub fn access<'a>(&'a self, owner: &'a U) -> &'a T {
+    pub fn access<'a>(&'a self, owner: &'a U) -> &'a T
+    where
+        T: Sync,
+    {
-        // SAFETY: `owner` is evidence that the owner is locked.
+        // SAFETY: `owner` is evidence that there are only shared references to the owner for the
+        // duration of 'a, so it's not possible to use `Self::access_mut` to obtain a mutable
+        // reference to the inner value that aliases with this shared reference. The type is `Sync`
+        // so there are no other requirements.
```

### File: `rust/bindgen_parameters`

**Changed lines:**
```diff
+
+# These constants are sometimes not recognized by bindgen depending on config.
+# We use const helpers to aid bindgen, to avoid conflicts when constants are
+# recognized, block generation of the non-helper constants.
+--blocklist-item ARCH_SLAB_MINALIGN
```

### File: `rust/helpers/mutex.c`

**Changed lines:**
```diff
+
+void rust_helper___mutex_init(struct mutex *mutex, const char *name,
+			      struct lock_class_key *key)
+{
+	__mutex_init(mutex, name, key);
+}
```

### File: `init/Kconfig`

**Changed lines:**
```diff
-	depends on !CALL_PADDING || RUSTC_VERSION >= 108000
+	depends on !CALL_PADDING || RUSTC_VERSION >= 108100
```

### File: `init/Kconfig`

**Changed lines:**
```diff
+	depends on !(MITIGATION_RETHUNK && KASAN) || RUSTC_VERSION >= 108300
```

### File: `arch/Kconfig`

**Changed lines:**
```diff
-	depends on $(cc-option,-fsanitize=kcfi -fsanitize-cfi-icall-experimental-normalize-integers)
+	depends on HAVE_CFI_ICALL_NORMALIZE_INTEGERS
+config HAVE_CFI_ICALL_NORMALIZE_INTEGERS
+	def_bool !GCOV_KERNEL && !KASAN
+	depends on CFI_CLANG
+	depends on $(cc-option,-fsanitize=kcfi -fsanitize-cfi-icall-experimental-normalize-integers)
+	help
+	  Is CFI_ICALL_NORMALIZE_INTEGERS supported with the set of compilers
+	  currently in use?
+
+	  This option defaults to false if GCOV or KASAN is enabled, as there is
+	  an LLVM bug that makes normalized integers tags incompatible with
+	  KASAN and GCOV. Kconfig currently does not have the infrastructure to
+	  detect whether your rustc compiler contains the fix for this bug, so
+	  it is assumed that it doesn't. If your compiler has the fix, you can
+	  explicitly enable this option in your config file. The Kconfig logic
+	  needed to detect this will be added in a future kernel release.
+
```

### File: `init/Kconfig`

**Changed lines:**
```diff
-	depends on !CFI_CLANG || RUSTC_VERSION >= 107900 && $(cc-option,-fsanitize=kcfi -fsanitize-cfi-icall-experimental-normalize-integers)
+	depends on !CFI_CLANG || RUSTC_VERSION >= 107900 && HAVE_CFI_ICALL_NORMALIZE_INTEGERS
```

### File: `rust/kernel/kunit.rs`

**Changed lines:**
```diff
-            b"\x013%pA\0".as_ptr() as _,
+            c"\x013%pA".as_ptr() as _,
-            b"\x016%pA\0".as_ptr() as _,
+            c"\x016%pA".as_ptr() as _,
```

## Section 10
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9a8ec9e8ebb5a7c0cfbce2d6b4a6b67b2b78e8f3

### Commit Message
```
[PATCH] Bluetooth: SCO: Fix possible circular locking dependency on
 sco_connect_cfm

This attempts to fix the following trace:

======================================================
WARNING: possible circular locking dependency detected
6.3.0-rc2-g0b93eeba4454 #4703 Not tainted
------------------------------------------------------
kworker/u3:0/46 is trying to acquire lock:
ffff888001fd9130 (sk_lock-AF_BLUETOOTH-BTPROTO_SCO){+.+.}-{0:0}, at:
sco_connect_cfm+0x118/0x4a0

but task is already holding lock:
ffffffff831e3340 (hci_cb_list_lock){+.+.}-{3:3}, at:
hci_sync_conn_complete_evt+0x1ad/0x3d0

which lock already depends on the new lock.

the existing dependency chain (in reverse order) is:

-> #2 (hci_cb_list_lock){+.+.}-{3:3}:
       __mutex_lock+0x13b/0xcc0
       hci_sync_conn_complete_evt+0x1ad/0x3d0
       hci_event_packet+0x55c/0x7c0
       hci_rx_work+0x34c/0xa00
       process_one_work+0x575/0x910
       worker_thread+0x89/0x6f0
       kthread+0x14e/0x180
       ret_from_fork+0x2b/0x50

-> #1 (&hdev->lock){+.+.}-{3:3}:
       __mutex_lock+0x13b/0xcc0
       sco_sock_connect+0xfc/0x630
       __sys_connect+0x197/0x1b0
       __x64_sys_connect+0x37/0x50
       do_syscall_64+0x42/0x90
       entry_SYSCALL_64_after_hwframe+0x70/0xda

-> #0 (sk_lock-AF_BLUETOOTH-BTPROTO_SCO){+.+.}-{0:0}:
       __lock_acquire+0x18cc/0x3740
       lock_acquire+0x151/0x3a0
       lock_sock_nested+0x32/0x80
       sco_connect_cfm+0x118/0x4a0
       hci_sync_conn_complete_evt+0x1e6/0x3d0
       hci_event_packet+0x55c/0x7c0
       hci_rx_work+0x34c/0xa00
       process_one_work+0x575/0x910
       worker_thread+0x89/0x6f0
       kthread+0x14e/0x180
       ret_from_fork+0x2b/0x50

other info that might help us debug this:

Chain exists of:
  sk_lock-AF_BLUETOOTH-BTPROTO_SCO --> &hdev->lock --> hci_cb_list_lock

 Possible unsafe locking scenario:

       CPU0                    CPU1
       ----                    ----
  lock(hci_cb_list_lock);
                               lock(&hdev
```

### File: `net/bluetooth/sco.c`

**Changed lines:**
```diff
-static int sco_connect(struct hci_dev *hdev, struct sock *sk)
+static int sco_connect(struct sock *sk)
+	struct hci_dev  *hdev;
+	hdev = hci_get_route(&sco_pi(sk)->dst, &sco_pi(sk)->src, BDADDR_BREDR);
+	if (!hdev)
+		return -EHOSTUNREACH;
+
+	hci_dev_lock(hdev);
+
-	    (!lmp_transp_capable(hdev) || !lmp_esco_capable(hdev)))
-		return -EOPNOTSUPP;
+	    (!lmp_transp_capable(hdev) || !lmp_esco_capable(hdev))) {
+		err = -EOPNOTSUPP;
+		goto unlock;
+	}
-	if (IS_ERR(hcon))
-		return PTR_ERR(hcon);
+	if (IS_ERR(hcon)) {
+		err = PTR_ERR(hcon);
+		goto unlock;
+	}
+
+	hci_dev_unlock(hdev);
+	hci_dev_put(hdev);
-	/* Update source addr of the socket */
-	bacpy(&sco_pi(sk)->src, &hcon->src);
-
+	lock_sock(sk);
+
+	/* Update source addr of the socket */
+	bacpy(&sco_pi(sk)->src, &hcon->src);
+
+	release_sock(sk);
+
+	return err;
+
+unlock:
+	hci_dev_unlock(hdev);
+	hci_dev_put(hdev);
-	struct hci_dev  *hdev;
-	lock_sock(sk);
-	if (sk->sk_state != BT_OPEN && sk->sk_state != BT_BOUND) {
-		err = -EBADFD;
-		goto done;
-	}
+	if (sk->sk_state != BT_OPEN && sk->sk_state != BT_BOUND)
+		return -EBADFD;
-	if (sk->sk_type != SOCK_SEQPACKET) {
+	if (sk->sk_type != SOCK_SEQPACKET)
-		goto done;
... (truncated)
```

## Section 11
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c2ee9f594da826bea183ed14f2cc029c719bf4da

### Commit Message
```
[PATCH] KVM: selftests: Fix build on on non-x86 architectures
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Commit 9a400068a158 ("KVM: selftests: x86: Avoid using SSE/AVX
instructions") unconditionally added -march=x86-64-v2 to the CFLAGS used
to build the KVM selftests which does not work on non-x86 architectures:

  cc1: error: unknown value ‘x86-64-v2’ for ‘-march’

Fix this by making the addition of this x86 specific command line flag
conditional on building for x86.

Fixes: 9a400068a158 ("KVM: selftests: x86: Avoid using SSE/AVX instructions")
Signed-off-by: Mark Brown <broonie@kernel.org>
Signed-off-by: Linus Torvalds <torvalds@linux-foundation.org>
---
 tools/testing/selftests/kvm/Makefile | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
```

### File: `tools/testing/selftests/kvm/Makefile`

**Changed lines:**
```diff
-	-march=x86-64-v2 \
+ifeq ($(ARCH),x86)
+	CFLAGS += -march=x86-64-v2
+endif
```

## Section 12
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=469f1bad3c1c6e268059f78c0eec7e9552b3894c

### Commit Message
```
[PATCH] Add linux-next specific files for 20240819

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  382 ++
 Next/Trees        |  384 ++
 Next/merge.log    | 8455 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9222 insertions(+)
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
+origin		47ac09b91befbb6a235ab620c32af719f8208399
+vfs-brauner-fixes	c24530ce60f617a0fe800de5c4bef54c334af24d
+fscrypt-current	256abd8e550ce977b728be79a74e1729438b4948
+fsverity-current	256abd8e550ce977b728be79a74e1729438b4948
+btrfs-fixes	2c3d2a490ba91e32d348ea92ea3243ddb643021c
+vfs-fixes	046667c4d3196938e992fba0dfcde570aa85cd0e
+erofs-fixes	cb890c4388d3bc02c7e87a706ea11d7b869016b6
+nfsd-fixes	91da337e5d506f2c065d20529d105ca40090e320
+v9fs-fixes	0c3836482481200ead7b416ca80c68a29cfdaabd
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+bcachefs	72f372ff385a0c456cc3f3536624c51e8bf5bdd8
+pidfd		a901a3568fd26ca9c4a82d8bc5ed5b3ed844d451
+fscrypt		256abd8e550ce977b728be79a74e1729438b4948
+afs		abcbd3bfbbfe97a8912d0c929d4aa18f50d9bc52
+btrfs		43a74a98d7fc13735a3f69e2bdf84aa8f4ddacc6
+ceph		43f5b8b50fb547fafcdc21154623f85a02bfa81c
+cifs		b5e99e6c6dcdba979063fdef5d446ce8628deeef
+configfs	4425c1d9b44ded655d2668e1ce95a62bccf7b21b
+dlm		652b0ae675fede81420758e3af7c5174cdaa8404
+erofs		7c626ce4bae1ac14f60076d00eafe71af30450ba
+exfat		98ad7b9012b5ba3a146f9b9193b2eb2717908ca7
+exportfs	0c3836482481200ead7b416ca80c68a29cfdaabd
+ext3		85f22bb5d2c2a0b15b10ab34d4413423c3c97884
+ext4		8400291e289ee6b2bf9779ff1c83a291501f017b
+f2fs		d33ebd57b987bb8dc499f4468170c8f85f64fe72
+fsverity	256abd8e550ce977b728be79a74e1729438b4948
+fuse		529395d2ae6456c556405016ea0c43081fe607f3
+gfs2		6706415bf9f3dcb425f4b60a08a3a6f1d94ec0e0
+jfs		d0fa70aca54c8643248e89061da23752506ec0d4
+ksmbd		7c525dddbee71880e654ad44f3917787a4f6042c
+nfs		7c626ce4bae1ac14f60076d00eafe71af30450ba
+nfs-anna	b9fae9f06d84ffab0f3f9118f3a96bbcdc528bf6
+nfsd		3cd8719c4fd9287024c234b0b66518c797f5f5e0
+ntfs3		8400291e289ee6b2bf9779ff1c83a291501f017b
+orangefs	53e4efa470d5fc6a96662d2d3322cfc925818517
+overlayfs	004b8d1491b4bcbb7da1a3206d1e7e66822d47c6
+ubifs		92a286e90203ce3e6c3a6d945fa36da419c3671f
+v9fs		2211561723a66e37596b1fc401c792ef36e3dea0
+v9fs-ericvh	0c3836482481200ead7b416ca80c68a29cfdaabd
+xfs		8d16762047c627073955b7ed171a36addaf7b1ff
+zonefs		df2f9708ff1f23afdf6804bb16199e1903550582
+file-locks	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+iversion	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+vfs-brauner	a5bc3f003261ea3ef65099f8b26f41db8411cea2
+vfs		a38297e3fb012ddfa7ce0321a7e5a8daeb1872b6
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	441f53c6c5457b51bafa4c54ef21c43e60fd3e5c
+fs-current	821df8c2c7643908191ce0232e03e08e4cfa7472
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
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+bcachefs	git	git://evilpiepirate.org/bcachefs.git#for-next
+pidfd		git	git://git.kernel.org/pub/scm/linux/kernel/git/brauner/linux.git#for-next
+fscrypt		git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-next
+afs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dhowells/linux-fs.git#afs-next
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.infradead.org/users/hch/configfs.git#for-next
+dlm		git	git://git.kernel.org/pub/scm/linux/kernel/git/teigland/linux-dlm.git#next
+erofs		git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#dev
+exfat		git	git://git.kernel.org/pub/scm/linux/kernel/git/linkinjeon/exfat.git#dev
+exportfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#exportfs-next
+ext3		git	git://git.kernel.org/pub/scm/linux/kernel/git/jack/linux-fs.git#for_next
+ext4		git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#dev
+f2fs		git	git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs.git#dev
+fsverity	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-next
+fuse		git	git://git.kernel.org/pub/scm/linux/kernel/git/mszeredi/fuse.git#for-next
+gfs2		git	git://git.kernel.org/pub/scm/linux/kernel/git/gfs2/linux-gfs2.git#for-next
+jfs		git	git://github.com/kleikamp/linux-shaggy.git#jfs-next
+ksmbd		git	https://github.com/smfrench/smb3-kernel.git#ksmbd-for-next
+nfs		git	git://git.linux-nfs.org/projects/trondmy/nfs-2.6.git#linux-next
+nfs-anna	git	git://git.linux-nfs.org/projects/anna/linux-nfs.git#linux-next
+nfsd		git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-next
+ntfs3		git	https://github.com/Paragon-Software-Group/linux-ntfs3.git#master
+orangefs	git	git://git.kernel.org/pub/scm/linux/kernel/git/hubcap/linux#for-next
+overlayfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#overlayfs-next
+ubifs		git	git://git.kernel.org/pub/scm/linux/kernel/git/rw/ubifs.git#next
+v9fs		git	git://github.com/martinetd/linux#9p-next
+v9fs-ericvh	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#ericvh/for-next
+xfs		git	git://git.kernel.org/pub/scm/fs/xfs/xfs-linux.git#for-next
+zonefs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dlemoal/zonefs.git#for-next
+file-locks	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#locks-next
+iversion	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#iversion-next
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 19 Aug 2024 08:40:06 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  91% (4565/4971)
+HEAD is now at e724918b3786 Merge tag 'hardening-v6.11-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/kees/linux
+Merging origin/master (47ac09b91bef Linux 6.11-rc4)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating e724918b3786..47ac09b91bef
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-devices-system-cpu |   3 +-
+ .../admin-guide/device-mapper/dm-crypt.rst         |  15 +-
+ Documentation/arch/riscv/hwprobe.rst               |  36 +-
+ .../bindings/clock/qcom,dispcc-sm6350.yaml         |   2 +-
+ .../bindings/clock/qcom,gcc-msm8994.yaml           |   2 +-
+ .../devicetree/bindings/clock/qcom,gcc-sm6125.yaml |   2 +-
+ .../devicetree/bindings/clock/qcom,gcc-sm6350.yaml |   2 +-
+ .../bindings/clock/qcom,sm6115-gpucc.yaml          |   2 +-
+ .../bindings/clock/qcom,sm6125-gpucc.yaml          |   2 +-
+ .../bindings/clock/qcom,sm6350-camcc.yaml          |   2 +-
+ .../bindings/clock/qcom,sm6375-dispcc.yaml         |   2 +-
+ .../devicetree/bindings/clock/qcom,sm6375-gcc.yaml |   2 +-
+ .../bindings/clock/qcom,sm6375-gpucc.yaml          |   2 +-
+ .../bindings/clock/qcom,sm8350-videocc.yaml        |   2 +-
+ .../bindings/clock/qcom,sm8450-gpucc.yaml          |   2 +-
+ .../bindings/display/msm/qcom,sm6375-mdss.yaml     |   2 +-
+ .../display/panel/asus,z00t-tm5p5-nt35596.yaml     |   2 +-
+ .../bindings/display/panel/samsung,atna33xc20.yaml |  12 +-
+ .../bindings/display/panel/sony,td4353-jdi.yaml    |   2 +-
+ Documentation/devicetree/bindings/eeprom/at25.yaml |   1 +
+ .../bindings/interconnect/qcom,sc7280-rpmh.yaml    |   2 +-
+ .../bindings/interconnect/qcom,sc8280xp-rpmh.yaml  |   2 +-
+ .../bindings/interconnect/qcom,sm8450-rpmh.yaml    |   2 +-
+ .../devicetree/bindings/iommu/qcom,iommu.yaml      |   2 +-
+ .../bindings/pinctrl/qcom,mdm9607-tlmm.yaml        |   2 +-
+ .../bindings/pinctrl/qcom,sm6350-tlmm.yaml         |   2 +-
+ .../bindings/pinctrl/qcom,sm6375-tlmm.yaml         |   2 +-
+ .../bindings/remoteproc/qcom,rpm-proc.yaml         |   2 +-
+ .../bindings/soc/qcom/qcom,rpm-master-stats.yaml   |   2 +-
+ Makefile                                           |   4 +-
+ arch/arm/mach-rpc/ecard.c                          |   2 +-
+ arch/arm64/include/asm/uaccess.h                   |   2 +-
+ arch/arm64/kernel/acpi_numa.c                      |   2 +-
+ arch/arm64/kernel/setup.c                          |   3 -
+ arch/arm64/kernel/smp.c                            |   2 +
+ arch/mips/sgi-ip22/ip22-gio.c                      |   2 +-
+ arch/powerpc/include/asm/topology.h                |  13 +
+ arch/powerpc/kernel/setup-common.c                 |   1 +
+ arch/powerpc/mm/init-common.c                      |   4 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240819
```

## Section 13
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=87d6aab2389e5ce0197d8257d5f8ee965a67c4cd

### Commit Message
```
[PATCH 1/5] vdpa/octeon_ep: Fix format specifier for pointers in
 debug messages

Updates the debug messages in octep_vdpa_hw.c to use the %p format
specifier for pointers instead of casting them to u64.

Fixes smatch warning:
octep_hw_caps_read() warn: argument 3 to %016llx specifier is cast
from pointer

Fixes: 8b6c724cdab8 ("virtio: vdpa: vDPA driver for Marvell OCTEON DPU devices")
Reported-by: kernel test robot <lkp@intel.com>
Reported-by: Dan Carpenter <dan.carpenter@linaro.org>
Closes: https://lore.kernel.org/r/202409160431.bRhZWhiU-lkp@intel.com/
Signed-off-by: Srujana Challa <schalla@marvell.com>
Message-Id: <20240916162255.677774-1-schalla@marvell.com>
Signed-off-by: Michael S. Tsirkin <mst@redhat.com>
---
 drivers/vdpa/octeon_ep/octep_vdpa_hw.c | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
```

### File: `drivers/vdpa/octeon_ep/octep_vdpa_hw.c`

**Changed lines:**
```diff
-	dev_info(dev, "common cfg mapped at: 0x%016llx\n", (u64)(uintptr_t)oct_hw->common_cfg);
-	dev_info(dev, "device cfg mapped at: 0x%016llx\n", (u64)(uintptr_t)oct_hw->dev_cfg);
-	dev_info(dev, "isr cfg mapped at: 0x%016llx\n", (u64)(uintptr_t)oct_hw->isr);
-	dev_info(dev, "notify base: 0x%016llx, notify off multiplier: %u\n",
-		 (u64)(uintptr_t)oct_hw->notify_base, oct_hw->notify_off_multiplier);
+	dev_info(dev, "common cfg mapped at: %p\n", oct_hw->common_cfg);
+	dev_info(dev, "device cfg mapped at: %p\n", oct_hw->dev_cfg);
+	dev_info(dev, "isr cfg mapped at: %p\n", oct_hw->isr);
+	dev_info(dev, "notify base: %p, notify off multiplier: %u\n",
+		 oct_hw->notify_base, oct_hw->notify_off_multiplier);
-	dev_info(dev, "mbox mapped at: 0x%016llx\n", (u64)(uintptr_t)mbox);
+	dev_info(dev, "mbox mapped at: %p\n", mbox);
```

### File: `drivers/virtio/virtio_ring.c`

**Changed lines:**
```diff
-		vq->event_triggered = true;
+		data_race(vq->event_triggered = true);
```

### File: `drivers/char/virtio_console.c`

**Changed lines:**
```diff
-	err = init_vqs(portdev);
-	if (err < 0) {
-		dev_err(&vdev->dev, "Error %d initializing vqs\n", err);
-		goto free_chrdev;
-	}
-
-	virtio_device_ready(portdev->vdev);
-
+	}
+	err = init_vqs(portdev);
+	if (err < 0) {
+		dev_err(&vdev->dev, "Error %d initializing vqs\n", err);
+		goto free_chrdev;
+	}
+
+	virtio_device_ready(portdev->vdev);
+
+	if (multiport) {
```

### File: `net/vmw_vsock/virtio_transport.c`

**Changed lines:**
```diff
-				     struct virtio_vsock *vsock)
+				     struct virtio_vsock *vsock, gfp_t gfp)
-	ret = virtqueue_add_sgs(vq, sgs, out_sg, in_sg, skb, GFP_KERNEL);
+	ret = virtqueue_add_sgs(vq, sgs, out_sg, in_sg, skb, gfp);
-		ret = virtio_transport_send_skb(skb, vq, vsock);
+		ret = virtio_transport_send_skb(skb, vq, vsock, GFP_KERNEL);
-	ret = virtio_transport_send_skb(skb, vq, vsock);
+	ret = virtio_transport_send_skb(skb, vq, vsock, GFP_ATOMIC);
```

### File: `drivers/vhost/scsi.c`

**Changed lines:**
```diff
-		struct vhost_scsi_tpg **vs_tpg, *tpg;
-
-		vs_tpg = vhost_vq_get_backend(vq);	/* validated at handler entry */
-
-		tpg = READ_ONCE(vs_tpg[*vc->target]);
-		if (unlikely(!tpg)) {
-			vq_err(vq, "Target 0x%x does not exist\n", *vc->target);
-		} else {
-			if (tpgp)
-				*tpgp = tpg;
-			ret = 0;
+		struct vhost_scsi_tpg **vs_tpg, *tpg = NULL;
+
+		if (vc->target) {
+			/* validated at handler entry */
+			vs_tpg = vhost_vq_get_backend(vq);
+			tpg = READ_ONCE(vs_tpg[*vc->target]);
+			if (unlikely(!tpg)) {
+				vq_err(vq, "Target 0x%x does not exist\n", *vc->target);
+				goto out;
+			}
-	}
+		if (tpgp)
+			*tpgp = tpg;
+		ret = 0;
+	}
+out:
```

## Section 14
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1bf4470a3939c678fb822073e9ea77a0560bc6bb

### Commit Message
```
[PATCH] Bluetooth: SCO: Fix UAF on sco_sock_timeout

conn->sk maybe have been unlinked/freed while waiting for sco_conn_lock
so this checks if the conn->sk is still valid by checking if it part of
sco_sk_list.

Reported-by: syzbot+4c0d0c4cde787116d465@syzkaller.appspotmail.com
Tested-by: syzbot+4c0d0c4cde787116d465@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=4c0d0c4cde787116d465
Fixes: ba316be1b6a0 ("Bluetooth: schedule SCO timeouts with delayed_work")
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 include/net/bluetooth/bluetooth.h |  1 +
 net/bluetooth/af_bluetooth.c      | 22 ++++++++++++++++++++++
 net/bluetooth/sco.c               | 18 ++++++++++++------
 3 files changed, 35 insertions(+), 6 deletions(-)
```

### File: `include/net/bluetooth/bluetooth.h`

**Changed lines:**
```diff
+bool bt_sock_linked(struct bt_sock_list *l, struct sock *s);
```

### File: `net/bluetooth/af_bluetooth.c`

**Changed lines:**
```diff
+bool bt_sock_linked(struct bt_sock_list *l, struct sock *s)
+{
+	struct sock *sk;
+
+	if (!l || !s)
+		return false;
+
+	read_lock(&l->lock);
+
+	sk_for_each(sk, &l->head) {
+		if (s == sk) {
+			read_unlock(&l->lock);
+			return true;
+		}
+	}
+
+	read_unlock(&l->lock);
+
+	return false;
+}
+EXPORT_SYMBOL(bt_sock_linked);
+
```

### File: `net/bluetooth/sco.c`

**Changed lines:**
```diff
+static struct sock *sco_sock_hold(struct sco_conn *conn)
+{
+	if (!conn || !bt_sock_linked(&sco_sk_list, conn->sk))
+		return NULL;
+
+	sock_hold(conn->sk);
+
+	return conn->sk;
+}
+
-	sk = conn->sk;
-	if (sk)
-		sock_hold(sk);
+	sk = sco_sock_hold(conn);
-	sk = conn->sk;
-	if (sk)
-		sock_hold(sk);
+	sk = sco_sock_hold(conn);
```

## Section 15
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=47ac09b91befbb6a235ab620c32af719f8208399

### Commit Message
```
[PATCH] Linux 6.11-rc4

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc3
+EXTRAVERSION = -rc4
```
