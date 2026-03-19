# Patch Context: SYZBOT-916742d5d24f6c25

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=1722389b0d863056d78287a120a1d6cadb8d4f7b

### Commit Message
```
[PATCH 01/34] selftests/bpf: fexit_sleep: Fix stack allocation for
 arm64

On ARM64 the stack pointer should be aligned at a 16 byte boundary or
the SPAlignmentFault can occur. The fexit_sleep selftest allocates the
stack for the child process as a character array, this is not guaranteed
to be aligned at 16 bytes.

Because of the SPAlignmentFault, the child process is killed before it
can do the nanosleep call and hence fentry_cnt remains as 0. This causes
the main thread to hang on the following line:

while (READ_ONCE(fexit_skel->bss->fentry_cnt) != 2);

Fix this by allocating the stack using mmap() as described in the
example in the man page of clone().

Remove the fexit_sleep test from the DENYLIST of arm64.

Fixes: eddbe8e65214 ("selftest/bpf: Add a test to check trampoline freeing logic.")
Signed-off-by: Puranjay Mohan <puranjay@kernel.org>
Signed-off-by: Daniel Borkmann <daniel@iogearbox.net>
Link: https://lore.kernel.org/bpf/20240715173327.8657-1-puranjay@kernel.org
---
 tools/testing/selftests/bpf/DENYLIST.aarch64         | 1 -
 tools/testing/selftests/bpf/prog_tests/fexit_sleep.c | 8 +++++++-
 2 files changed, 7 insertions(+), 2 deletions(-)
```

### File: `tools/testing/selftests/bpf/DENYLIST.aarch64`

**Changed lines:**
```diff
-fexit_sleep                                      # The test never returns. The remaining tests cannot start.
```

### File: `tools/testing/selftests/bpf/prog_tests/fexit_sleep.c`

**Changed lines:**
```diff
-static char child_stack[STACK_SIZE];
+	char *child_stack = NULL;
+	child_stack = mmap(NULL, STACK_SIZE, PROT_READ | PROT_WRITE, MAP_PRIVATE |
+			   MAP_ANONYMOUS | MAP_STACK, -1, 0);
+	if (!ASSERT_NEQ(child_stack, MAP_FAILED, "mmap"))
+		goto cleanup;
+
+	munmap(child_stack, STACK_SIZE);
```

### File: `.mailmap`

**Changed lines:**
```diff
+Naveen N Rao <naveen@kernel.org> <naveen.n.rao@linux.ibm.com>
+Naveen N Rao <naveen@kernel.org> <naveen.n.rao@linux.vnet.ibm.com>
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Naveen N. Rao <naveen.n.rao@linux.ibm.com>
+M:	Naveen N Rao <naveen@kernel.org>
-M:	Naveen N. Rao <naveen.n.rao@linux.ibm.com>
+M:	Naveen N Rao <naveen@kernel.org>
-R:	Naveen N. Rao <naveen.n.rao@linux.ibm.com>
+R:	Naveen N Rao <naveen@kernel.org>
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Naveen N Rao <naveen@kernel.org>
+M:	Hari Bathini <hbathini@linux.ibm.com>
+M:	Christophe Leroy <christophe.leroy@csgroup.eu>
+R:	Naveen N Rao <naveen@kernel.org>
```

### File: `tools/lib/bpf/btf_dump.c`

**Changed lines:**
```diff
-			 * going to pretend there are no args for such case.
+			 * going to emit valid empty args (void) syntax for
+			 * such case. Similarly and conveniently, valid
+			 * no args case can be special-cased here as well.
-			if (vlen == 1 && p->type == 0) {
-				btf_dump_printf(d, ")");
+			if (vlen == 0 || (vlen == 1 && p->type == 0)) {
+				btf_dump_printf(d, "void)");
```

### File: `tools/testing/selftests/bpf/progs/btf_dump_test_case_multidim.c`

**Changed lines:**
```diff
-typedef int * (*fn_ptr_arr_t[11])();
+typedef int * (*fn_ptr_arr_t[11])(void);
-typedef int * (*fn_ptr_multiarr_t[12][13])();
+typedef int * (*fn_ptr_multiarr_t[12][13])(void);
```

### File: `tools/testing/selftests/bpf/progs/btf_dump_test_case_syntax.c`

