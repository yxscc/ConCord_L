# Patch Context: SYZBOT-ce750e124675d459

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4f5e5092fdbf5cec6bedc19fbe69cce4f5f08372

### Commit Message
```
[PATCH 01/92] wifi: mac80211: reload info pointer in
 ieee80211_tx_dequeue()

This pointer can change here since the SKB can change, so we
actually later open-coded IEEE80211_SKB_CB() again. Reload
the pointer where needed, so the monitor-mode case using it
gets fixed, and then use info-> later as well.

Cc: stable@vger.kernel.org
Fixes: 531682159092 ("mac80211: fix VLAN handling with TXQs")
Link: https://msgid.link/20240131164910.b54c28d583bc.I29450cec84ea6773cff5d9c16ff92b836c331471@changeid
Signed-off-by: Johannes Berg <johannes.berg@intel.com>
---
 net/mac80211/tx.c | 5 +++--
 1 file changed, 3 insertions(+), 2 deletions(-)
```

### File: `net/mac80211/tx.c`

**Changed lines:**
```diff
- * Copyright (C) 2018-2022 Intel Corporation
+ * Copyright (C) 2018-2024 Intel Corporation
+		info = IEEE80211_SKB_CB(skb);
-	IEEE80211_SKB_CB(skb)->control.vif = vif;
+	info->control.vif = vif;
```

### File: `drivers/net/wireless/intel/iwlwifi/mvm/tx.c`

**Changed lines:**
```diff
+static void iwl_mvm_copy_hdr(void *cmd, const void *hdr, int hdrlen,
+			     const u8 *addr3_override)
+{
+	struct ieee80211_hdr *out_hdr = cmd;
+
+	memcpy(cmd, hdr, hdrlen);
+	if (addr3_override)
+		memcpy(out_hdr->addr3, addr3_override, ETH_ALEN);
+}
+
-		      struct ieee80211_sta *sta, u8 sta_id)
+		      struct ieee80211_sta *sta, u8 sta_id,
+		      const u8 *addr3_override)
-			memcpy(cmd->hdr, hdr, hdrlen);
+			iwl_mvm_copy_hdr(cmd->hdr, hdr, hdrlen, addr3_override);
-			memcpy(cmd->hdr, hdr, hdrlen);
+			iwl_mvm_copy_hdr(cmd->hdr, hdr, hdrlen, addr3_override);
-	memcpy(tx_cmd->hdr, hdr, hdrlen);
+	iwl_mvm_copy_hdr(tx_cmd->hdr, hdr, hdrlen, addr3_override);
-	dev_cmd = iwl_mvm_set_tx_params(mvm, skb, &info, hdrlen, NULL, sta_id);
+	dev_cmd = iwl_mvm_set_tx_params(mvm, skb, &info, hdrlen, NULL, sta_id,
+					NULL);
-			   struct ieee80211_sta *sta)
+			   struct ieee80211_sta *sta,
+			   const u8 *addr3_override)
-					sta, mvmsta->deflink.sta_id);
+					sta, mvmsta->deflink.sta_id,
+					addr3_override);
+	struct ieee80211_vif *vif;
+	const u8 *addr3;
-		return iwl_mvm_tx_mpdu(mvm, skb, &info, sta);
+		return iwl_mvm_tx_mpdu(mvm, skb, &info, sta, NULL);
-		return iwl_mvm_tx_mpdu(mvm, skb, &info, sta);
+		return iwl_mvm_tx_mpdu(mvm, skb, &info, sta, NULL);
+	vif = info.control.vif;
+	if (!vif)
+		return -1;
+
+	/*
+	 * As described in IEEE sta 802.11-2020, table 9-30 (Address
+	 * field contents), A-MSDU address 3 should contain the BSSID
+	 * address.
+	 * Pass address 3 down to iwl_mvm_tx_mpdu() and further to set it
+	 * in the command header. We need to preserve the original
+	 * address 3 in the skb header to correctly create all the
+	 * A-MSDU subframe headers from it.
+	 */
+	switch (vif->type) {
+	case NL80211_IFTYPE_STATION:
+		addr3 = vif->cfg.ap_addr;
... (truncated)
```

### File: `drivers/net/wireless/intel/iwlwifi/mvm/time-event.c`

**Changed lines:**
```diff
- * Copyright (C) 2012-2014, 2018-2023 Intel Corporation
+ * Copyright (C) 2012-2014, 2018-2024 Intel Corporation
+		mvmvif->time_event_data.link_id = -1;
```

### File: `drivers/net/wireless/intel/iwlwifi/fw/acpi.c`

**Changed lines:**
```diff
-			ret = PTR_ERR(wifi_pkg);
+			ret = -EINVAL;
-			ret = PTR_ERR(wifi_pkg);
+			ret = -EINVAL;
-			ret = PTR_ERR(wifi_pkg);
+			ret = -EINVAL;
-			ret = PTR_ERR(wifi_pkg);
+			ret = -EINVAL;
-			ret = PTR_ERR(wifi_pkg);
+			ret = -EINVAL;
-			ret = PTR_ERR(wifi_pkg);
+			ret = -EINVAL;
```

### File: `drivers/net/wireless/intel/iwlwifi/fw/acpi.c`

**Changed lines:**
```diff
+	ret = PTR_ERR(wifi_pkg);
+	goto out_free;
+
```

### File: `drivers/net/wireless/intel/iwlwifi/mvm/mac80211.c`

**Changed lines:**
```diff
+	if (ret)
+		return ret;
+
```

### File: `drivers/net/wireless/intel/iwlwifi/mvm/rxmq.c`

**Changed lines:**
```diff
+
+	if (WARN_ON_ONCE(!mvm_sta->dup_data))
+		return false;
+
```

### File: `Documentation/netlink/specs/dpll.yaml`

**Changed lines:**
```diff
-        pre: dpll-lock-dumpit
-        post: dpll-unlock-dumpit
-        pre: dpll-lock-dumpit
-        post: dpll-unlock-dumpit
```

### File: `drivers/dpll/dpll_netlink.c`

**Changed lines:**
```diff
+	mutex_lock(&dpll_lock);
+	mutex_unlock(&dpll_lock);
+
+	mutex_lock(&dpll_lock);
+	mutex_unlock(&dpll_lock);
+
-int dpll_lock_dumpit(struct netlink_callback *cb)
-{
-	mutex_lock(&dpll_lock);
-
-	return 0;
-}
-
-int dpll_unlock_dumpit(struct netlink_callback *cb)
-{
-	mutex_unlock(&dpll_lock);
-
-	return 0;
-}
-
```

### File: `drivers/dpll/dpll_nl.c`

**Changed lines:**
```diff
-		.start	= dpll_lock_dumpit,
-		.done	= dpll_unlock_dumpit,
-		.start		= dpll_lock_dumpit,
-		.done		= dpll_unlock_dumpit,
```

### File: `drivers/dpll/dpll_nl.h`

**Changed lines:**
```diff
-int dpll_lock_dumpit(struct netlink_callback *cb);
-int dpll_unlock_dumpit(struct netlink_callback *cb);
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/dpll.c`

**Changed lines:**
```diff
-	cancel_delayed_work(&mdpll->work);
+	cancel_delayed_work_sync(&mdpll->work);
```

### File: `net/handshake/handshake-test.c`

**Changed lines:**
```diff
-	fput(filp);
+	/* Ensure the close/release/put process has run to
+	 * completion before checking the result.
+	 */
+	__fput_sync(filp);
```

### File: `drivers/net/bonding/bond_main.c`

**Changed lines:**
```diff
+	val &= ~NETDEV_XDP_ACT_XSK_ZEROCOPY;
+
-
-	if (bond_xdp_check(bond))
-		bond_dev->xdp_features = NETDEV_XDP_ACT_MASK;
```

### File: `Documentation/networking/devlink/devlink-port.rst`

**Changed lines:**
```diff
-'devlink port function set migratable' command.
+`devlink port function set migratable` command.
```

### File: `tools/testing/selftests/net/config`

**Changed lines:**
```diff
+CONFIG_NET_FOU=y
+CONFIG_NET_FOU_IP_TUNNELS=y
+CONFIG_IPV6_SIT=y
+CONFIG_IP_DCCP=m
+CONFIG_NET_IPIP=y
-CONFIG_NET_FOU=m
```

### File: `tools/testing/selftests/net/test_bridge_backup_port.sh`

**Changed lines:**
```diff
+bridge_link_check()
+{
+	local ns=$1; shift
+	local dev=$1; shift
+	local state=$1; shift
+
+	bridge -n $ns -d -j link show dev $dev | \
+		jq -e ".[][\"state\"] == \"$state\"" &> /dev/null
+}
+
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 forwarding
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 forwarding
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 forwarding
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 forwarding
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw1 swp1 disabled
+	busywait $BUSYWAIT_TIMEOUT bridge_link_check $sw2 swp1 disabled
```

### File: `tools/testing/selftests/net/forwarding/tc_flower_l2_miss.sh`

**Changed lines:**
```diff
+	# Set the Max Response Delay to 100 centiseconds (1 second) so that the
+	# bridge will start forwarding according to its MDB soon after a
+	# multicast querier is enabled.
+	ip link set dev br1 type bridge mcast_query_response_interval 100
+
-	# Wait the default Query Response Interval (10 seconds) for the bridge
-	# to determine that there are no other queriers in the network.
+	ip link set dev br1 type bridge mcast_query_response_interval 1000
```