**Changed lines:**
```diff
- *   typedef const fn_output_outer_t (* fn_output_inner_t)();
+ *   typedef const fn_output_outer_t (* fn_output_inner_t)(void);
-typedef char * (* (* const fn_ptr_arr2_t[5])())(char * (*)(int));
+typedef char * (* (* const fn_ptr_arr2_t[5])(void))(char * (*)(int));
```

### File: `tools/bpf/bpftool/prog.c`

**Changed lines:**
```diff
-		"                 cgroup/sendmsg°unix | cgroup/recvmsg4 | cgroup/recvmsg6 | cgroup/recvmsg_unix |\n"
+		"                 cgroup/sendmsg_unix | cgroup/recvmsg4 | cgroup/recvmsg6 | cgroup/recvmsg_unix |\n"
```

### File: `net/unix/af_unix.c`

**Changed lines:**
```diff
+	struct unix_sock *u = unix_sk(sk);
+	struct sk_buff *skb;
+	int err;
+
-	return unix_read_skb(sk, recv_actor);
+	mutex_lock(&u->iolock);
+	skb = skb_recv_datagram(sk, MSG_DONTWAIT, &err);
+	mutex_unlock(&u->iolock);
+	if (!skb)
+		return err;
+
+#if IS_ENABLED(CONFIG_AF_UNIX_OOB)
+	if (unlikely(skb == READ_ONCE(u->oob_skb))) {
+		bool drop = false;
+
+		unix_state_lock(sk);
+
+		if (sock_flag(sk, SOCK_DEAD)) {
+			unix_state_unlock(sk);
+			kfree_skb(skb);
+			return -ECONNRESET;
+		}
+
+		spin_lock(&sk->sk_receive_queue.lock);
+		if (likely(skb == u->oob_skb)) {
+			WRITE_ONCE(u->oob_skb, NULL);
+			drop = true;
+		}
+		spin_unlock(&sk->sk_receive_queue.lock);
+
+		unix_state_unlock(sk);
+
+		if (drop) {
+			WARN_ON_ONCE(skb_unref(skb));
+			kfree_skb(skb);
+			return -EAGAIN;
+		}
+	}
+#endif
+
+	return recv_actor(sk, skb);
```

### File: `net/unix/unix_bpf.c`

**Changed lines:**
```diff
+	if (flags & MSG_OOB)
+		return -EOPNOTSUPP;
+
```

### File: `tools/testing/selftests/bpf/prog_tests/sockmap_listen.c`

**Changed lines:**
```diff
-	if (socketpair(AF_UNIX, SOCK_DGRAM | SOCK_NONBLOCK, 0, sfd))
+	if (socketpair(AF_UNIX, type | SOCK_NONBLOCK, 0, sfd))
-
```

### File: `tools/testing/selftests/bpf/prog_tests/sockmap_listen.c`

**Changed lines:**
```diff
+#define NO_FLAGS 0
+
-				     int verd_mapfd, enum redir_mode mode)
+				     int verd_mapfd, enum redir_mode mode,
+				     int send_flags)
-	n = write(cli1, "a", 1);
-	if (n < 0)
-		FAIL_ERRNO("%s: write", log_prefix);
+	n = xsend(cli1, "a", 1, send_flags);
-		FAIL("%s: incomplete write", log_prefix);
+		FAIL("%s: incomplete send", log_prefix);
-	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, -1, verd_mapfd, mode);
+	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, -1, verd_mapfd,
+				 mode, NO_FLAGS);
-	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, -1, verd_mapfd, mode);
+	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, -1, verd_mapfd,
+				 mode, NO_FLAGS);
-	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, -1, verd_mapfd, mode);
+	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, -1, verd_mapfd,
+				 mode, NO_FLAGS);
-static void unix_inet_redir_to_connected(int family, int type,
-					int sock_mapfd, int nop_mapfd,
-					int verd_mapfd,
-					enum redir_mode mode)
+static void unix_inet_redir_to_connected(int family, int type, int sock_mapfd,
+					 int nop_mapfd, int verd_mapfd,
+					 enum redir_mode mode, int send_flags)
-	pairs_redir_to_connected(c0, p0, c1, p1,
-				 sock_mapfd, nop_mapfd, verd_mapfd, mode);
+	pairs_redir_to_connected(c0, p0, c1, p1, sock_mapfd, nop_mapfd,
+				 verd_mapfd, mode, send_flags);
-				     REDIR_EGRESS);
+				     REDIR_EGRESS, NO_FLAGS);
-				     REDIR_EGRESS);
+				     REDIR_EGRESS, NO_FLAGS);
-				     REDIR_EGRESS);
+				     REDIR_EGRESS, NO_FLAGS);
-				     REDIR_EGRESS);
+				     REDIR_EGRESS, NO_FLAGS);
+
-				     REDIR_INGRESS);
+				     REDIR_INGRESS, NO_FLAGS);
-				     REDIR_INGRESS);
+				     REDIR_INGRESS, NO_FLAGS);
-				     REDIR_INGRESS);
+				     REDIR_INGRESS, NO_FLAGS);
-				     REDIR_INGRESS);
+				     REDIR_INGRESS, NO_FLAGS);
```

### File: `tools/testing/selftests/bpf/prog_tests/sockmap_listen.c`

**Changed lines:**
```diff
-	n = xsend(cli1, "a", 1, send_flags);
-	if (n == 0)
+	/* Last byte is OOB data when send_flags has MSG_OOB bit set */
+	n = xsend(cli1, "ab", 2, send_flags);
+	if (n >= 0 && n < 2)
-	if (n < 1)
+	if (n < 2)
+
+	if (send_flags & MSG_OOB) {
+		/* Check that we can't read OOB while in sockmap */
+		errno = 0;
+		n = recv(peer1, &b, 1, MSG_OOB | MSG_DONTWAIT);
+		if (n != -1 || errno != EOPNOTSUPP)
+			FAIL("%s: recv(MSG_OOB): expected EOPNOTSUPP: retval=%d errno=%d",
+			     log_prefix, n, errno);
+
+		/* Remove peer1 from sockmap */
+		xbpf_map_delete_elem(sock_mapfd, &(int){ 1 });
+
+		/* Check that OOB was dropped on redirect */
+		errno = 0;
+		n = recv(peer1, &b, 1, MSG_OOB | MSG_DONTWAIT);
+		if (n != -1 || errno != EINVAL)
+			FAIL("%s: recv(MSG_OOB): expected EINVAL: retval=%d errno=%d",
+			     log_prefix, n, errno);
+	}
+	/* MSG_OOB not supported by AF_UNIX SOCK_DGRAM */
+	unix_inet_redir_to_connected(family, SOCK_STREAM,
+				     sock_map, nop_map, verdict_map,
+				     REDIR_EGRESS, MSG_OOB);
+
+	/* MSG_OOB not supported by AF_UNIX SOCK_DGRAM */
+	unix_inet_redir_to_connected(family, SOCK_STREAM,
+				     sock_map, nop_map, verdict_map,
+				     REDIR_INGRESS, MSG_OOB);
+
```

### File: `kernel/events/core.c`

**Changed lines:**
```diff
-	if (prog->aux->func_cnt == 0) {
-		perf_event_ksymbol(PERF_RECORD_KSYMBOL_TYPE_BPF,
-				   (u64)(unsigned long)prog->bpf_func,
-				   prog->jited_len, unregister,
-				   prog->aux->ksym.name);
-	} else {
-		for (i = 0; i < prog->aux->func_cnt; i++) {
-			struct bpf_prog *subprog = prog->aux->func[i];
-
-			perf_event_ksymbol(
-				PERF_RECORD_KSYMBOL_TYPE_BPF,
-				(u64)(unsigned long)subprog->bpf_func,
-				subprog->jited_len, unregister,
-				subprog->aux->ksym.name);
-		}
+	perf_event_ksymbol(PERF_RECORD_KSYMBOL_TYPE_BPF,
+			   (u64)(unsigned long)prog->bpf_func,
+			   prog->jited_len, unregister,
+			   prog->aux->ksym.name);
+
+	for (i = 1; i < prog->aux->func_cnt; i++) {
+		struct bpf_prog *subprog = prog->aux->func[i];
+
+		perf_event_ksymbol(
+			PERF_RECORD_KSYMBOL_TYPE_BPF,
+			(u64)(unsigned long)subprog->bpf_func,
+			subprog->jited_len, unregister,
+			subprog->aux->ksym.name);
```

### File: `tools/bpf/resolve_btfids/main.c`

**Changed lines:**
```diff
-			BUILD_BUG_ON(set8->pairs != &set8->pairs[0].id);
+			BUILD_BUG_ON((u32 *)set8->pairs != &set8->pairs[0].id);
```

### File: `net/ipv4/route.c`

**Changed lines:**
```diff
-			.flowi4_tos = RT_TOS(iph->tos),
+			.flowi4_tos = iph->tos & IPTOS_RT_MASK,
```