### File: `tools/testing/selftests/net/forwarding/bridge_mdb.sh`

**Changed lines:**
```diff
+	# Set the Max Response Delay to 100 centiseconds (1 second) so that the
+	# bridge will start forwarding according to its MDB soon after a
+	# multicast querier is enabled.
+	ip link set dev br0 type bridge mcast_query_response_interval 100
+
-	# Wait the default Query Response Interval (10 seconds) for the bridge
-	# to determine that there are no other queriers in the network.
+	ip link set dev br0 type bridge mcast_query_response_interval 1000
```

### File: `tools/testing/selftests/net/forwarding/bridge_mdb.sh`

**Changed lines:**
```diff
-	bridge -d -s mdb get dev br0 grp $grp vid 10 | grep -q "\/0.00"
+	bridge -d -s mdb get dev br0 grp $grp vid 10 | grep -q "/0.00"
-	bridge -d -s mdb get dev br0 grp $grp vid 10 | grep -q "\/0.00"
+	bridge -d -s mdb get dev br0 grp $grp vid 10 | grep -q "/0.00"
-	bridge -d -s mdb get dev br0 grp $grp vid 10 | grep -q "\/0.00"
+	bridge -d -s mdb get dev br0 grp $grp vid 10 | grep -q "/0.00"
```

### File: `tools/testing/selftests/net/forwarding/bridge_locked_port.sh`

**Changed lines:**
```diff
-	bridge link set dev $swp1 learning on locked on mab on
+	bridge link set dev $swp1 learning on locked on mab on
-	tc qdisc del dev $swp1 clsact
+	tc qdisc del dev $swp1 clsact
```

### File: `net/openvswitch/flow_netlink.c`

**Changed lines:**
```diff
+#define OVS_COPY_ACTIONS_MAX_DEPTH 16
-				  u32 mpls_label_count, bool log);
+				  u32 mpls_label_count, bool log,
+				  u32 depth);
-				    u32 mpls_label_count, bool log, bool last)
+				    u32 mpls_label_count, bool log, bool last,
+				    u32 depth)
-				     eth_type, vlan_tci, mpls_label_count, log);
+				     eth_type, vlan_tci, mpls_label_count, log,
+				     depth + 1);
-				     u32 mpls_label_count, bool log)
+				     u32 mpls_label_count, bool log,
+				     u32 depth)
-				     vlan_tci, mpls_label_count, log);
+				     vlan_tci, mpls_label_count, log,
+				     depth + 1);
-				   u32 mpls_label_count, bool log, bool last)
+				   u32 mpls_label_count, bool log, bool last,
+				   u32 depth)
-				     eth_type, vlan_tci, mpls_label_count, log);
+				     eth_type, vlan_tci, mpls_label_count, log,
+				     depth + 1);
-					   bool log, bool last)
+					   bool log, bool last, u32 depth)
-				     eth_type, vlan_tci, mpls_label_count, log);
+				     eth_type, vlan_tci, mpls_label_count, log,
+				     depth + 1);
-				     eth_type, vlan_tci, mpls_label_count, log);
+				     eth_type, vlan_tci, mpls_label_count, log,
+				     depth + 1);
-				  u32 mpls_label_count, bool log)
+				  u32 mpls_label_count, bool log,
+				  u32 depth)
+	if (depth > OVS_COPY_ACTIONS_MAX_DEPTH)
+		return -EOVERFLOW;
+
-						       log, last);
+						       log, last, depth);
-						      log, last);
+						      log, last, depth);
-							      log, last);
+							      log, last,
+							      depth);
-							mpls_label_count, log);
+							mpls_label_count, log,
+							depth);
-				     key->eth.vlan.tci, mpls_label_count, log);
+				     key->eth.vlan.tci, mpls_label_count, log,
+				     0);
```

### File: `tools/testing/selftests/net/openvswitch/openvswitch.sh`

**Changed lines:**
```diff
+	info "Checking clone depth"
+	PRE_TEST=$(dmesg | grep -c "${ERR_MSG}")
+	ovs_add_flow "test_netlink_checks" nv0 \
+		'in_port(1),eth(),eth_type(0x800),ipv4()' \
+		'clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(clone(drop)))))))))))))))))' \
+		>/dev/null 2>&1 && return 1
+	POST_TEST=$(dmesg | grep -c "${ERR_MSG}")
+
+	if [ "$PRE_TEST" == "$POST_TEST" ]; then
+		info "failed - clone depth too large"
+		return 1
+	fi
+
```

### File: `tools/testing/selftests/net/openvswitch/ovs-dpctl.py`

**Changed lines:**
```diff
-        ("OVS_ACTION_ATTR_CLONE", "none"),
+        ("OVS_ACTION_ATTR_CLONE", "recursive"),
-                print_str += datum.dpstr(more)
+                if field[0] == "OVS_ACTION_ATTR_CLONE":
+                    print_str += "clone("
+                    print_str += datum.dpstr(more)
+                    print_str += ")"
+                else:
+                    print_str += datum.dpstr(more)
+        totallen = len(actstr)
+            parencount = 0
-                actstr, reason = parse_extract_field(
-                    actstr,
-                    "drop(",
-                    "([0-9]+)",
-                    lambda x: int(x, 0),
-                    False,
-                    None,
-                )
+                reason = None
+                if actstr.startswith("drop("):
+                    parencount += 1
+
+                    actstr, reason = parse_extract_field(
+                        actstr,
+                        "drop(",
+                        "([0-9]+)",
+                        lambda x: int(x, 0),
+                        False,
+                        None,
+                    )
+
-                    return
+                    actstr = actstr[len("drop"): ]
+                    return (totallen - len(actstr))
+                parencount += 1
-                    actstr += len(flat_act[0])
+                    actstr = actstr[len(flat_act[0]):]
-            if parse_starts_block(actstr, "ct(", False):
+            if parse_starts_block(actstr, "clone(", False):
+                parencount += 1
+                subacts = ovsactions()
+                actstr = actstr[len("clone("):]
+                parsedLen = subacts.parse(actstr)
+                lst = []
+                self["attrs"].append(("OVS_ACTION_ATTR_CLONE", subacts))
+                actstr = actstr[parsedLen:]
+                parsed = True
+            elif parse_starts_block(actstr, "ct(", False):
+                parencount += 1
... (truncated)
```

### File: `net/sched/act_mirred.c`

**Changed lines:**
```diff
-			} else if (m->tcfm_blockid) {
-				m->tcfm_blockid = 0;
```

### File: `drivers/net/ethernet/microchip/lan966x/lan966x_lag.c`

**Changed lines:**
```diff
-		struct net_device *bond = lan966x->ports[lag]->bond;
+		struct lan966x_port *port = lan966x->ports[lag];
+		struct net_device *bond;
-		if (!bond || (visited & BIT(lag)))
+		if (!port || !port->bond || (visited & BIT(lag)))
+		bond = port->bond;
+			if (!port)
+				continue;
+
```