### File: `net/l2tp/l2tp_core.c`

**Changed lines:**
```diff
+	spin_lock_bh(&pn->l2tp_session_idr_lock);
+
-		goto err_tlock;
+		goto out;
-		spin_lock_bh(&pn->l2tp_session_idr_lock);
-		spin_unlock_bh(&pn->l2tp_session_idr_lock);
-		spin_lock_bh(&pn->l2tp_session_idr_lock);
-		spin_unlock_bh(&pn->l2tp_session_idr_lock);
-		goto err_tlock;
+		goto out;
-
-	spin_unlock_bh(&tunnel->list_lock);
-	spin_lock_bh(&pn->l2tp_session_idr_lock);
-	spin_unlock_bh(&pn->l2tp_session_idr_lock);
-
-	trace_register_session(session);
-	return 0;
-
-err_tlock:
+out:
+	spin_unlock_bh(&pn->l2tp_session_idr_lock);
+	if (!err)
+		trace_register_session(session);
+
-		/* Remove from the per-tunnel list */
+		spin_lock_bh(&pn->l2tp_session_idr_lock);
+
+		/* Remove from the per-tunnel list */
-		spin_unlock_bh(&tunnel->list_lock);
-		spin_lock_bh(&pn->l2tp_session_idr_lock);
+
+		spin_unlock_bh(&tunnel->list_lock);
```

### File: `drivers/net/ethernet/mediatek/airoha_eth.c`

**Changed lines:**
```diff
-#define MBI_RX_AGE_SEL_MASK		GENMASK(18, 17)
+#define MBI_RX_AGE_SEL_MASK		GENMASK(26, 25)
```

### File: `drivers/net/bonding/bond_main.c`

**Changed lines:**
```diff
+/* must be called in RCU critical section or with RTNL held */
-	struct slave *slave;
-
-	rcu_read_lock();
-	slave = rcu_dereference(bond->curr_active_slave);
-	rcu_read_unlock();
+	struct slave *slave = rcu_dereference_rtnl(bond->curr_active_slave);
```

### File: `drivers/net/ethernet/intel/ice/ice_ethtool_fdir.c`

**Changed lines:**
```diff
-static int ice_fdir_num_avail_fltr(struct ice_hw *hw, struct ice_vsi *vsi)
+int ice_fdir_num_avail_fltr(struct ice_hw *hw, struct ice_vsi *vsi)
```

### File: `drivers/net/ethernet/intel/ice/ice_fdir.h`

**Changed lines:**
```diff
+struct ice_vsi;
+
+int ice_fdir_num_avail_fltr(struct ice_hw *hw, struct ice_vsi *vsi);
```

### File: `drivers/net/ethernet/intel/ice/ice_virtchnl_fdir.c`

**Changed lines:**
```diff
+
+	fdir->fdir_fltr_cnt_total = 0;
+	vf->fdir.fdir_fltr_cnt_total++;
+	vf->fdir.fdir_fltr_cnt_total--;
+	struct ice_vsi *vf_vsi;
+	vf_vsi = ice_get_vf_vsi(vf);
+
+#define ICE_VF_MAX_FDIR_FILTERS	128
+	if (!ice_fdir_num_avail_fltr(&pf->hw, vf_vsi) ||
+	    vf->fdir.fdir_fltr_cnt_total >= ICE_VF_MAX_FDIR_FILTERS) {
+		v_ret = VIRTCHNL_STATUS_ERR_PARAM;
+		dev_err(dev, "Max number of FDIR filters for VF %d is reached\n",
+			vf->vf_id);
+		goto err_exit;
+	}
+
```

### File: `drivers/net/ethernet/intel/ice/ice_virtchnl_fdir.h`

**Changed lines:**
```diff
+	u16 fdir_fltr_cnt_total;
```

### File: `drivers/net/ethernet/intel/ice/ice_switch.c`

**Changed lines:**
```diff
-		recps[idx].need_pass_l2 = root_bufs.content.act_ctrl &
-					  ICE_AQ_RECIPE_ACT_NEED_PASS_L2;
-		recps[idx].allow_pass_l2 = root_bufs.content.act_ctrl &
-					   ICE_AQ_RECIPE_ACT_ALLOW_PASS_L2;
+		recps[idx].need_pass_l2 = !!(root_bufs.content.act_ctrl &
+					     ICE_AQ_RECIPE_ACT_NEED_PASS_L2);
+		recps[idx].allow_pass_l2 = !!(root_bufs.content.act_ctrl &
+					      ICE_AQ_RECIPE_ACT_ALLOW_PASS_L2);
```