### File: `net/xfrm/xfrm_algo.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("XFRM Algorithm interface");
```

### File: `net/xfrm/xfrm_user.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("XFRM User interface");
```

### File: `net/atm/mpc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Multi-Protocol Over ATM (MPOA) driver");
```

### File: `net/key/af_key.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("PF_KEY socket helpers");
```

### File: `net/6lowpan/core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 over Low-Power Wireless Personal Area Network core module");
```

### File: `net/ipv6/ah6.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 AH transformation helpers");
```

### File: `net/ipv6/esp6.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 ESP transformation helpers");
```

### File: `net/ipv6/ip6_udp_tunnel.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 Foo over UDP tunnel driver");
```

### File: `net/ipv6/mip6.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 Mobility driver");
```

### File: `net/ipv6/sit.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6-in-IPv4 tunnel SIT driver");
```

### File: `net/ipv6/tunnel6.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IP-in-IPv6 tunnel driver");
```

### File: `net/ipv6/xfrm6_tunnel.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 XFRM tunnel driver");
```

### File: `net/ipv4/ah4.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 AH transformation library");
```

### File: `net/ipv4/esp4.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 ESP transformation library");
```

### File: `net/ipv4/ip_gre.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 GRE tunnels over IP library");
```

### File: `net/ipv4/ip_tunnel.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 tunnel implementation library");
```

### File: `net/ipv4/ip_vti.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Virtual (secure) IP tunneling library");
```

### File: `net/ipv4/ipip.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IP/IP protocol decoder library");
```

### File: `net/ipv4/tunnel4.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 XFRM tunnel library");
```

### File: `net/ipv4/udp_tunnel_core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 Foo over UDP tunnel driver");
```

### File: `net/ipv4/xfrm4_tunnel.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 XFRM tunnel driver");
```

### File: `net/sched/em_canid.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ematch classifier to match CAN IDs embedded in skb CAN frames");
```

### File: `net/sched/em_cmp.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ematch classifier for basic data types(8/16/32 bit) against skb data");
```

### File: `net/sched/em_meta.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ematch classifier for various internal kernel metadata, skb metadata and sk metadata");
```

### File: `net/sched/em_nbyte.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ematch classifier for arbitrary skb multi-bytes");
```

### File: `net/sched/em_text.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ematch classifier for embedded text in skbs");
```

### File: `net/sched/em_u32.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ematch skb classifier using 32 bit chunks of data");
```

### File: `drivers/net/ipvlan/ipvtap.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IP-VLAN based tap driver");
```

### File: `drivers/net/dsa/dsa_loop_bdinfo.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("DSA mock-up switch driver");
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
+static int tls_decrypt_async_wait(struct tls_sw_context_rx *ctx)
+{
+	int pending;
+
+	spin_lock_bh(&ctx->decrypt_compl_lock);
+	reinit_completion(&ctx->async_wait.completion);
+	pending = atomic_read(&ctx->decrypt_pending);
+	spin_unlock_bh(&ctx->decrypt_compl_lock);
+	if (pending)
+		crypto_wait_req(-EINPROGRESS, &ctx->async_wait);
+
+	return ctx->async_wait.err;
+}
+
+static int tls_encrypt_async_wait(struct tls_sw_context_tx *ctx)
+{
+	int pending;
+
+	spin_lock_bh(&ctx->encrypt_compl_lock);
+	ctx->async_notify = true;
+
+	pending = atomic_read(&ctx->encrypt_pending);
+	spin_unlock_bh(&ctx->encrypt_compl_lock);
+	if (pending)
+		crypto_wait_req(-EINPROGRESS, &ctx->async_wait);
+	else
+		reinit_completion(&ctx->async_wait.completion);
+
+	/* There can be no concurrent accesses, since we have no
+	 * pending encrypt operations
+	 */
+	WRITE_ONCE(ctx->async_notify, false);
+
+	return ctx->async_wait.err;
+}
+
-	int pending;
-		/* Wait for pending encryptions to get completed */
-		spin_lock_bh(&ctx->encrypt_compl_lock);
-		ctx->async_notify = true;
-
-		pending = atomic_read(&ctx->encrypt_pending);
-		spin_unlock_bh(&ctx->encrypt_compl_lock);
-		if (pending)
-			crypto_wait_req(-EINPROGRESS, &ctx->async_wait);
-		else
-			reinit_completion(&ctx->async_wait.completion);
-
-		/* There can be no concurrent accesses, since we have no
-		 * pending encrypt operations
... (truncated)
```

### File: `include/net/tls.h`

**Changed lines:**
```diff
-	/* protect crypto_wait with encrypt_pending */
-	spinlock_t encrypt_compl_lock;
-	int async_notify;
-	/* protect crypto_wait with decrypt_pending*/
-	spinlock_t decrypt_compl_lock;
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
-	spin_lock_bh(&ctx->decrypt_compl_lock);
-	if (!atomic_dec_return(&ctx->decrypt_pending))
+	if (atomic_dec_and_test(&ctx->decrypt_pending))
-	spin_unlock_bh(&ctx->decrypt_compl_lock);
-	int pending;
-
-	spin_lock_bh(&ctx->decrypt_compl_lock);
-	reinit_completion(&ctx->async_wait.completion);
-	pending = atomic_read(&ctx->decrypt_pending);
-	spin_unlock_bh(&ctx->decrypt_compl_lock);
-	if (pending)
+	if (!atomic_dec_and_test(&ctx->decrypt_pending))
+	atomic_inc(&ctx->decrypt_pending);
+		DEBUG_NET_WARN_ON_ONCE(atomic_read(&ctx->decrypt_pending) < 1);
-	int pending;
-	spin_lock_bh(&ctx->encrypt_compl_lock);
-	pending = atomic_dec_return(&ctx->encrypt_pending);
-
-	if (!pending && ctx->async_notify)
+	if (atomic_dec_and_test(&ctx->encrypt_pending))
-	spin_unlock_bh(&ctx->encrypt_compl_lock);
-	int pending;
-
-	spin_lock_bh(&ctx->encrypt_compl_lock);
-	ctx->async_notify = true;
-
-	pending = atomic_read(&ctx->encrypt_pending);
-	spin_unlock_bh(&ctx->encrypt_compl_lock);
-	if (pending)
+	if (!atomic_dec_and_test(&ctx->encrypt_pending))
-	else
-		reinit_completion(&ctx->async_wait.completion);
-
-	/* There can be no concurrent accesses, since we have no
-	 * pending encrypt operations
-	 */
-	WRITE_ONCE(ctx->async_notify, false);
+	atomic_inc(&ctx->encrypt_pending);
+	DEBUG_NET_WARN_ON_ONCE(atomic_read(&ctx->encrypt_pending) < 1);
-	spin_lock_init(&sw_ctx_tx->encrypt_compl_lock);
+	atomic_set(&sw_ctx_tx->encrypt_pending, 1);
-	spin_lock_init(&sw_ctx_rx->decrypt_compl_lock);
+	atomic_set(&sw_ctx_rx->decrypt_pending, 1);
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
-	bool ready = false;
-		if (rec == first_rec)
-			ready = true;
+		if (rec == first_rec) {
+			/* Schedule the transmission */
+			if (!test_and_set_bit(BIT_TX_SCHEDULED,
+					      &ctx->tx_bitmask))
+				schedule_delayed_work(&ctx->tx_work.work, 1);
+		}
-
-	if (!ready)
-		return;
-
-	/* Schedule the transmission */
-	if (!test_and_set_bit(BIT_TX_SCHEDULED, &ctx->tx_bitmask))
-		schedule_delayed_work(&ctx->tx_work.work, 1);
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
+	/* If requests get too backlogged crypto API returns -EBUSY and calls
+	 * ->complete(-EINPROGRESS) immediately followed by ->complete(0)
+	 * to make waiting for backlog to flush with crypto_wait_req() easier.
+	 * First wait converts -EBUSY -> -EINPROGRESS, and the second one
+	 * -EINPROGRESS -> 0.
+	 * We have a single struct crypto_async_request per direction, this
+	 * scheme doesn't help us, so just ignore the first ->complete().
+	 */
+	if (err == -EINPROGRESS)
+		return;
+
+	if (ret == -EBUSY) {
+		ret = tls_decrypt_async_wait(ctx);
+		ret = ret ?: -EINPROGRESS;
+	}
+	if (err == -EINPROGRESS) /* see the comment in tls_decrypt_done() */
+		return;
+
+	if (rc == -EBUSY) {
+		rc = tls_encrypt_async_wait(ctx);
+		rc = rc ?: -EINPROGRESS;
+	}
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
+	bool free_sgout;
-	struct scatterlist *sgin = aead_req->src;
-	if (sgout != sgin) {
+	if (dctx->free_sgout) {
+	dctx->free_sgout = !!pages;
```

### File: `tools/testing/selftests/net/tls.c`

**Changed lines:**
```diff
-	EXPECT_NE(recv(self->cfd, recv_mem, strlen(test_str_first),
-		       MSG_WAITALL), -1);
+	EXPECT_EQ(recv(self->cfd, recv_mem, strlen(test_str_first),
+		       MSG_WAITALL), strlen(test_str_first));
-	EXPECT_NE(recv(self->cfd, recv_mem, strlen(test_str_second),
-		       MSG_WAITALL), -1);
+	EXPECT_EQ(recv(self->cfd, recv_mem, strlen(test_str_second),
+		       MSG_WAITALL), strlen(test_str_second));
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
-		decrypted += max(err, 0);
```

### File: `Documentation/networking/net_cachelines/tcp_sock.rst`

**Changed lines:**
```diff
-u82                           scaling_ratio                                                   
+u8                            scaling_ratio           read_mostly         read_mostly         tcp_win_from_space
```

### File: `include/linux/tcp.h`

**Changed lines:**
```diff
+	u8	scaling_ratio;	/* see tcp_win_from_space() */
-	u8	scaling_ratio;	/* see tcp_win_from_space() */
```

### File: `net/ipv4/tcp.c`

**Changed lines:**
```diff
-	CACHELINE_ASSERT_GROUP_SIZE(struct tcp_sock, tcp_sock_read_txrx, 31);
+	CACHELINE_ASSERT_GROUP_MEMBER(struct tcp_sock, tcp_sock_read_txrx, scaling_ratio);
+	CACHELINE_ASSERT_GROUP_SIZE(struct tcp_sock, tcp_sock_read_txrx, 32);
```

### File: `Documentation/networking/net_cachelines/tcp_sock.rst`

**Changed lines:**
```diff
-u8:1                          tcp_usec_ts                                                     
+u8:1                          tcp_usec_ts             read_mostly         read_mostly
```

### File: `include/linux/tcp.h`

**Changed lines:**
```diff
+		tcp_usec_ts : 1, /* TSval values in usec */
-		tcp_usec_ts:1, /* TSval values in usec */
-		unused:4;
+		unused:5;
```

### File: `Documentation/networking/net_cachelines/net_device.rst`

**Changed lines:**
```diff
-struct_pcpu_lstats__percpu*         lstats                                                          
-struct_pcpu_sw_netstats__percpu*    tstats                                                          
+struct_pcpu_lstats__percpu*         lstats                  read_mostly                             dev_lstats_add()
+struct_pcpu_sw_netstats__percpu*    tstats                  read_mostly                             dev_sw_netstats_tx_add()
```

### File: `include/linux/netdevice.h`

**Changed lines:**
```diff
+	union {
+		struct pcpu_lstats __percpu		*lstats;
+		struct pcpu_sw_netstats __percpu	*tstats;
+		struct pcpu_dstats __percpu		*dstats;
+	};
-	union {
-		struct pcpu_lstats __percpu		*lstats;
-		struct pcpu_sw_netstats __percpu	*tstats;
-		struct pcpu_dstats __percpu		*dstats;
-	};
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
+	CACHELINE_ASSERT_GROUP_MEMBER(struct net_device, net_device_read_txrx, lstats);
-	CACHELINE_ASSERT_GROUP_SIZE(struct net_device, net_device_read_txrx, 30);
+	CACHELINE_ASSERT_GROUP_SIZE(struct net_device, net_device_read_txrx, 38);
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
-	if (mptcp_send_head(sk))
-		mptcp_sk(sk)->push_pending |= BIT(MPTCP_PUSH_PENDING);
+	if (mptcp_send_head(sk)) {
+		mptcp_data_lock(sk);
+		mptcp_sk(sk)->cb_flags |= BIT(MPTCP_PUSH_PENDING);
+		mptcp_data_unlock(sk);
+	}
-	msk->push_pending = 0;
-		unsigned long flags = (msk->cb_flags & MPTCP_FLAGS_PROCESS_CTX_NEED) |
-				      msk->push_pending;
+		unsigned long flags = (msk->cb_flags & MPTCP_FLAGS_PROCESS_CTX_NEED);
-		msk->push_pending = 0;
```

### File: `net/mptcp/protocol.h`

**Changed lines:**
```diff
-	unsigned long	push_pending;
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
+	if (!msk->rcvspace_init)
+		mptcp_rcv_space_init(msk, msk->first);
+
+	msk->rcvspace_init = 0;
+	msk->rcvspace_init = 1;
-
-	WRITE_ONCE(msk->wnd_end, msk->snd_nxt + tcp_sk(ssk)->snd_wnd);
+	WRITE_ONCE(msk->wnd_end, msk->snd_nxt + tcp_sk(ssk)->snd_wnd);
-
-	mptcp_rcv_space_init(msk, ssk);
```

### File: `net/mptcp/protocol.h`

**Changed lines:**
```diff
-			free_first:1;
+			free_first:1,
+			rcvspace_init:1;
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
+	if (!msk->rcvspace_init)
+		mptcp_rcv_space_init(msk, msk->first);
-		mptcp_rcv_space_init(msk, sk);
-		mptcp_rcv_space_init(msk, sk);
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
-	WRITE_ONCE(msk->write_seq, subflow->idsn + 1);
-	WRITE_ONCE(msk->snd_nxt, msk->write_seq);
-	WRITE_ONCE(msk->snd_una, msk->write_seq);
-	WRITE_ONCE(msk->wnd_end, msk->snd_nxt + tcp_sk(ssk)->snd_wnd);
+	WRITE_ONCE(msk->snd_una, subflow->idsn + 1);
+	WRITE_ONCE(msk->wnd_end, subflow->idsn + 1 + tcp_sk(ssk)->snd_wnd);
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
+	struct mptcp_subflow_context *subflow;
+	struct sock *ssk = msk->first;
-	__mptcp_propagate_sndbuf(sk, msk->first);
+	subflow = mptcp_subflow_ctx(ssk);
+	__mptcp_propagate_sndbuf(sk, ssk);
-		mptcp_rcv_space_init(msk, msk->first);
+		mptcp_rcv_space_init(msk, ssk);
+
+		/* subflow->idsn is always available is TCP_SYN_SENT state,
+		 * even for the FASTOPEN scenarios
+		 */
+		WRITE_ONCE(msk->write_seq, subflow->idsn + 1);
+		WRITE_ONCE(msk->snd_nxt, msk->write_seq);
```

### File: `net/mptcp/fastopen.c`

**Changed lines:**
```diff
-void mptcp_fastopen_gen_msk_ackseq(struct mptcp_sock *msk, struct mptcp_subflow_context *subflow,
-				   const struct mptcp_options_received *mp_opt)
+void __mptcp_fastopen_gen_msk_ackseq(struct mptcp_sock *msk, struct mptcp_subflow_context *subflow,
+				     const struct mptcp_options_received *mp_opt)
-	mptcp_data_lock(sk);
-	mptcp_data_unlock(sk);
```

### File: `net/mptcp/options.c`

**Changed lines:**
```diff
-		subflow->fully_established = 1;
-		WRITE_ONCE(msk->fully_established, true);
-		goto check_notify;
+		goto set_fully_established;
-	mptcp_subflow_fully_established(subflow, mp_opt);
+
+	mptcp_data_lock((struct sock *)msk);
+	__mptcp_subflow_fully_established(msk, subflow, mp_opt);
+	mptcp_data_unlock((struct sock *)msk);
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
+	struct mptcp_subflow_context *subflow;
-	list_add(&mptcp_subflow_ctx(ssk)->node, &msk->conn_list);
+	subflow = mptcp_subflow_ctx(ssk);
+	list_add(&subflow->node, &msk->conn_list);
+
+	if (mp_opt->suboptions & OPTION_MPTCP_MPC_ACK)
+		__mptcp_subflow_fully_established(msk, subflow, mp_opt);
-	WRITE_ONCE(msk->snd_una, subflow->idsn + 1);
-	WRITE_ONCE(msk->wnd_end, subflow->idsn + 1 + tcp_sk(ssk)->snd_wnd);
```

### File: `net/mptcp/protocol.h`

**Changed lines:**
```diff
-void mptcp_subflow_fully_established(struct mptcp_subflow_context *subflow,
-				     const struct mptcp_options_received *mp_opt);
+void __mptcp_subflow_fully_established(struct mptcp_sock *msk,
+				       struct mptcp_subflow_context *subflow,
+				       const struct mptcp_options_received *mp_opt);
-void mptcp_fastopen_gen_msk_ackseq(struct mptcp_sock *msk, struct mptcp_subflow_context *subflow,
-				   const struct mptcp_options_received *mp_opt);
+void __mptcp_fastopen_gen_msk_ackseq(struct mptcp_sock *msk, struct mptcp_subflow_context *subflow,
+				     const struct mptcp_options_received *mp_opt);
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
-static void mptcp_propagate_state(struct sock *sk, struct sock *ssk)
-{
-	struct mptcp_sock *msk = mptcp_sk(sk);
-
-	mptcp_data_lock(sk);
-	if (!sock_owned_by_user(sk)) {
-		__mptcp_sync_state(sk, ssk->sk_state);
-	} else {
-		msk->pending_state = ssk->sk_state;
-		__set_bit(MPTCP_SYNC_STATE, &msk->cb_flags);
-	}
-	mptcp_data_unlock(sk);
-}
-
+static void mptcp_propagate_state(struct sock *sk, struct sock *ssk,
+				  struct mptcp_subflow_context *subflow,
+				  const struct mptcp_options_received *mp_opt)
+{
+	struct mptcp_sock *msk = mptcp_sk(sk);
+
+	mptcp_data_lock(sk);
+	if (mp_opt) {
+		/* Options are available only in the non fallback cases
+		 * avoid updating rx path fields otherwise
+		 */
+		WRITE_ONCE(msk->snd_una, subflow->idsn + 1);
+		WRITE_ONCE(msk->wnd_end, subflow->idsn + 1 + tcp_sk(ssk)->snd_wnd);
+		subflow_set_remote_key(msk, subflow, mp_opt);
+	}
+
+	if (!sock_owned_by_user(sk)) {
+		__mptcp_sync_state(sk, ssk->sk_state);
+	} else {
+		msk->pending_state = ssk->sk_state;
+		__set_bit(MPTCP_SYNC_STATE, &msk->cb_flags);
+	}
+	mptcp_data_unlock(sk);
+}
+
-		subflow_set_remote_key(msk, subflow, &mp_opt);
-		mptcp_propagate_state(parent, sk);
+		mptcp_propagate_state(parent, sk, subflow, &mp_opt);
-		mptcp_propagate_state(parent, sk);
+		mptcp_propagate_state(parent, sk, subflow, NULL);
-void mptcp_subflow_fully_established(struct mptcp_subflow_context *subflow,
-				     const struct mptcp_options_received *mp_opt)
+void __mptcp_subflow_fully_established(struct mptcp_sock *msk,
+				       struct mptcp_subflow_context *subflow,
+				       const struct mptcp_options_received *mp_opt)
-	struct mptcp_sock *msk = mptcp_sk(subflow->conn);
... (truncated)
```

### File: `net/mptcp/pm_userspace.c`

**Changed lines:**
```diff
-	struct mptcp_pm_addr_entry new_entry;
+	struct mptcp_pm_addr_entry *entry = NULL, *e, new_entry;
+	spin_lock_bh(&msk->pm.lock);
+	list_for_each_entry(e, &msk->pm.userspace_pm_local_addr_list, list) {
+		if (mptcp_addresses_equal(&e->addr, skc, false)) {
+			entry = e;
+			break;
+		}
+	}
+	spin_unlock_bh(&msk->pm.lock);
+	if (entry)
+		return entry->addr.id;
+
```

### File: `net/mptcp/protocol.h`

**Changed lines:**
```diff
-	return (1 << sk->sk_state) & (TCPF_ESTABLISHED | TCPF_FIN_WAIT1) &&
+	return (1 << sk->sk_state) &
+	       (TCPF_ESTABLISHED | TCPF_FIN_WAIT1 | TCPF_FIN_WAIT2 | TCPF_CLOSING) &&
```

### File: `.mailmap`

**Changed lines:**
```diff
-Geliang Tang <geliang.tang@linux.dev> <geliang.tang@suse.com>
-Geliang Tang <geliang.tang@linux.dev> <geliangtang@xiaomi.com>
-Geliang Tang <geliang.tang@linux.dev> <geliangtang@gmail.com>
-Geliang Tang <geliang.tang@linux.dev> <geliangtang@163.com>
+Geliang Tang <geliang@kernel.org> <geliang.tang@linux.dev>
+Geliang Tang <geliang@kernel.org> <geliang.tang@suse.com>
+Geliang Tang <geliang@kernel.org> <geliangtang@xiaomi.com>
+Geliang Tang <geliang@kernel.org> <geliangtang@gmail.com>
+Geliang Tang <geliang@kernel.org> <geliangtang@163.com>
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-R:	Geliang Tang <geliang.tang@linux.dev>
+R:	Geliang Tang <geliang@kernel.org>
```

### File: `Documentation/ABI/testing/sysfs-class-net-statistics`

**Changed lines:**
```diff
-What:		/sys/class/<iface>/statistics/collisions
+What:		/sys/class/net/<iface>/statistics/collisions
-What:		/sys/class/<iface>/statistics/multicast
+What:		/sys/class/net/<iface>/statistics/multicast
-What:		/sys/class/<iface>/statistics/rx_bytes
+What:		/sys/class/net/<iface>/statistics/rx_bytes
-What:		/sys/class/<iface>/statistics/rx_compressed
+What:		/sys/class/net/<iface>/statistics/rx_compressed
-What:		/sys/class/<iface>/statistics/rx_crc_errors
+What:		/sys/class/net/<iface>/statistics/rx_crc_errors
-What:		/sys/class/<iface>/statistics/rx_dropped
+What:		/sys/class/net/<iface>/statistics/rx_dropped
-What:		/sys/class/<iface>/statistics/rx_errors
+What:		/sys/class/net/<iface>/statistics/rx_errors
-What:		/sys/class/<iface>/statistics/rx_fifo_errors
+What:		/sys/class/net/<iface>/statistics/rx_fifo_errors
-What:		/sys/class/<iface>/statistics/rx_frame_errors
+What:		/sys/class/net/<iface>/statistics/rx_frame_errors
-What:		/sys/class/<iface>/statistics/rx_length_errors
+What:		/sys/class/net/<iface>/statistics/rx_length_errors
-What:		/sys/class/<iface>/statistics/rx_missed_errors
+What:		/sys/class/net/<iface>/statistics/rx_missed_errors
-What:		/sys/class/<iface>/statistics/rx_nohandler
+What:		/sys/class/net/<iface>/statistics/rx_nohandler
-What:		/sys/class/<iface>/statistics/rx_over_errors
+What:		/sys/class/net/<iface>/statistics/rx_over_errors
-What:		/sys/class/<iface>/statistics/rx_packets
+What:		/sys/class/net/<iface>/statistics/rx_packets
-What:		/sys/class/<iface>/statistics/tx_aborted_errors
+What:		/sys/class/net/<iface>/statistics/tx_aborted_errors
-What:		/sys/class/<iface>/statistics/tx_bytes
+What:		/sys/class/net/<iface>/statistics/tx_bytes
-What:		/sys/class/<iface>/statistics/tx_carrier_errors
+What:		/sys/class/net/<iface>/statistics/tx_carrier_errors
-What:		/sys/class/<iface>/statistics/tx_compressed
+What:		/sys/class/net/<iface>/statistics/tx_compressed
-What:		/sys/class/<iface>/statistics/tx_dropped
+What:		/sys/class/net/<iface>/statistics/tx_dropped
-What:		/sys/class/<iface>/statistics/tx_errors
+What:		/sys/class/net/<iface>/statistics/tx_errors
-What:		/sys/class/<iface>/statistics/tx_fifo_errors
+What:		/sys/class/net/<iface>/statistics/tx_fifo_errors
-What:		/sys/class/<iface>/statistics/tx_heartbeat_errors
+What:		/sys/class/net/<iface>/statistics/tx_heartbeat_errors
-What:		/sys/class/<iface>/statistics/tx_packets
+What:		/sys/class/net/<iface>/statistics/tx_packets
-What:		/sys/class/<iface>/statistics/tx_window_errors
+What:		/sys/class/net/<iface>/statistics/tx_window_errors
```

### File: `drivers/net/ethernet/intel/i40e/i40e_virtchnl_pf.c`

**Changed lines:**
```diff
+/**
+ * i40e_can_vf_change_mac
+ * @vf: pointer to the VF info
+ *
+ * Return true if the VF is allowed to change its MAC filters, false otherwise
+ */
+static bool i40e_can_vf_change_mac(struct i40e_vf *vf)
+{
+	/* If the VF MAC address has been set administratively (via the
+	 * ndo_set_vf_mac command), then deny permission to the VF to
+	 * add/delete unicast MAC addresses, unless the VF is trusted
+	 */
+	if (vf->pf_set_mac && !vf->trusted)
+		return false;
+
+	return true;
+}
+
-		if (!test_bit(I40E_VIRTCHNL_VF_CAP_PRIVILEGE, &vf->vf_caps) &&
-		    !is_multicast_ether_addr(addr) && vf->pf_set_mac &&
+		if (!i40e_can_vf_change_mac(vf) &&
+		    !is_multicast_ether_addr(addr) &&
-		if (ether_addr_equal(al->list[i].addr, vf->default_lan_addr.addr))
-			was_unimac_deleted = true;
-	for (i = 0; i < al->num_elements; i++)
+	for (i = 0; i < al->num_elements; i++) {
+		const u8 *addr = al->list[i].addr;
+
+		/* Allow to delete VF primary MAC only if it was not set
+		 * administratively by PF or if VF is trusted.
+		 */
+		if (ether_addr_equal(addr, vf->default_lan_addr.addr) &&
+		    i40e_can_vf_change_mac(vf))
+			was_unimac_deleted = true;
+		else
+			continue;
+
+	}
```

### File: `tools/testing/selftests/net/ip_local_port_range.c`

**Changed lines:**
```diff
+#ifndef IPPROTO_MPTCP
+#define IPPROTO_MPTCP 262
+#endif
+
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
-	for (v = 0; v < pf->hw.func_caps.num_vsis; v++) {
+	for (v = 0; v < pf->num_alloc_vsi; v++) {
```

### File: `drivers/net/ethernet/intel/i40e/i40e_dcb.c`

**Changed lines:**
```diff
-			 I40E_PRTDCB_RETSTCC_ETSTC_SHIFT);
+			 I40E_PRTDCB_RETSTCC_ETSTC_MASK);
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
-	int pf_q, err, q_end;
+	int pf_q, q_end;
-	for (pf_q = vsi->base_queue; pf_q < q_end; pf_q++) {
-		err = i40e_control_wait_rx_q(pf, pf_q, false);
-		if (err)
-			dev_info(&pf->pdev->dev,
-				 "VSI seid %d Rx ring %d disable timeout\n",
-				 vsi->seid, pf_q);
-	}
+	for (pf_q = vsi->base_queue; pf_q < q_end; pf_q++)
+		i40e_control_rx_q(pf, pf_q, false);
-	pf_q = vsi->base_queue;
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
-	int pf_q, q_end;
+	u32 pf_q, tx_q_end, rx_q_end;
-	q_end = vsi->base_queue + vsi->num_queue_pairs;
-	for (pf_q = vsi->base_queue; pf_q < q_end; pf_q++)
-		i40e_pre_tx_queue_cfg(&pf->hw, (u32)pf_q, false);
+	tx_q_end = vsi->base_queue +
+		vsi->alloc_queue_pairs * (i40e_enabled_xdp_vsi(vsi) ? 2 : 1);
+	for (pf_q = vsi->base_queue; pf_q < tx_q_end; pf_q++)
+		i40e_pre_tx_queue_cfg(&pf->hw, pf_q, false);
-	for (pf_q = vsi->base_queue; pf_q < q_end; pf_q++)
+	rx_q_end = vsi->base_queue + vsi->num_queue_pairs;
+	for (pf_q = vsi->base_queue; pf_q < rx_q_end; pf_q++)
-	for (pf_q = vsi->base_queue; pf_q < q_end; pf_q++)
+	for (pf_q = vsi->base_queue; pf_q < tx_q_end; pf_q++)
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwxgmac2_core.c`

**Changed lines:**
```diff
-static const char * const dpp_rx_err = "Read Rx Descriptor Parity checker Error";
-static const char * const dpp_tx_err = "Read Tx Descriptor Parity checker Error";
+#define DPP_RX_ERR "Read Rx Descriptor Parity checker Error"
+#define DPP_TX_ERR "Read Tx Descriptor Parity checker Error"
+
-	{ true, "TDPES0", dpp_tx_err },
-	{ true, "TDPES1", dpp_tx_err },
-	{ true, "TDPES2", dpp_tx_err },
-	{ true, "TDPES3", dpp_tx_err },
-	{ true, "TDPES4", dpp_tx_err },
-	{ true, "TDPES5", dpp_tx_err },
-	{ true, "TDPES6", dpp_tx_err },
-	{ true, "TDPES7", dpp_tx_err },
-	{ true, "TDPES8", dpp_tx_err },
-	{ true, "TDPES9", dpp_tx_err },
-	{ true, "TDPES10", dpp_tx_err },
-	{ true, "TDPES11", dpp_tx_err },
-	{ true, "TDPES12", dpp_tx_err },
-	{ true, "TDPES13", dpp_tx_err },
-	{ true, "TDPES14", dpp_tx_err },
-	{ true, "TDPES15", dpp_tx_err },
-	{ true, "RDPES0", dpp_rx_err },
-	{ true, "RDPES1", dpp_rx_err },
-	{ true, "RDPES2", dpp_rx_err },
-	{ true, "RDPES3", dpp_rx_err },
-	{ true, "RDPES4", dpp_rx_err },
-	{ true, "RDPES5", dpp_rx_err },
-	{ true, "RDPES6", dpp_rx_err },
-	{ true, "RDPES7", dpp_rx_err },
-	{ true, "RDPES8", dpp_rx_err },
-	{ true, "RDPES9", dpp_rx_err },
-	{ true, "RDPES10", dpp_rx_err },
-	{ true, "RDPES11", dpp_rx_err },
-	{ true, "RDPES12", dpp_rx_err },
-	{ true, "RDPES13", dpp_rx_err },
-	{ true, "RDPES14", dpp_rx_err },
-	{ true, "RDPES15", dpp_rx_err },
+	{ true, "TDPES0", DPP_TX_ERR },
+	{ true, "TDPES1", DPP_TX_ERR },
+	{ true, "TDPES2", DPP_TX_ERR },
+	{ true, "TDPES3", DPP_TX_ERR },
+	{ true, "TDPES4", DPP_TX_ERR },
+	{ true, "TDPES5", DPP_TX_ERR },
+	{ true, "TDPES6", DPP_TX_ERR },
+	{ true, "TDPES7", DPP_TX_ERR },
+	{ true, "TDPES8", DPP_TX_ERR },
+	{ true, "TDPES9", DPP_TX_ERR },
+	{ true, "TDPES10", DPP_TX_ERR },
+	{ true, "TDPES11", DPP_TX_ERR },
+	{ true, "TDPES12", DPP_TX_ERR },
... (truncated)
```

### File: `drivers/net/ethernet/pensando/ionic/ionic_txrx.c`

**Changed lines:**
```diff
+	if (unlikely(!budget))
+		return budget;
+
+	if (unlikely(!budget))
+		return budget;
+
+	if (unlikely(!budget))
+		return budget;
+
```

### File: `drivers/net/ethernet/amd/pds_core/main.c`

**Changed lines:**
```diff
+	if (pdsc->pdev->is_virtfn)
+		return;
+
+	if (pdsc->pdev->is_virtfn)
+		return;
+
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
-	list_add_tail(&name_node->list, &dev->name_node->list);
+	list_add_tail_rcu(&name_node->list, &dev->name_node->list);
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
-	size_t size;
+	unsigned int cnt = 0;
+
+	rcu_read_lock();
+	list_for_each_entry_rcu(name_node, &dev->name_node->list, list)
+		cnt++;
+	rcu_read_unlock();
-	if (list_empty(&dev->name_node->list))
+	if (!cnt)
-	size = nla_total_size(0);
-	list_for_each_entry(name_node, &dev->name_node->list, list)
-		size += nla_total_size(ALTIFNAMSIZ);
-	return size;
+
+	return nla_total_size(0) + cnt * nla_total_size(ALTIFNAMSIZ);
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

### File: `drivers/connector/cn_proc.c`

**Changed lines:**
```diff
-	if (cn_netlink_send_mult(msg, msg->len, 0, CN_IDX_PROC, GFP_NOWAIT,
-			     cn_filter, (void *)filter_data) == -ESRCH)
-		atomic_set(&proc_event_num_listeners, 0);
+	cn_netlink_send_mult(msg, msg->len, 0, CN_IDX_PROC, GFP_NOWAIT,
+			     cn_filter, (void *)filter_data);
```

### File: `net/unix/garbage.c`

**Changed lines:**
```diff
-	list_for_each_entry_safe(u, next, &gc_candidates, link) {
-		struct sk_buff *skb = u->oob_skb;
+	while (!list_empty(&gc_candidates)) {
+		u = list_entry(gc_candidates.next, struct unix_sock, link);
+		if (u->oob_skb) {
+			struct sk_buff *skb = u->oob_skb;
-		if (skb) {
```

### File: `drivers/net/ethernet/ti/Kconfig`

**Changed lines:**
```diff
+	depends on PTP_1588_CLOCK_OPTIONAL
```

### File: `tools/testing/selftests/net/gro.sh`

**Changed lines:**
```diff
+    if [[ ${test} == "large" && -n "${KSFT_MACHINE_SLOW}" && \
+          ${exit_code} -ne 0 ]]; then
+        echo "Ignoring errors due to slow environment" 1>&2
+        exit_code=0
+    fi
```

### File: `tools/testing/selftests/net/so_txtime.sh`

**Changed lines:**
```diff
+readonly ksft_skip=4
-do_test() {
+run_test() {
+
+do_test() {
+	run_test $@
+	[ $? -ne 0 ] && ret=1
+}
+
+do_fail_test() {
+	run_test $@
+	[ $? -eq 0 ] && ret=1
+}
+
+set +e
+ret=0
-	! do_test 4 tai a,-1 a,-1
-	! do_test 6 tai a,0 a,0
+	do_fail_test 4 tai a,-1 a,-1
+	do_fail_test 6 tai a,0 a,0
+	[ $ret -eq 0 ] && ret=$ksft_skip
-echo OK. All tests passed
+if [ $ret -eq 0 ]; then
+	echo OK. All tests passed
+elif [[ $ret -ne $ksft_skip && -n "$KSFT_MACHINE_SLOW" ]]; then
+	echo "Ignoring errors due to slow environment" 1>&2
+	ret=0
+fi
+exit $ret
```

### File: `tools/testing/selftests/net/net_helper.sh`

**Changed lines:**
```diff
-	local port_hex
+	local pattern
-	port_hex="$(printf "%04X" "${port}")"
+	pattern=":$(printf "%04X" "${port}") "
+
+	# for tcp protocol additionally check the socket state
+	[ ${protocol} = "tcp" ] && pattern="${pattern}0A"
-		if ip netns exec "${listener_ns}" cat /proc/net/"${protocol}"* | \
-		   grep -q "${port_hex}"; then
+		if ip netns exec "${listener_ns}" awk '{print $2" "$4}' \
+		   /proc/net/"${protocol}"* | grep -q "${pattern}"; then
```

### File: `tools/testing/selftests/net/pmtu.sh`

**Changed lines:**
```diff
-		${ns_b} socat -T 3 -u -6 TCP-LISTEN:50000 STDOUT > $tmpoutfile &
+		${ns_b} socat -T 3 -u -6 TCP-LISTEN:50000,reuseaddr STDOUT > $tmpoutfile &
+		wait ${socat_pid}
-		wait ${socat_pid}
```

### File: `drivers/net/ethernet/marvell/octeontx2/af/rvu_npc.c`

**Changed lines:**
```diff
-static int npc_mcam_verify_pf_func(struct rvu *rvu,
-				   struct mcam_entry *entry_data, u8 intf,
-				   u16 pcifunc)
-{
-	u16 pf_func, pf_func_mask;
-
-	if (is_npc_intf_rx(intf))
-		return 0;
-
-	pf_func_mask = (entry_data->kw_mask[0] >> 32) &
-		NPC_KEX_PF_FUNC_MASK;
-	pf_func = (entry_data->kw[0] >> 32) & NPC_KEX_PF_FUNC_MASK;
-
-	pf_func = be16_to_cpu((__force __be16)pf_func);
-	if (pf_func_mask != NPC_KEX_PF_FUNC_MASK ||
-	    ((pf_func & ~RVU_PFVF_FUNC_MASK) !=
-	     (pcifunc & ~RVU_PFVF_FUNC_MASK)))
-		return -EINVAL;
-
-	return 0;
-}
-
-	if (!is_pffunc_af(pcifunc) &&
-	    npc_mcam_verify_pf_func(rvu, &req->entry_data, req->intf, pcifunc)) {
-		rc = NPC_MCAM_INVALID_REQ;
-		goto exit;
-	}
-
-	if (npc_mcam_verify_pf_func(rvu, &req->entry_data, req->intf,
-				    req->hdr.pcifunc))
-		return NPC_MCAM_INVALID_REQ;
-
```

### File: `net/smc/af_smc.c`

**Changed lines:**
```diff
+		smc->sk.sk_socket->wq.fasync_list = NULL;
```

### File: `drivers/net/ethernet/brocade/bna/bnad.c`

**Changed lines:**
```diff
-bnad_tx_cleanup(struct delayed_work *work)
+bnad_tx_cleanup(struct work_struct *work)
-		container_of(work, struct bnad_tx_info, tx_cleanup_work);
+		container_of(work, struct bnad_tx_info, tx_cleanup_work.work);
-bnad_rx_cleanup(void *work)
+bnad_rx_cleanup(struct work_struct *work)
-	INIT_DELAYED_WORK(&tx_info->tx_cleanup_work,
-			(work_func_t)bnad_tx_cleanup);
+	INIT_DELAYED_WORK(&tx_info->tx_cleanup_work, bnad_tx_cleanup);
-	INIT_WORK(&rx_info->rx_cleanup_work,
-			(work_func_t)(bnad_rx_cleanup));
+	INIT_WORK(&rx_info->rx_cleanup_work, bnad_rx_cleanup);
```

### File: `drivers/net/ethernet/ti/cpts.c`

**Changed lines:**
```diff
+static void cpts_clk_unregister(void *clk)
+{
+	clk_hw_unregister_mux(clk);
+}
+
+static void cpts_clk_del_provider(void *np)
+{
+	of_clk_del_provider(np);
+}
+
-	ret = devm_add_action_or_reset(cpts->dev,
-				       (void(*)(void *))clk_hw_unregister_mux,
-				       clk_hw);
+	ret = devm_add_action_or_reset(cpts->dev, cpts_clk_unregister, clk_hw);
-	ret = devm_add_action_or_reset(cpts->dev,
-				       (void(*)(void *))of_clk_del_provider,
+	ret = devm_add_action_or_reset(cpts->dev, cpts_clk_del_provider,
- j1939_socks_lock
- active_session_list_lock
- sk_session_queue_lock
```

### File: `net/can/j1939/j1939-priv.h`

**Changed lines:**
```diff
-	spinlock_t j1939_socks_lock;
+	rwlock_t j1939_socks_lock;
```

### File: `net/can/j1939/main.c`

**Changed lines:**
```diff
-	spin_lock_init(&priv->j1939_socks_lock);
+	rwlock_init(&priv->j1939_socks_lock);
```

### File: `net/can/j1939/socket.c`

**Changed lines:**
```diff
-	spin_lock_bh(&priv->j1939_socks_lock);
+	write_lock_bh(&priv->j1939_socks_lock);
-	spin_unlock_bh(&priv->j1939_socks_lock);
+	write_unlock_bh(&priv->j1939_socks_lock);
-	spin_lock_bh(&priv->j1939_socks_lock);
+	write_lock_bh(&priv->j1939_socks_lock);
-	spin_unlock_bh(&priv->j1939_socks_lock);
+	write_unlock_bh(&priv->j1939_socks_lock);
-	spin_lock_bh(&priv->j1939_socks_lock);
+	read_lock_bh(&priv->j1939_socks_lock);
-	spin_unlock_bh(&priv->j1939_socks_lock);
+	read_unlock_bh(&priv->j1939_socks_lock);
-	spin_lock_bh(&priv->j1939_socks_lock);
+	read_lock_bh(&priv->j1939_socks_lock);
-	spin_unlock_bh(&priv->j1939_socks_lock);
+	read_unlock_bh(&priv->j1939_socks_lock);
-	spin_lock_bh(&priv->j1939_socks_lock);
+	read_lock_bh(&priv->j1939_socks_lock);
-	spin_unlock_bh(&priv->j1939_socks_lock);
+	read_unlock_bh(&priv->j1939_socks_lock);
-	spin_lock_bh(&priv->j1939_socks_lock);
+	read_lock_bh(&priv->j1939_socks_lock);
-	spin_unlock_bh(&priv->j1939_socks_lock);
+	read_unlock_bh(&priv->j1939_socks_lock);
```

### File: `net/can/j1939/j1939-priv.h`

**Changed lines:**
```diff
+	spinlock_t filters_lock;
```

### File: `net/can/j1939/socket.c`

**Changed lines:**
```diff
-	const struct j1939_filter *f = jsk->filters;
-	int nfilter = jsk->nfilters;
+	const struct j1939_filter *f;
+	int nfilter;
+
+	spin_lock_bh(&jsk->filters_lock);
+
+	f = jsk->filters;
+	nfilter = jsk->nfilters;
-		return true;
+		goto filter_match_found;
-		return true;
+		goto filter_match_found;
+
+	spin_unlock_bh(&jsk->filters_lock);
+
+filter_match_found:
+	spin_unlock_bh(&jsk->filters_lock);
+	return true;
+	spin_lock_init(&jsk->filters_lock);
+		spin_lock_bh(&jsk->filters_lock);
+		spin_unlock_bh(&jsk->filters_lock);
```

### File: `drivers/net/can/dev/netlink.c`

**Changed lines:**
```diff
-			can_calc_tdco(&priv->tdc, priv->tdc_const, &priv->data_bittiming,
+			can_calc_tdco(&priv->tdc, priv->tdc_const, &dbt,
```

### File: `drivers/net/ethernet/intel/igb/igb.h`

**Changed lines:**
```diff
-	char fw_version[32];
+	char fw_version[48];
```

### File: `drivers/net/ethernet/intel/igb/igb_main.c`

**Changed lines:**
```diff
-	char *lbuf;
-			lbuf = kasprintf(GFP_KERNEL, "%2d.%2d-%d",
-					 fw.invm_major, fw.invm_minor,
-					 fw.invm_img_type);
+			snprintf(adapter->fw_version,
+				 sizeof(adapter->fw_version),
+				 "%2d.%2d-%d",
+				 fw.invm_major, fw.invm_minor,
+				 fw.invm_img_type);
-			lbuf = kasprintf(GFP_KERNEL, "%d.%d, 0x%08x, %d.%d.%d",
-					 fw.eep_major, fw.eep_minor,
-					 fw.etrack_id, fw.or_major, fw.or_build,
-					 fw.or_patch);
+			snprintf(adapter->fw_version,
+				 sizeof(adapter->fw_version),
+				 "%d.%d, 0x%08x, %d.%d.%d",
+				 fw.eep_major, fw.eep_minor, fw.etrack_id,
+				 fw.or_major, fw.or_build, fw.or_patch);
-			lbuf = kasprintf(GFP_KERNEL, "%d.%d, 0x%08x",
-					 fw.eep_major, fw.eep_minor,
-					 fw.etrack_id);
+			snprintf(adapter->fw_version,
+				 sizeof(adapter->fw_version),
+				 "%d.%d, 0x%08x",
+				 fw.eep_major, fw.eep_minor, fw.etrack_id);
-			lbuf = kasprintf(GFP_KERNEL, "%d.%d.%d", fw.eep_major,
-					 fw.eep_minor, fw.eep_build);
+			snprintf(adapter->fw_version,
+				 sizeof(adapter->fw_version),
+				 "%d.%d.%d",
+				 fw.eep_major, fw.eep_minor, fw.eep_build);
-
-	/* the truncate happens here if it doesn't fit */
-	strscpy(adapter->fw_version, lbuf, sizeof(adapter->fw_version));
-	kfree(lbuf);
```

### File: `drivers/net/ethernet/intel/igc/igc_phy.c`

**Changed lines:**
```diff
-
-	/* Temporary workaround - should be removed when PHY will implement
-	 * IEEE registers as properly
-	 */
-	/* hw->phy.ops.write_reg(hw, PHY_CONTROL, mii_reg);*/
+	hw->phy.ops.write_reg(hw, PHY_CONTROL, mii_reg);
```

### File: `net/netfilter/nft_set_pipapo.h`

**Changed lines:**
```diff
- * @field_count		Amount of fields in set
+ * @field_count:	Amount of fields in set
- * @rcu			Matching data is swapped on commits
+ * @rcu:		Matching data is swapped on commits
-j DNAT --to-destination 192.168.0.10:21000-21010
```

### File: `net/netfilter/nf_nat_core.c`

**Changed lines:**
```diff
-	else
+	else if ((range->flags & NF_NAT_RANGE_PROTO_RANDOM_ALL) ||
+		 maniptype != NF_NAT_MANIP_DST)
+	else
+		off = 0;
```

### File: `net/netfilter/nft_flow_offload.c`

**Changed lines:**
```diff
+	__set_bit(NF_FLOW_HW_BIDIRECTIONAL, &flow->flags);
```

### File: `drivers/net/ethernet/intel/ice/ice_lag.c`

**Changed lines:**
```diff
+/**
+ * ice_pkg_has_lport_extract - check if lport extraction supported
+ * @hw: HW struct
+ */
+static bool ice_pkg_has_lport_extract(struct ice_hw *hw)
+{
+	int i;
+
+	for (i = 0; i < hw->blk[ICE_BLK_SW].es.count; i++) {
+		u16 offset;
+		u8 fv_prot;
+
+		ice_find_prot_off(hw, ICE_BLK_SW, ICE_SW_DEFAULT_PROFILE, i,
+				  &fv_prot, &offset);
+		if (fv_prot == ICE_FV_PROT_MDID &&
+		    offset == ICE_LP_EXT_BUF_OFFSET)
+			return true;
+	}
+	return false;
+}
+
- * ice_lag_init_feature_support_flag - Check for NVM support for LAG
+ * ice_lag_init_feature_support_flag - Check for package and NVM support for LAG
-	if (caps->sriov_lag)
+	if (caps->sriov_lag && ice_pkg_has_lport_extract(&pf->hw))
```

### File: `drivers/net/ethernet/intel/ice/ice_lag.h`

**Changed lines:**
```diff
+#define ICE_SW_DEFAULT_PROFILE		0
+#define ICE_FV_PROT_MDID		255
+#define ICE_LP_EXT_BUF_OFFSET		32
```

### File: `tools/testing/selftests/net/tls.c`

**Changed lines:**
```diff
-		EXPECT_EQ(poll(&pfd, 1, 5), 0);
+		EXPECT_EQ(poll(&pfd, 1, 20), 0);
-		EXPECT_EQ(poll(&pfd, 1, 5), 1);
+		EXPECT_EQ(poll(&pfd, 1, 20), 1);
```

### File: `net/ipv4/ip_output.c`

**Changed lines:**
```diff
+	bool paged, hold_tskey, extra_uref = false;
-	bool paged, extra_uref = false;
-	if (cork->tx_flags & SKBTX_ANY_TSTAMP &&
-	    READ_ONCE(sk->sk_tsflags) & SOF_TIMESTAMPING_OPT_ID)
-		tskey = atomic_inc_return(&sk->sk_tskey) - 1;
-
+	hold_tskey = cork->tx_flags & SKBTX_ANY_TSTAMP &&
+		     READ_ONCE(sk->sk_tsflags) & SOF_TIMESTAMPING_OPT_ID;
+	if (hold_tskey)
+		tskey = atomic_inc_return(&sk->sk_tskey) - 1;
+
+	if (hold_tskey)
+		atomic_dec(&sk->sk_tskey);
```

### File: `net/ipv6/ip6_output.c`

**Changed lines:**
```diff
+	bool paged, hold_tskey, extra_uref = false;
-	bool paged, extra_uref = false;
-	if (cork->tx_flags & SKBTX_ANY_TSTAMP &&
-	    READ_ONCE(sk->sk_tsflags) & SOF_TIMESTAMPING_OPT_ID)
-		tskey = atomic_inc_return(&sk->sk_tskey) - 1;
-
+	hold_tskey = cork->tx_flags & SKBTX_ANY_TSTAMP &&
+		     READ_ONCE(sk->sk_tsflags) & SOF_TIMESTAMPING_OPT_ID;
+	if (hold_tskey)
+		tskey = atomic_inc_return(&sk->sk_tskey) - 1;
+
+	if (hold_tskey)
+		atomic_dec(&sk->sk_tskey);
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp_intf.c`

**Changed lines:**
```diff
+	if (!buffer_pg)
+		return -ENOMEM;
+	netif_napi_del(&intf->tx_napi);
```

### File: `net/sctp/inqueue.c`

**Changed lines:**
```diff
+/* Properly release the chunk which is being worked on. */
+static inline void sctp_inq_chunk_free(struct sctp_chunk *chunk)
+{
+	if (chunk->head_skb)
+		chunk->skb = chunk->head_skb;
+	sctp_chunk_free(chunk);
+}
+
-		sctp_chunk_free(queue->in_progress);
+		sctp_inq_chunk_free(queue->in_progress);
-			if (chunk->head_skb)
-				chunk->skb = chunk->head_skb;
-			sctp_chunk_free(chunk);
+			sctp_inq_chunk_free(chunk);
```

### File: `drivers/net/ppp/pppoe.c`

**Changed lines:**
```diff
-	if (sk->sk_state & PPPOX_BOUND) {
-		error = -EIO;
-		goto end;
-	}
+	if (sk->sk_state & PPPOX_BOUND)
+		return -EIO;
-	if (error < 0)
-		goto end;
+	if (!skb)
+		return error;
-	if (skb) {
-		total_len = min_t(size_t, total_len, skb->len);
-		error = skb_copy_datagram_msg(skb, 0, m, total_len);
-		if (error == 0) {
-			consume_skb(skb);
-			return total_len;
-		}
+	total_len = min_t(size_t, total_len, skb->len);
+	error = skb_copy_datagram_msg(skb, 0, m, total_len);
+	if (error == 0) {
+		consume_skb(skb);
+		return total_len;
-end:
```

### File: `drivers/net/ethernet/renesas/ravb_main.c`

**Changed lines:**
```diff
+	int rx_packets = 0;
-	int boguscnt;
+	int i;
-	boguscnt = priv->dirty_rx[q] + priv->num_rx_ring[q] - priv->cur_rx[q];
+	limit = priv->dirty_rx[q] + priv->num_rx_ring[q] - priv->cur_rx[q];
-	boguscnt = min(boguscnt, *quota);
-	limit = boguscnt;
-	while (desc->die_dt != DT_FEMPTY) {
+	for (i = 0; i < limit && rx_packets < *quota && desc->die_dt != DT_FEMPTY; i++) {
-		if (--boguscnt < 0)
-			break;
-
-				stats->rx_packets++;
+				rx_packets++;
-				stats->rx_packets++;
+				rx_packets++;
-	*quota -= limit - (++boguscnt);
-
-	return boguscnt <= 0;
+	stats->rx_packets += rx_packets;
+	*quota -= rx_packets;
+	return *quota == 0;
```

### File: `drivers/net/xen-netback/netback.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Xen backend network device module");
```

### File: `drivers/net/ieee802154/fakelb.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IEEE 802.15.4 loopback driver");
```

### File: `drivers/net/plip/plip.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("PLIP (parallel port) network module");
```

### File: `drivers/net/fddi/skfp/skfddi.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("SysKonnect FDDI PCI driver");
```

### File: `drivers/net/ppp/bsd_comp.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("PPP BSD-Compress compression module");
```

### File: `drivers/net/ppp/ppp_async.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("PPP async serial channel module");
```

### File: `drivers/net/ppp/ppp_deflate.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("PPP Deflate compression module");
```

### File: `drivers/net/ppp/ppp_generic.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Generic PPP layer driver");
```

### File: `drivers/net/ppp/ppp_synctty.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("PPP synchronous TTY channel module");
```

### File: `drivers/net/phy/mdio_devres.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Network MDIO bus devres helpers");
```

### File: `drivers/net/arcnet/arc-rawmode.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet raw mode packet interface module");
```

### File: `drivers/net/arcnet/arc-rimi.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet COM90xx RIM I chipset driver");
```

### File: `drivers/net/arcnet/capmode.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet CAP mode packet interface module");
```

### File: `drivers/net/arcnet/com20020-pci.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet COM20020 chipset PCI driver");
```

### File: `drivers/net/arcnet/com20020.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet COM20020 chipset core driver");
```

### File: `drivers/net/arcnet/com20020_cs.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet COM20020 chipset PCMCIA driver");
```

### File: `drivers/net/arcnet/com90io.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet COM90xx IO mapped chipset driver");
```

### File: `drivers/net/arcnet/com90xx.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCnet COM90xx normal chipset driver");
```

### File: `drivers/net/arcnet/rfc1051.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCNet packet format (RFC 1051) module");
```

### File: `drivers/net/arcnet/rfc1201.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ARCNet packet format (RFC 1201) module");
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0a0b79ea55de8514e1750884e5fec77f9fdd01ee

### Commit Message
```
[PATCH] media: pvrusb2: fix uaf in pvr2_context_set_notify

[Syzbot reported]
BUG: KASAN: slab-use-after-free in pvr2_context_set_notify+0x2c4/0x310 drivers/media/usb/pvrusb2/pvrusb2-context.c:35
Read of size 4 at addr ffff888113aeb0d8 by task kworker/1:1/26

CPU: 1 PID: 26 Comm: kworker/1:1 Not tainted 6.8.0-rc1-syzkaller-00046-gf1a27f081c1f #0
Hardware name: Google Google Compute Engine/Google Compute Engine, BIOS Google 01/25/2024
Workqueue: usb_hub_wq hub_event
Call Trace:
 <TASK>
 __dump_stack lib/dump_stack.c:88 [inline]
 dump_stack_lvl+0xd9/0x1b0 lib/dump_stack.c:106
 print_address_description mm/kasan/report.c:377 [inline]
 print_report+0xc4/0x620 mm/kasan/report.c:488
 kasan_report+0xda/0x110 mm/kasan/report.c:601
 pvr2_context_set_notify+0x2c4/0x310 drivers/media/usb/pvrusb2/pvrusb2-context.c:35
 pvr2_context_notify drivers/media/usb/pvrusb2/pvrusb2-context.c:95 [inline]
 pvr2_context_disconnect+0x94/0xb0 drivers/media/usb/pvrusb2/pvrusb2-context.c:272

Freed by task 906:
kasan_save_stack+0x33/0x50 mm/kasan/common.c:47
kasan_save_track+0x14/0x30 mm/kasan/common.c:68
kasan_save_free_info+0x3f/0x60 mm/kasan/generic.c:640
poison_slab_object mm/kasan/common.c:241 [inline]
__kasan_slab_free+0x106/0x1b0 mm/kasan/common.c:257
kasan_slab_free include/linux/kasan.h:184 [inline]
slab_free_hook mm/slub.c:2121 [inline]
slab_free mm/slub.c:4299 [inline]
kfree+0x105/0x340 mm/slub.c:4409
pvr2_context_check drivers/media/usb/pvrusb2/pvrusb2-context.c:137 [inline]
pvr2_context_thread_func+0x69d/0x960 drivers/media/usb/pvrusb2/pvrusb2-context.c:158

[Analyze]
Task A set disconnect_flag = !0, which resulted in Task B's condition being met
and releasing mp, leading to this issue.

[Fix]
Place the disconnect_flag assignment operation after all code in pvr2_context_disconnect()
to avoid this issue.

Reported-and-tested-by: syzbot+ce750e124675d4599449@syzkaller.appspotmail.com
Fixes: e5be15c63804 ("V4L/DVB (7711): pvrusb2: Fix race on module unload")
Signed-off-by: Edward Adam D
```

### File: `drivers/media/usb/pvrusb2/pvrusb2-context.c`

**Changed lines:**
```diff
-	mp->disconnect_flag = !0;
+	mp->disconnect_flag = !0;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=88bae831f3810e02c9c951233c7ee662aa13dc2c

### Commit Message
```
[PATCH] usb: typec: ucsi: Add qcm6490-pmic-glink as needing PDOS
 quirk

The QCM6490 Linux Android firmware needs this workaround as well. Add it
to the list.

Acked-by: Heikki Krogerus <heikki.krogerus@linux.intel.com>
Reviewed-by: Dmitry Baryshkov <dmitry.baryshkov@linaro.org>
Signed-off-by: Luca Weiss <luca.weiss@fairphone.com>
Link: https://lore.kernel.org/r/20240208-fp5-pmic-glink-v2-2-4837d4abd5a4@fairphone.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/typec/ucsi/ucsi_glink.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `drivers/usb/typec/ucsi/ucsi_glink.c`

**Changed lines:**
```diff
+	{ .compatible = "qcom,qcm6490-pmic-glink", .data = (void *)UCSI_NO_PARTNER_PDOS, },
```