### File: `net/netfilter/nft_set_pipapo_avx2.c`

**Changed lines:**
```diff
-	if (unlikely(!irq_fpu_usable()))
-		return nft_pipapo_lookup(net, set, key, ext);
+	local_bh_disable();
+
+	if (unlikely(!irq_fpu_usable())) {
+		bool fallback_res = nft_pipapo_lookup(net, set, key, ext);
+
+		local_bh_enable();
+		return fallback_res;
+	}
+		local_bh_enable();
+	local_bh_enable();
```

### File: `net/tipc/udp_media.c`

**Changed lines:**
```diff
-	else
+	else {
+		return 1;
+	}
+
```

### File: `tools/testing/selftests/net/forwarding/bridge_fdb_learning_limit.sh`

**Changed lines:**
```diff
+check_fdb_n_learned_support()
+{
+	if ! ip link help bridge 2>&1 | grep -q "fdb_max_learned"; then
+		echo "SKIP: iproute2 too old, missing bridge max learned support"
+		exit $ksft_skip
+	fi
+
+	ip link add dev br0 type bridge
+	local learned=$(fdb_get_n_learned)
+	ip link del dev br0
+	if [ "$learned" == "null" ]; then
+		echo "SKIP: kernel too old; bridge fdb_n_learned feature not supported."
+		exit $ksft_skip
+	fi
+}
+
+check_fdb_n_learned_support
+
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwmac4_core.c`

**Changed lines:**
```diff
-				    __le16 perfect_match, bool is_double)
+				    u16 perfect_match, bool is_double)
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwxgmac2_core.c`

**Changed lines:**
```diff
-				      __le16 perfect_match, bool is_double)
+				      u16 perfect_match, bool is_double)
```

### File: `drivers/net/ethernet/stmicro/stmmac/hwif.h`

**Changed lines:**
```diff
-				 __le16 perfect_match, bool is_double);
+				 u16 perfect_match, bool is_double);
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
-	__le16 pmatch = 0;
+	u16 pmatch = 0;
-		pmatch = cpu_to_le16(vid);
+		pmatch = vid;
```

### File: `net/ipv4/nexthop.c`

**Changed lines:**
```diff
-		p->id = nhg->nh_entries[i].nh->id;
-		p->weight = nhg->nh_entries[i].weight - 1;
-		p += 1;
+		*p++ = (struct nexthop_grp) {
+			.id = nhg->nh_entries[i].nh->id,
+			.weight = nhg->nh_entries[i].weight - 1,
+		};
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Jay Vosburgh <j.vosburgh@gmail.com>
+M:	Jay Vosburgh <jv@jvosburgh.net>
-S:	Supported
-W:	http://sourceforge.net/projects/bonding/
+S:	Maintained
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+NETCONSOLE
+M:	Breno Leitao <leitao@debian.org>
+S:	Maintained
+F:	Documentation/networking/netconsole.rst
+F:	drivers/net/netconsole.c
+
```

### File: `drivers/net/ethernet/mediatek/mtk_eth_soc.c`

**Changed lines:**
```diff
-	free_netdev(eth->dummy_dev);
-
+	free_netdev(eth->dummy_dev);
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
-		/* Due to header grow, MSS needs to be downgraded. */
-		if (!(flags & BPF_F_ADJ_ROOM_FIXED_GSO))
-			skb_decrease_gso_size(shinfo, len_diff);
-
+
+		/* Due to header growth, MSS needs to be downgraded.
+		 * There is a BUG_ON() when segmenting the frag_list with
+		 * head_frag true, so linearize the skb after downgrading
+		 * the MSS.
+		 */
+		if (!(flags & BPF_F_ADJ_ROOM_FIXED_GSO)) {
+			skb_decrease_gso_size(shinfo, len_diff);
+			if (shinfo->frag_list)
+				return skb_linearize(skb);
+		}
```

### File: `Documentation/networking/xsk-tx-metadata.rst`

**Changed lines:**
```diff
-The headroom for the metadata is reserved via ``tx_metadata_len`` in
-``struct xdp_umem_reg``. The metadata length is therefore the same for
-every socket that shares the same umem. The metadata layout is a fixed UAPI,
-refer to ``union xsk_tx_metadata`` in ``include/uapi/linux/if_xdp.h``.
-Thus, generally, the ``tx_metadata_len`` field above should contain
-``sizeof(union xsk_tx_metadata)``.
+The headroom for the metadata is reserved via ``tx_metadata_len`` and
+``XDP_UMEM_TX_METADATA_LEN`` flag in ``struct xdp_umem_reg``. The metadata
+length is therefore the same for every socket that shares the same umem.
+The metadata layout is a fixed UAPI, refer to ``union xsk_tx_metadata`` in
+``include/uapi/linux/if_xdp.h``. Thus, generally, the ``tx_metadata_len``
+field above should contain ``sizeof(union xsk_tx_metadata)``.
+
+Note that in the original implementation the ``XDP_UMEM_TX_METADATA_LEN``
+flag was not required. Applications might attempt to create a umem
+with a flag first and if it fails, do another attempt without a flag.
```

### File: `include/uapi/linux/if_xdp.h`

**Changed lines:**
```diff
+/* Request to reserve tx_metadata_len bytes of per-chunk metadata.
+ */
+#define XDP_UMEM_TX_METADATA_LEN	(1 << 2)
+
```

### File: `net/xdp/xdp_umem.c`

**Changed lines:**
```diff
+		XDP_UMEM_TX_METADATA_LEN | \
-	if (mr->tx_metadata_len >= 256 || mr->tx_metadata_len % 8)
-		return -EINVAL;
+	if (mr->flags & XDP_UMEM_TX_METADATA_LEN) {
+		if (mr->tx_metadata_len >= 256 || mr->tx_metadata_len % 8)
+			return -EINVAL;
+		umem->tx_metadata_len = mr->tx_metadata_len;
+	}
-	umem->tx_metadata_len = mr->tx_metadata_len;
```

### File: `tools/include/uapi/linux/if_xdp.h`

**Changed lines:**
```diff
+/* Request to reserve tx_metadata_len bytes of per-chunk metadata.
+ */
+#define XDP_UMEM_TX_METADATA_LEN	(1 << 2)
+
```

### File: `tools/testing/selftests/bpf/prog_tests/xdp_metadata.c`

**Changed lines:**
```diff
-		.flags = XDP_UMEM_UNALIGNED_CHUNK_FLAG | XDP_UMEM_TX_SW_CSUM,
+		.flags = XDP_UMEM_UNALIGNED_CHUNK_FLAG | XDP_UMEM_TX_SW_CSUM |
+			 XDP_UMEM_TX_METADATA_LEN,
```

### File: `net/ipv4/tcp_input.c`

**Changed lines:**
```diff
-
-		if (sk->sk_socket)
-			goto consume;
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
+	memset(&rxr->xdp_rxq, 0, sizeof(struct xdp_rxq_info));
+	rc = xdp_rxq_info_reg(&clone->xdp_rxq, bp->dev, idx, 0);
+	if (rc < 0)
+		goto err_page_pool_destroy;
+
+	rc = xdp_rxq_info_reg_mem_model(&clone->xdp_rxq,
+					MEM_TYPE_PAGE_POOL,
+					clone->page_pool);
+	if (rc)
+		goto err_rxq_info_unreg;
+
+err_rxq_info_unreg:
+	xdp_rxq_info_unreg(&clone->xdp_rxq);
+err_page_pool_destroy:
+	xdp_rxq_info_unreg(&rxr->xdp_rxq);
+
+	rxr->xdp_rxq = clone->xdp_rxq;
```

### File: `drivers/net/ethernet/google/gve/gve_tx_dqo.c`

**Changed lines:**
```diff
+	int prev_frag_size;
+	prev_frag_size = skb_headlen(skb);
+
+			if (prev_frag_size > GVE_TX_MAX_BUF_SIZE_DQO) {
+				int prev_frag_remain = prev_frag_size %
+					GVE_TX_MAX_BUF_SIZE_DQO;
+
+				/* If the last descriptor of the previous frag
+				 * is less than cur_seg_size, the segment will
+				 * span two descriptors in the previous frag.
+				 * Since max gso size (9728) is less than
+				 * GVE_TX_MAX_BUF_SIZE_DQO, it is impossible
+				 * for the segment to span more than two
+				 * descriptors.
+				 */
+				if (prev_frag_remain &&
+				    cur_seg_size > prev_frag_remain)
+					cur_seg_num_bufs++;
+			}
-		cur_seg_size += skb_frag_size(&shinfo->frags[i]);
+		prev_frag_size = skb_frag_size(&shinfo->frags[i]);
+		cur_seg_size += prev_frag_size;
```

### File: `drivers/isdn/hardware/mISDN/hfcmulti.c`

**Changed lines:**
```diff
-	int i, ii, temp, len = 0;
+	int i, ii, temp, tmp_len, len = 0;
+	tmp_len = (*sp)->len;
-		len = (*sp)->len;
+		len = tmp_len;
-		len = (*sp)->len;
+		len = tmp_len;
```

### File: `drivers/net/tap.c`

**Changed lines:**
```diff
+	if (unlikely(xdp->data_end - xdp->data < ETH_HLEN)) {
+		err = -EINVAL;
+		goto err;
+	}
+
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
+	if (unlikely(datasize < ETH_HLEN))
+		return -EINVAL;
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4b1270902609ef0d935ed2faa2ea6d122bd148f5

### Commit Message
```
[PATCH] most: usb: Fix use-after-free in hdm_disconnect

hdm_disconnect() calls most_deregister_interface(), which eventually
unregisters the MOST interface device with device_unregister(iface->dev).
If that drops the last reference, the device core may call release_mdev()
immediately while hdm_disconnect() is still executing.

The old code also freed several mdev-owned allocations in
hdm_disconnect() and then performed additional put_device() calls.
Depending on refcount order, this could lead to use-after-free or
double-free when release_mdev() ran (or when unregister paths also
performed puts).

Fix by moving the frees of mdev-owned allocations into release_mdev(),
so they happen exactly once when the device is truly released, and by
dropping the extra put_device() calls in hdm_disconnect() that are
redundant after device_unregister() and most_deregister_interface().

This addresses the KASAN slab-use-after-free reported by syzbot in
hdm_disconnect(). See report and stack traces in the bug link below.

Reported-by: syzbot+916742d5d24f6c254761@syzkaller.appspotmail.com
Cc: stable <stable@kernel.org>
Closes: https://syzkaller.appspot.com/bug?extid=916742d5d24f6c254761
Fixes: 97a6f772f36b ("drivers: most: add USB adapter driver")
Signed-off-by: Victoria Votokina <Victoria.Votokina@kaspersky.com>
Link: https://patch.msgid.link/20251010105241.4087114-2-Victoria.Votokina@kaspersky.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/most/most_usb.c | 11 ++++-------
 1 file changed, 4 insertions(+), 7 deletions(-)
```

### File: `drivers/most/most_usb.c`

**Changed lines:**
```diff
+	kfree(mdev->busy_urbs);
+	kfree(mdev->cap);
+	kfree(mdev->conf);
+	kfree(mdev->ep_address);
-
-	kfree(mdev->busy_urbs);
-	kfree(mdev->cap);
-	kfree(mdev->conf);
-	kfree(mdev->ep_address);
-	put_device(&mdev->dci->dev);
-	put_device(&mdev->dev);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e04c78d86a9699d136910cfc0bdcf01087e3267e

### Commit Message
```
[PATCH] Linux 6.16-rc2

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

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=933069701c1b507825b514317d4edd5d3fd9d417

### Commit Message
```
[PATCH 1/4] ksmbd: remove duplicate SMB2 Oplock levels definitions

smb/common already have SMB2 Oplock levels definitions, remove duplicate
definitions in server.

Signed-off-by: ChenXiaoSong <chenxiaosong@kylinos.cn>
Acked-by: Namjae Jeon <linkinjeon@kernel.org>
Signed-off-by: Steve French <stfrench@microsoft.com>
---
 fs/smb/server/oplock.h | 7 -------
 1 file changed, 7 deletions(-)
```

### File: `fs/smb/server/oplock.h`

**Changed lines:**
```diff
-/* SMB2 Oplock levels */
-#define SMB2_OPLOCK_LEVEL_NONE          0x00
-#define SMB2_OPLOCK_LEVEL_II            0x01
-#define SMB2_OPLOCK_LEVEL_EXCLUSIVE     0x08
-#define SMB2_OPLOCK_LEVEL_BATCH         0x09
-#define SMB2_OPLOCK_LEVEL_LEASE         0xFF
-
```

### File: `fs/smb/server/connection.h`

**Changed lines:**
```diff
-	struct ksmbd_conn		*conn;
-	struct ksmbd_transport_ops	*ops;
+	struct ksmbd_conn			*conn;
+	const struct ksmbd_transport_ops	*ops;
```

### File: `fs/smb/server/transport_rdma.c`

**Changed lines:**
```diff
-static struct ksmbd_transport_ops ksmbd_smb_direct_transport_ops;
+static const struct ksmbd_transport_ops ksmbd_smb_direct_transport_ops;
-static struct ksmbd_transport_ops ksmbd_smb_direct_transport_ops = {
+static const struct ksmbd_transport_ops ksmbd_smb_direct_transport_ops = {
```

### File: `fs/smb/server/transport_tcp.c`

**Changed lines:**
```diff
-static struct ksmbd_transport_ops ksmbd_tcp_transport_ops;
+static const struct ksmbd_transport_ops ksmbd_tcp_transport_ops;
-static struct ksmbd_transport_ops ksmbd_tcp_transport_ops = {
+static const struct ksmbd_transport_ops ksmbd_tcp_transport_ops = {
```

### File: `fs/smb/server/vfs_cache.c`

**Changed lines:**
```diff
-	if (fp && fp->conn) {
+	if (fp && (fp->conn ||
+		   (fp->durable_scavenger_timeout &&
+		    (fp->durable_scavenger_timeout <
+		     jiffies_to_msecs(jiffies))))) {
+	if (fp->durable_timeout)
+		fp->durable_scavenger_timeout =
+			jiffies_to_msecs(jiffies) + fp->durable_timeout;
+
```

### File: `fs/smb/server/vfs_cache.h`

**Changed lines:**
```diff
+	int				durable_scavenger_timeout;
```

### File: `fs/smb/server/mgmt/user_session.c`

**Changed lines:**
```diff
+	ksmbd_launch_ksmbd_durable_scavenger();
+	ksmbd_launch_ksmbd_durable_scavenger();
```

### File: `fs/smb/server/server.c`

**Changed lines:**
```diff
+	ksmbd_stop_durable_scavenger();
```

### File: `fs/smb/server/server.h`

**Changed lines:**
```diff
+	struct task_struct	*dh_task;
```

### File: `fs/smb/server/smb2pdu.c`

**Changed lines:**
```diff
-						300000);
+						DURABLE_HANDLE_MAX_TIMEOUT);
```

### File: `fs/smb/server/smb2pdu.h`

**Changed lines:**
```diff
+#define DURABLE_HANDLE_MAX_TIMEOUT	300000
+
```

### File: `fs/smb/server/vfs_cache.c`

**Changed lines:**
```diff
+#include <linux/kthread.h>
+#include <linux/freezer.h>
+#include "server.h"
+static bool durable_scavenger_running;
+static DEFINE_MUTEX(durable_scavenger_lock);
+static wait_queue_head_t dh_wq;
+
-	write_lock(&global_ft.lock);
+}
+
+static void ksmbd_remove_durable_fd(struct ksmbd_file *fp)
+{
+	write_lock(&global_ft.lock);
+	__ksmbd_remove_durable_fd(fp);
+	if (waitqueue_active(&dh_wq))
+		wake_up(&dh_wq);
-	__ksmbd_remove_durable_fd(fp);
+	ksmbd_remove_durable_fd(fp);
+static bool ksmbd_durable_scavenger_alive(void)
+{
+	mutex_lock(&durable_scavenger_lock);
+	if (!durable_scavenger_running) {
+		mutex_unlock(&durable_scavenger_lock);
+		return false;
+	}
+	mutex_unlock(&durable_scavenger_lock);
+
+	if (kthread_should_stop())
+		return false;
+
+	if (idr_is_empty(global_ft.idr))
+		return false;
+
+	return true;
+}
+
+static void ksmbd_scavenger_dispose_dh(struct list_head *head)
+{
+	while (!list_empty(head)) {
+		struct ksmbd_file *fp;
+
+		fp = list_first_entry(head, struct ksmbd_file, node);
+		list_del_init(&fp->node);
+		__ksmbd_close_fd(NULL, fp);
+	}
+}
+
+static int ksmbd_durable_scavenger(void *dummy)
+{
+	struct ksmbd_file *fp = NULL;
... (truncated)
```

### File: `fs/smb/server/vfs_cache.h`

**Changed lines:**
```diff
+void ksmbd_launch_ksmbd_durable_scavenger(void);
+void ksmbd_stop_durable_scavenger(void);
```
