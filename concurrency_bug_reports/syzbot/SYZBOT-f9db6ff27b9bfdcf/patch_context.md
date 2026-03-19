# Patch Context: SYZBOT-f9db6ff27b9bfdcf

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=89cdf9d556016a54ff6ddd62324aa5ec790c05cc

### Commit Message
```
[PATCH 01/84] net: sched: Fill in MODULE_DESCRIPTION for act_gate

W=1 builds now warn if module is built without a MODULE_DESCRIPTION().

Gate is the only TC action that is lacking such description.
Fill MODULE_DESCRIPTION for Gate TC ACTION.

Signed-off-by: Victor Nogueira <victor@mojatatu.com>
Acked-by: Jamal Hadi Salim <jhs@mojatatu.com>
Reviewed-by: Vinicius Costa Gomes <vinicius.gomes@intel.com>
Link: https://lore.kernel.org/r/20231027155045.46291-2-victor@mojatatu.com
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 net/sched/act_gate.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `net/sched/act_gate.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("TC gate action");
```

### File: `net/sched/cls_basic.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("TC basic classifier");
```

### File: `net/sched/cls_cgroup.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("TC cgroup classifier");
```

### File: `net/sched/cls_fw.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("SKB mark based TC classifier");
```

### File: `net/sched/cls_route.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Routing table realm based TC classifier");
```

### File: `net/sched/cls_u32.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Universal 32bit based TC Classifier");
```

### File: `net/sched/sch_cbs.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Credit Based shaper");
```

### File: `net/sched/sch_choke.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Choose and keep responsive flows scheduler");
```

### File: `net/sched/sch_drr.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Deficit Round Robin scheduler");
```

### File: `net/sched/sch_etf.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Earliest TxTime First (ETF) qdisc");
```

### File: `net/sched/sch_ets.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Enhanced Transmission Selection(ETS) scheduler");
```

### File: `net/sched/sch_fifo.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Single queue packet and byte based First In First Out(P/BFIFO) scheduler");
```

### File: `net/sched/sch_gred.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Generic Random Early Detection qdisc");
```

### File: `net/sched/sch_hfsc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Hierarchical Fair Service Curve scheduler");
```

### File: `net/sched/sch_htb.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Hierarchical Token Bucket scheduler");
```

### File: `net/sched/sch_ingress.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Ingress and clsact based ingress and egress qdiscs");
```

### File: `net/sched/sch_mqprio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Classful multiqueue prio qdisc");
```

### File: `net/sched/sch_mqprio_lib.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Shared mqprio qdisc code currently between taprio and mqprio");
```

### File: `net/sched/sch_multiq.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Multi queue to hardware queue mapping qdisc");
```

### File: `net/sched/sch_netem.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Network characteristics emulator qdisc");
```

### File: `net/sched/sch_plug.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Qdisc to plug and unplug traffic via netlink control");
```

### File: `net/sched/sch_prio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Simple 3-band priority qdisc");
```

### File: `net/sched/sch_qfq.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Quick Fair Queueing Plus qdisc");
```

### File: `net/sched/sch_red.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Random Early Detection qdisc");
```

### File: `net/sched/sch_sfq.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Stochastic Fairness qdisc");
```

### File: `net/sched/sch_skbprio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("SKB priority based scheduling qdisc");
```

### File: `net/sched/sch_taprio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Time Aware Priority qdisc");
```

### File: `net/sched/sch_tbf.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Token Bucket Filter qdisc");
```

### File: `net/sched/sch_teql.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("True (or trivial) link equalizer qdisc");
```

### File: `drivers/net/phy/bcm-phy-ptp.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom PHY PTP driver");
```

### File: `drivers/net/phy/bcm87xx.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcom BCM87xx PHY driver");
```

### File: `drivers/net/phy/phylink.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("phylink models the MAC to optional PHY connection");
```

### File: `drivers/net/phy/sfp.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("SFP cage support");
```

### File: `drivers/net/mdio/acpi_mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ACPI MDIO bus (Ethernet PHY) accessors");
```

### File: `drivers/net/mdio/fwnode_mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("FWNODE MDIO bus (Ethernet PHY) accessors");
```

### File: `drivers/net/mdio/mdio-aspeed.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ASPEED MDIO bus controller");
```

### File: `drivers/net/mdio/mdio-bitbang.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Bitbanged MDIO buses");
```

### File: `drivers/net/mdio/of_mdio.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("OpenFirmware MDIO bus (Ethernet PHY) accessors");
```

### File: `Documentation/netlink/specs/devlink.yaml`

**Changed lines:**
```diff
+      -
+        name: ipsec-crypto-bit
+      -
+        name: ipsec-packet-bit
```

### File: `net/devlink/netlink_gen.c`

**Changed lines:**
```diff
-	[DEVLINK_PORT_FN_ATTR_CAPS] = NLA_POLICY_BITFIELD32(3),
+	[DEVLINK_PORT_FN_ATTR_CAPS] = NLA_POLICY_BITFIELD32(15),
```

### File: `tools/net/ynl/generated/devlink-user.c`

**Changed lines:**
```diff
+	[2] = "ipsec-crypto-bit",
+	[3] = "ipsec-packet-bit",
```

### File: `tools/net/ynl/ynl-gen-c.py`

**Changed lines:**
```diff
+import filecmp
-            self._out = tempfile.TemporaryFile('w+')
+            self._out = tempfile.NamedTemporaryFile('w+')
+        # Avoid modifying the file if contents didn't change
+        self._out.flush()
+        if os.path.isfile(self._out_file) and filecmp.cmp(self._out.name, self._out_file, shallow=False):
+            return
```

### File: `drivers/net/ethernet/xscale/ixp4xx_eth.c`

**Changed lines:**
```diff
-	u8 phy;		/* MII PHY ID, 0 - 31 */
-	netdev_info(ndev, "%s: MII PHY %i on %s\n", ndev->name, plat->phy,
+	netdev_info(ndev, "%s: MII PHY %s on %s\n", ndev->name, phydev_name(phydev),
```

### File: `net/llc/llc_input.c`

**Changed lines:**
```diff
-		__be16 pdulen = eth_hdr(skb)->h_proto;
-		s32 data_size = ntohs(pdulen) - llc_len;
+		__be16 pdulen;
+		s32 data_size;
+
+		if (skb->mac_len < ETH_HLEN)
+			return 0;
+
+		pdulen = eth_hdr(skb)->h_proto;
+		data_size = ntohs(pdulen) - llc_len;
```

### File: `net/llc/llc_s_ac.c`

**Changed lines:**
```diff
+	if (skb->mac_len < ETH_HLEN)
+		return 1;
+
```

### File: `net/llc/llc_station.c`

**Changed lines:**
```diff
+	if (skb->mac_len < ETH_HLEN)
+		goto out;
+
```

### File: `net/hsr/hsr_forward.c`

**Changed lines:**
```diff
-	prp_fill_rct(skb, frame, port);
-
-	return skb;
+	return prp_fill_rct(skb, frame, port);
```

### File: `net/tipc/netlink.c`

**Changed lines:**
```diff
-	[TIPC_NLA_LINK_NAME]		= { .type = NLA_STRING,
+	[TIPC_NLA_LINK_NAME]		= { .type = NLA_NUL_STRING,
-	[TIPC_NLA_BEARER_NAME]		= { .type = NLA_STRING,
+	[TIPC_NLA_BEARER_NAME]		= { .type = NLA_NUL_STRING,
```

### File: `net/ipv4/tcp_sigpool.c`

**Changed lines:**
```diff
-	if (WARN_ON_ONCE(id > cpool_populated || !cpool[id].alg))
+	if (WARN_ON_ONCE(id >= cpool_populated || !cpool[id].alg))
-	if (WARN_ON_ONCE(id > cpool_populated || !cpool[id].alg))
+	if (WARN_ON_ONCE(id >= cpool_populated || !cpool[id].alg))
-	if (WARN_ON_ONCE(id > cpool_populated || !cpool[id].alg)) {
+	if (WARN_ON_ONCE(id >= cpool_populated || !cpool[id].alg)) {
-	if (WARN_ON_ONCE(id > cpool_populated || !cpool[id].alg))
+	if (WARN_ON_ONCE(id >= cpool_populated || !cpool[id].alg))
```

### File: `kernel/bpf/helpers.c`

**Changed lines:**
```diff
+#ifdef CONFIG_CGROUPS
-BTF_ID_FLAGS(func, bpf_iter_task_new, KF_ITER_NEW | KF_TRUSTED_ARGS | KF_RCU_PROTECTED)
-BTF_ID_FLAGS(func, bpf_iter_task_next, KF_ITER_NEXT | KF_RET_NULL)
-BTF_ID_FLAGS(func, bpf_iter_task_destroy, KF_ITER_DESTROY)
+#endif
+BTF_ID_FLAGS(func, bpf_iter_task_new, KF_ITER_NEW | KF_TRUSTED_ARGS | KF_RCU_PROTECTED)
+BTF_ID_FLAGS(func, bpf_iter_task_next, KF_ITER_NEXT | KF_RET_NULL)
+BTF_ID_FLAGS(func, bpf_iter_task_destroy, KF_ITER_DESTROY)
```

### File: `kernel/bpf/task_iter.c`

**Changed lines:**
```diff
+#ifdef CONFIG_CGROUPS
+
+#endif /* CONFIG_CGROUPS */
+
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
+#ifdef CONFIG_CGROUPS
+#endif
+#ifdef CONFIG_CGROUPS
+#endif
+#ifdef CONFIG_CGROUPS
+#else
+BTF_ID_UNUSED
+#endif
```

### File: `net/rxrpc/conn_object.c`

**Changed lines:**
```diff
-						     jiffies + rxrpc_connection_expiry);
+						     jiffies + rxrpc_connection_expiry * HZ);
```

### File: `net/rxrpc/local_object.c`

**Changed lines:**
```diff
-	if (local->kill_all_client_conns &&
+	if (!local->kill_all_client_conns &&
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
-		__mark_reg_known(&fake_reg, (u32)insn->imm);
+		__mark_reg_known(&fake_reg, insn->imm);
```

### File: `tools/testing/selftests/bpf/verifier/bpf_st_mem.c`

**Changed lines:**
```diff
+{
+	"BPF_ST_MEM stack imm sign",
+	/* Check if verifier correctly reasons about sign of an
+	 * immediate spilled to stack by BPF_ST instruction.
+	 *
+	 *   fp[-8] = -44;
+	 *   r0 = fp[-8];
+	 *   if r0 s< 0 goto ret0;
+	 *   r0 = -1;
+	 *   exit;
+	 * ret0:
+	 *   r0 = 0;
+	 *   exit;
+	 */
+	.insns = {
+	BPF_ST_MEM(BPF_DW, BPF_REG_10, -8, -44),
+	BPF_LDX_MEM(BPF_DW, BPF_REG_0, BPF_REG_10, -8),
+	BPF_JMP_IMM(BPF_JSLT, BPF_REG_0, 0, 2),
+	BPF_MOV64_IMM(BPF_REG_0, -1),
+	BPF_EXIT_INSN(),
+	BPF_MOV64_IMM(BPF_REG_0, 0),
+	BPF_EXIT_INSN(),
+	},
+	/* Use prog type that requires return value in range [0, 1] */
+	.prog_type = BPF_PROG_TYPE_SK_LOOKUP,
+	.expected_attach_type = BPF_SK_LOOKUP,
+	.result = VERBOSE_ACCEPT,
+	.runs = -1,
+	.errstr = "0: (7a) *(u64 *)(r10 -8) = -44        ; R10=fp0 fp-8_w=-44\
+	2: (c5) if r0 s< 0x0 goto pc+2\
+	R0_w=-44",
+},
```

### File: `tools/testing/selftests/bpf/prog_tests/test_bpffs.c`

**Changed lines:**
```diff
-#define TDIR "/sys/kernel/debug"
+/* TDIR must be in a location we can create a directory in. */
+#define TDIR "/tmp/test_bpffs_testdir"
-	err = umount(TDIR);
-	if (!ASSERT_OK(err, "umount " TDIR))
+	err =  mkdir(TDIR, 0777);
+	/* If the directory already exists we can carry on. It may be left over
+	 * from a previous run.
+	 */
+	if ((err && errno != EEXIST) && !ASSERT_OK(err, "mkdir " TDIR))
+	rmdir(TDIR);
-Wmissing-prototypes warning is unhappy about. We've peppered
-Wmissing-prototypes are migrated to use the newly-introduced macros.
```

### File: `Documentation/bpf/kfuncs.rst`

**Changed lines:**
```diff
-        __diag_push();
-        __diag_ignore_all("-Wmissing-prototypes",
-                          "Global kfuncs as their definitions will be in BTF");
+        __bpf_kfunc_start_defs();
-        __diag_pop();
+        __bpf_kfunc_end_defs();
```

### File: `include/linux/btf.h`

**Changed lines:**
```diff
+#define __bpf_kfunc_start_defs()					       \
+	__diag_push();							       \
+	__diag_ignore_all("-Wmissing-declarations",			       \
+			  "Global kfuncs as their definitions will be in BTF");\
+	__diag_ignore_all("-Wmissing-prototypes",			       \
+			  "Global kfuncs as their definitions will be in BTF")
+
+#define __bpf_kfunc_end_defs() __diag_pop()
+
```

### File: `kernel/bpf/bpf_iter.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `kernel/bpf/cgroup_iter.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		"Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `kernel/bpf/cpumask.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global kfuncs as their definitions will be in BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `kernel/bpf/helpers.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `kernel/bpf/map_iter.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `kernel/bpf/task_iter.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `kernel/trace/bpf_trace.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "kfuncs which will be used in BPF programs");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `net/bpf/test_run.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
+
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
-/* Disables missing prototype warnings */
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop()
+__bpf_kfunc_end_defs();
```

### File: `net/core/xdp.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in vmlinux BTF");
+__bpf_kfunc_start_defs();
-__diag_pop();
+__bpf_kfunc_end_defs();
```

### File: `net/ipv4/fou_bpf.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in BTF");
+__bpf_kfunc_start_defs();
-__diag_pop()
+__bpf_kfunc_end_defs();
```

### File: `net/netfilter/nf_conntrack_bpf.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in nf_conntrack BTF");
+__bpf_kfunc_start_defs();
-__diag_pop()
+__bpf_kfunc_end_defs();
```

### File: `net/netfilter/nf_nat_bpf.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in nf_nat BTF");
+__bpf_kfunc_start_defs();
-__diag_pop()
+__bpf_kfunc_end_defs();
```

### File: `net/xfrm/xfrm_interface_bpf.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in xfrm_interface BTF");
+__bpf_kfunc_start_defs();
-__diag_pop()
+__bpf_kfunc_end_defs();
```

### File: `include/linux/btf.h`

**Changed lines:**
```diff
+#define __bpf_hook_start() __bpf_kfunc_start_defs()
+#define __bpf_hook_end() __bpf_kfunc_end_defs()
```

### File: `kernel/cgroup/rstat.c`

**Changed lines:**
```diff
- *
- * __diag_* below are needed to dismiss the missing prototype warning.
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "kfuncs which will be used in BPF programs");
+
+__bpf_hook_start();
-__diag_pop();
+__bpf_hook_end();
```

### File: `net/socket.c`

**Changed lines:**
```diff
- *
- *	__diag_* below are needed to dismiss the missing prototype warning.
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "A fmod_ret entry point for BPF programs");
+__bpf_hook_start();
-__diag_pop();
+__bpf_hook_end();
```

### File: `tools/testing/selftests/bpf/bpf_testmod/bpf_testmod.c`

**Changed lines:**
```diff
-__diag_push();
-__diag_ignore_all("-Wmissing-prototypes",
-		  "Global functions as their definitions will be in bpf_testmod.ko BTF");
+__bpf_hook_start();
-__diag_pop();
+__bpf_hook_end();
```

### File: `kernel/bpf/helpers.c`

**Changed lines:**
```diff
-	if (!atomic64_read(&map->usercnt)) {
-		/* maps with timers must be either held by user space
-		 * or pinned in bpffs.
-		 */
-		ret = -EPERM;
-		goto out;
-	}
-	timer->timer = t;
+	WRITE_ONCE(timer->timer, t);
+	/* Guarantee the order between timer->timer and map->usercnt. So
+	 * when there are concurrent uref release and bpf timer init, either
+	 * bpf_timer_cancel_and_free() called by uref release reads a no-NULL
+	 * timer or atomic64_read() below returns a zero usercnt.
+	 */
+	smp_mb();
+	if (!atomic64_read(&map->usercnt)) {
+		/* maps with timers must be either held by user space
+		 * or pinned in bpffs.
+		 */
+		WRITE_ONCE(timer->timer, NULL);
+		kfree(t);
+		ret = -EPERM;
+	}
-	timer->timer = NULL;
+	WRITE_ONCE(timer->timer, NULL);
```

### File: `tools/testing/selftests/bpf/map_tests/map_percpu_stats.c`

**Changed lines:**
```diff
-	struct bpf_map_create_opts map_opts = {
-		.sz = sizeof(map_opts),
-		.map_flags = BPF_F_NO_PREALLOC,
-	};
+	LIBBPF_OPTS(bpf_map_create_opts, map_opts, .map_flags = BPF_F_NO_PREALLOC);
-	struct bpf_map_create_opts map_opts = {
-		.sz = sizeof(map_opts),
-		.map_flags = BPF_F_NO_PREALLOC,
-	};
+	LIBBPF_OPTS(bpf_map_create_opts, map_opts, .map_flags = BPF_F_NO_PREALLOC);
-	struct bpf_map_create_opts map_opts = {
-		.sz = sizeof(map_opts),
-		.map_flags = map_flags,
-	};
+	LIBBPF_OPTS(bpf_map_create_opts, map_opts, .map_flags = map_flags);
-	struct bpf_map_create_opts map_opts = {
-		.sz = sizeof(map_opts),
+	LIBBPF_OPTS(bpf_map_create_opts, map_opts,
-	};
+	);
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
+/*
+ * css_task iter allowlist is needed to avoid dead locking on css_set_lock.
+ * LSM hooks and iters (both sleepable and non-sleepable) are safe.
+ * Any sleepable progs are also safe since bpf_check_attach_target() enforce
+ * them can only be attached to some specific hook points.
+ */
-	case BPF_TRACE_ITER:
-		return env->prog->aux->sleepable;
+	case BPF_PROG_TYPE_TRACING:
+		if (env->prog->expected_attach_type == BPF_TRACE_ITER)
+			return true;
+		fallthrough;
-		return false;
+		return env->prog->aux->sleepable;
-					verbose(env, "css_task_iter is only allowed in bpf_lsm and bpf iter-s\n");
+					verbose(env, "css_task_iter is only allowed in bpf_lsm, bpf_iter and sleepable progs\n");
```

### File: `tools/testing/selftests/bpf/progs/iters_task_failure.c`

**Changed lines:**
```diff
-SEC("?fentry.s/" SYS_PREFIX "sys_getpgid")
-__failure __msg("css_task_iter is only allowed in bpf_lsm and bpf iter-s")
+SEC("?fentry/" SYS_PREFIX "sys_getpgid")
+__failure __msg("css_task_iter is only allowed in bpf_lsm, bpf_iter and sleepable progs")
```

### File: `tools/testing/selftests/bpf/prog_tests/cgroup_iter.c`

**Changed lines:**
```diff
+#include "iters_css_task.skel.h"
+static void test_walk_self_only_css_task(void)
+{
+	struct iters_css_task *skel;
+	int err;
+
+	skel = iters_css_task__open();
+	if (!ASSERT_OK_PTR(skel, "skel_open"))
+		return;
+
+	bpf_program__set_autoload(skel->progs.cgroup_id_printer, true);
+
+	err = iters_css_task__load(skel);
+	if (!ASSERT_OK(err, "skel_load"))
+		goto cleanup;
+
+	err = join_cgroup(cg_path[CHILD2]);
+	if (!ASSERT_OK(err, "join_cgroup"))
+		goto cleanup;
+
+	skel->bss->target_pid = getpid();
+	snprintf(expected_output, sizeof(expected_output),
+		PROLOGUE "%8llu\n" EPILOGUE, cg_id[CHILD2]);
+	read_from_cgroup_iter(skel->progs.cgroup_id_printer, cg_fd[CHILD2],
+		BPF_CGROUP_ITER_SELF_ONLY, "test_walk_self_only_css_task");
+	ASSERT_EQ(skel->bss->css_task_cnt, 1, "css_task_cnt");
+cleanup:
+	iters_css_task__destroy(skel);
+}
+
+	if (test__start_subtest("cgroup_iter__self_only_css_task"))
+		test_walk_self_only_css_task();
+
```

### File: `tools/testing/selftests/bpf/progs/iters_css_task.c`

**Changed lines:**
```diff
+struct cgroup *bpf_cgroup_acquire(struct cgroup *p) __ksym;
+
+static inline u64 cgroup_id(struct cgroup *cgrp)
+{
+	return cgrp->kn->id;
+}
+
+SEC("?iter/cgroup")
+int cgroup_id_printer(struct bpf_iter__cgroup *ctx)
+{
+	struct seq_file *seq = ctx->meta->seq;
+	struct cgroup *cgrp, *acquired;
+	struct cgroup_subsys_state *css;
+	struct task_struct *task;
+	u64 cgrp_id;
+
+	cgrp = ctx->cgroup;
+
+	/* epilogue */
+	if (cgrp == NULL) {
+		BPF_SEQ_PRINTF(seq, "epilogue\n");
+		return 0;
+	}
+
+	/* prologue */
+	if (ctx->meta->seq_num == 0)
+		BPF_SEQ_PRINTF(seq, "prologue\n");
+
+	cgrp_id = cgroup_id(cgrp);
+
+	BPF_SEQ_PRINTF(seq, "%8llu\n", cgrp_id);
+
+	acquired = bpf_cgroup_from_id(cgrp_id);
+	if (!acquired)
+		return 0;
+	css = &acquired->self;
+	css_task_cnt = 0;
+	bpf_for_each(css_task, task, css, CSS_TASK_ITER_PROCS) {
+		if (task->pid == target_pid)
+			css_task_cnt++;
+	}
+	bpf_cgroup_release(acquired);
+	return 0;
+}
```

### File: `tools/testing/selftests/bpf/prog_tests/iters.c`

**Changed lines:**
```diff
+	RUN_TESTS(iters_css_task);
```

### File: `tools/testing/selftests/bpf/progs/iters_css_task.c`

**Changed lines:**
```diff
+
+SEC("?fentry.s/" SYS_PREFIX "sys_getpgid")
+int BPF_PROG(iter_css_task_for_each_sleep)
+{
+	u64 cgrp_id = bpf_get_current_cgroup_id();
+	struct cgroup *cgrp = bpf_cgroup_from_id(cgrp_id);
+	struct cgroup_subsys_state *css;
+	struct task_struct *task;
+
+	if (cgrp == NULL)
+		return 0;
+	css = &cgrp->self;
+
+	bpf_for_each(css_task, task, css, CSS_TASK_ITER_PROCS) {
+
+	}
+	bpf_cgroup_release(cgrp);
+	return 0;
+}
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
-		if (opcode == BPF_MOV) {
+		if (opcode == BPF_END || opcode == BPF_NEG) {
+			/* sreg is reserved and unused
+			 * dreg still need precision before this insn
+			 */
+			return 0;
+		} else if (opcode == BPF_MOV) {
```

### File: `tools/testing/selftests/bpf/prog_tests/verifier.c`

**Changed lines:**
```diff
+#include "verifier_precision.skel.h"
+void test_verifier_precision(void)            { RUN(verifier_precision); }
```

### File: `tools/testing/selftests/bpf/progs/verifier_precision.c`

**Changed lines:**
```diff
+// SPDX-License-Identifier: GPL-2.0
+/* Copyright (C) 2023 SUSE LLC */
+#include <linux/bpf.h>
+#include <bpf/bpf_helpers.h>
+#include "bpf_misc.h"
+
+SEC("?raw_tp")
+__success __log_level(2)
+__msg("mark_precise: frame0: regs=r2 stack= before 3: (bf) r1 = r10")
+__msg("mark_precise: frame0: regs=r2 stack= before 2: (55) if r2 != 0xfffffff8 goto pc+2")
+__msg("mark_precise: frame0: regs=r2 stack= before 1: (87) r2 = -r2")
+__msg("mark_precise: frame0: regs=r2 stack= before 0: (b7) r2 = 8")
+__naked int bpf_neg(void)
+{
+	asm volatile (
+		"r2 = 8;"
+		"r2 = -r2;"
+		"if r2 != -8 goto 1f;"
+		"r1 = r10;"
+		"r1 += r2;"
+	"1:"
+		"r0 = 0;"
+		"exit;"
+		::: __clobber_all);
+}
+
+SEC("?raw_tp")
+__success __log_level(2)
+__msg("mark_precise: frame0: regs=r2 stack= before 3: (bf) r1 = r10")
+__msg("mark_precise: frame0: regs=r2 stack= before 2: (55) if r2 != 0x0 goto pc+2")
+__msg("mark_precise: frame0: regs=r2 stack= before 1: (d4) r2 = le16 r2")
+__msg("mark_precise: frame0: regs=r2 stack= before 0: (b7) r2 = 0")
+__naked int bpf_end_to_le(void)
+{
+	asm volatile (
+		"r2 = 0;"
+		"r2 = le16 r2;"
+		"if r2 != 0 goto 1f;"
+		"r1 = r10;"
+		"r1 += r2;"
+	"1:"
+		"r0 = 0;"
+		"exit;"
+		::: __clobber_all);
+}
+
+
+SEC("?raw_tp")
+__success __log_level(2)
+__msg("mark_precise: frame0: regs=r2 stack= before 3: (bf) r1 = r10")
... (truncated)
```

### File: `include/net/flow.h`

**Changed lines:**
```diff
-	struct flowi_tunnel flowic_tun_key;
+	struct flowi_tunnel flowic_tun_key;
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_struct.h`

**Changed lines:**
```diff
-	NIX_SND_STATUS_CRC_ERR = 0x9,
-	NIX_SND_STATUS_IMM_ERR = 0x10,
-	NIX_SND_STATUS_SG_ERR = 0x11,
-	NIX_SND_STATUS_MEM_ERR = 0x12,
-	NIX_SND_STATUS_INVALID_SUBDC = 0x13,
-	NIX_SND_STATUS_SUBDC_ORDER_ERR = 0x14,
-	NIX_SND_STATUS_DATA_FAULT = 0x15,
-	NIX_SND_STATUS_DATA_POISON = 0x16,
-	NIX_SND_STATUS_NPC_DROP_ACTION = 0x17,
-	NIX_SND_STATUS_LOCK_VIOL = 0x18,
-	NIX_SND_STATUS_NPC_UCAST_CHAN_ERR = 0x19,
-	NIX_SND_STATUS_NPC_MCAST_CHAN_ERR = 0x20,
-	NIX_SND_STATUS_NPC_MCAST_ABORT = 0x21,
-	NIX_SND_STATUS_NPC_VTAG_PTR_ERR = 0x22,
-	NIX_SND_STATUS_NPC_VTAG_SIZE_ERR = 0x23,
-	NIX_SND_STATUS_SEND_MEM_FAULT = 0x24,
-	NIX_SND_STATUS_SEND_STATS_ERR = 0x25,
+	NIX_SND_STATUS_CRC_ERR = 0x10,
+	NIX_SND_STATUS_IMM_ERR = 0x11,
+	NIX_SND_STATUS_SG_ERR = 0x12,
+	NIX_SND_STATUS_MEM_ERR = 0x13,
+	NIX_SND_STATUS_INVALID_SUBDC = 0x14,
+	NIX_SND_STATUS_SUBDC_ORDER_ERR = 0x15,
+	NIX_SND_STATUS_DATA_FAULT = 0x16,
+	NIX_SND_STATUS_DATA_POISON = 0x17,
+	NIX_SND_STATUS_NPC_DROP_ACTION = 0x20,
+	NIX_SND_STATUS_LOCK_VIOL = 0x21,
+	NIX_SND_STATUS_NPC_UCAST_CHAN_ERR = 0x22,
+	NIX_SND_STATUS_NPC_MCAST_CHAN_ERR = 0x23,
+	NIX_SND_STATUS_NPC_MCAST_ABORT = 0x24,
+	NIX_SND_STATUS_NPC_VTAG_PTR_ERR = 0x25,
+	NIX_SND_STATUS_NPC_VTAG_SIZE_ERR = 0x26,
+	NIX_SND_STATUS_SEND_MEM_FAULT = 0x27,
+	NIX_SND_STATUS_SEND_STATS_ERR = 0x28,
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_pf.c`

**Changed lines:**
```diff
-	"NIX_SND_STATUS_GOOD",
-	"NIX_SND_STATUS_SQ_CTX_FAULT",
-	"NIX_SND_STATUS_SQ_CTX_POISON",
-	"NIX_SND_STATUS_SQB_FAULT",
-	"NIX_SND_STATUS_SQB_POISON",
-	"NIX_SND_STATUS_HDR_ERR",
-	"NIX_SND_STATUS_EXT_ERR",
-	"NIX_SND_STATUS_JUMP_FAULT",
-	"NIX_SND_STATUS_JUMP_POISON",
-	"NIX_SND_STATUS_CRC_ERR",
-	"NIX_SND_STATUS_IMM_ERR",
-	"NIX_SND_STATUS_SG_ERR",
-	"NIX_SND_STATUS_MEM_ERR",
-	"NIX_SND_STATUS_INVALID_SUBDC",
-	"NIX_SND_STATUS_SUBDC_ORDER_ERR",
-	"NIX_SND_STATUS_DATA_FAULT",
-	"NIX_SND_STATUS_DATA_POISON",
-	"NIX_SND_STATUS_NPC_DROP_ACTION",
-	"NIX_SND_STATUS_LOCK_VIOL",
-	"NIX_SND_STATUS_NPC_UCAST_CHAN_ERR",
-	"NIX_SND_STATUS_NPC_MCAST_CHAN_ERR",
-	"NIX_SND_STATUS_NPC_MCAST_ABORT",
-	"NIX_SND_STATUS_NPC_VTAG_PTR_ERR",
-	"NIX_SND_STATUS_NPC_VTAG_SIZE_ERR",
-	"NIX_SND_STATUS_SEND_STATS_ERR",
+	[NIX_SND_STATUS_GOOD] = "NIX_SND_STATUS_GOOD",
+	[NIX_SND_STATUS_SQ_CTX_FAULT] = "NIX_SND_STATUS_SQ_CTX_FAULT",
+	[NIX_SND_STATUS_SQ_CTX_POISON] = "NIX_SND_STATUS_SQ_CTX_POISON",
+	[NIX_SND_STATUS_SQB_FAULT] = "NIX_SND_STATUS_SQB_FAULT",
+	[NIX_SND_STATUS_SQB_POISON] = "NIX_SND_STATUS_SQB_POISON",
+	[NIX_SND_STATUS_HDR_ERR] = "NIX_SND_STATUS_HDR_ERR",
+	[NIX_SND_STATUS_EXT_ERR] = "NIX_SND_STATUS_EXT_ERR",
+	[NIX_SND_STATUS_JUMP_FAULT] = "NIX_SND_STATUS_JUMP_FAULT",
+	[NIX_SND_STATUS_JUMP_POISON] = "NIX_SND_STATUS_JUMP_POISON",
+	[NIX_SND_STATUS_CRC_ERR] = "NIX_SND_STATUS_CRC_ERR",
+	[NIX_SND_STATUS_IMM_ERR] = "NIX_SND_STATUS_IMM_ERR",
+	[NIX_SND_STATUS_SG_ERR] = "NIX_SND_STATUS_SG_ERR",
+	[NIX_SND_STATUS_MEM_ERR] = "NIX_SND_STATUS_MEM_ERR",
+	[NIX_SND_STATUS_INVALID_SUBDC] = "NIX_SND_STATUS_INVALID_SUBDC",
+	[NIX_SND_STATUS_SUBDC_ORDER_ERR] = "NIX_SND_STATUS_SUBDC_ORDER_ERR",
+	[NIX_SND_STATUS_DATA_FAULT] = "NIX_SND_STATUS_DATA_FAULT",
+	[NIX_SND_STATUS_DATA_POISON] = "NIX_SND_STATUS_DATA_POISON",
+	[NIX_SND_STATUS_NPC_DROP_ACTION] = "NIX_SND_STATUS_NPC_DROP_ACTION",
+	[NIX_SND_STATUS_LOCK_VIOL] = "NIX_SND_STATUS_LOCK_VIOL",
+	[NIX_SND_STATUS_NPC_UCAST_CHAN_ERR] = "NIX_SND_STAT_NPC_UCAST_CHAN_ERR",
+	[NIX_SND_STATUS_NPC_MCAST_CHAN_ERR] = "NIX_SND_STAT_NPC_MCAST_CHAN_ERR",
+	[NIX_SND_STATUS_NPC_MCAST_ABORT] = "NIX_SND_STATUS_NPC_MCAST_ABORT",
+	[NIX_SND_STATUS_NPC_VTAG_PTR_ERR] = "NIX_SND_STATUS_NPC_VTAG_PTR_ERR",
+	[NIX_SND_STATUS_NPC_VTAG_SIZE_ERR] = "NIX_SND_STATUS_NPC_VTAG_SIZE_ERR",
+	[NIX_SND_STATUS_SEND_MEM_FAULT] = "NIX_SND_STATUS_SEND_MEM_FAULT",
... (truncated)
```

### File: `drivers/net/dsa/lan9303_mdio.c`

**Changed lines:**
```diff
-	mutex_lock(&sw_dev->device->bus->mdio_lock);
+	mutex_lock_nested(&sw_dev->device->bus->mdio_lock, MDIO_MUTEX_NESTED);
-	mutex_lock(&sw_dev->device->bus->mdio_lock);
+	mutex_lock_nested(&sw_dev->device->bus->mdio_lock, MDIO_MUTEX_NESTED);
```

### File: `include/linux/ethtool.h`

**Changed lines:**
```diff
- * @data: Pointer to start of string to update
+ * @data: Pointer to a pointer to the start of string to update
- * Write formatted string to data. Update data to point at start of
+ * Write formatted string to *data. Update *data to point at start of
```

### File: `net/core/page_pool.c`

**Changed lines:**
```diff
-	if (ptr_ring_init(&pool->ring, ring_qsize, GFP_KERNEL) < 0)
+	if (ptr_ring_init(&pool->ring, ring_qsize, GFP_KERNEL) < 0) {
+#ifdef CONFIG_PAGE_POOL_STATS
+		free_percpu(pool->recycle_stats);
+#endif
+	}
```

### File: `Documentation/networking/smc-sysctl.rst`

**Changed lines:**
```diff
-	The default value inherits from net.ipv4.tcp_wmem[1].
-	Default: 16K
+	Default: 64KiB
-	The default value inherits from net.ipv4.tcp_rmem[1].
-	Default: 128K
+	Default: 64KiB
```

### File: `net/dccp/ipv4.c`

**Changed lines:**
```diff
-	if (security_inet_conn_request(sk, skb, req))
-		goto drop_and_free;
-
+	if (security_inet_conn_request(sk, skb, req))
+		goto drop_and_free;
+
```

### File: `net/dccp/ipv6.c`

**Changed lines:**
```diff
-	if (security_inet_conn_request(sk, skb, req))
-		goto drop_and_free;
-
+	if (security_inet_conn_request(sk, skb, req))
+		goto drop_and_free;
+
```

### File: `net/ipv6/syncookies.c`

**Changed lines:**
```diff
-	if (security_inet_conn_request(sk, skb, req))
-		goto out_free;
-
+
+	if (security_inet_conn_request(sk, skb, req))
+		goto out_free;
+
```

### File: `drivers/net/ethernet/realtek/r8169_main.c`

**Changed lines:**
```diff
-		   tp->mac_version == RTL_GIGA_MAC_VER_35) {
+		   tp->mac_version == RTL_GIGA_MAC_VER_35 ||
+		   tp->mac_version == RTL_GIGA_MAC_VER_46 ||
+		   tp->mac_version == RTL_GIGA_MAC_VER_48) {
```

### File: `tools/testing/selftests/bpf/xdp_hw_metadata.c`

**Changed lines:**
```diff
-	char opt;
+	int opt;
```

### File: `include/linux/idr.h`

**Changed lines:**
```diff
-	     tmp <= id && ((entry) = idr_get_next_ul(idr, &(id))) != NULL; \
+	     ((entry) = tmp <= id ? idr_get_next_ul(idr, &(id)) : NULL) != NULL; \
+ * After normal termination @entry is left with the value NULL.  This
+ * is convenient for a "not found" value.
-	     tmp <= id && ((entry) = idr_get_next_ul(idr, &(id))) != NULL; \
+	     ((entry) = tmp <= id ? idr_get_next_ul(idr, &(id)) : NULL) != NULL; \
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwxgmac2.h`

**Changed lines:**
```diff
-#define XGMAC_PPSEN0			BIT(4)
+#define XGMAC_PPSENx(x)			BIT(4 + (x) * 8)
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwxgmac2_core.c`

**Changed lines:**
```diff
-	val |= XGMAC_PPSEN0;
+
+	/* XGMAC Core has 4 PPS outputs at most.
+	 *
+	 * Prior XGMAC Core 3.20, Fixed mode or Flexible mode are selectable for
+	 * PPS0 only via PPSEN0. PPS{1,2,3} are in Flexible mode by default,
+	 * and can not be switched to Fixed mode, since PPSEN{1,2,3} are
+	 * read-only reserved to 0.
+	 * But we always set PPSEN{1,2,3} do not make things worse ;-)
+	 *
+	 * From XGMAC Core 3.20 and later, PPSEN{0,1,2,3} are writable and must
+	 * be set, or the PPS outputs stay in Fixed PPS mode by default.
+	 */
+	val |= XGMAC_PPSENx(index);
```

### File: `tools/testing/selftests/net/pmtu.sh`

**Changed lines:**
```diff
-			[ $exitcode=$ksft_skip ] && exitcode=0
+			[ $exitcode -eq $ksft_skip ] && exitcode=0
```

### File: `include/linux/tcp.h`

**Changed lines:**
```diff
-	s8				req_usec_ts;
+	bool				req_usec_ts;
```

### File: `net/ipv4/syncookies.c`

**Changed lines:**
```diff
-	treq->req_usec_ts = -1;
+	treq->req_usec_ts = false;
```

### File: `net/ipv4/tcp_input.c`

**Changed lines:**
```diff
-	tcp_rsk(req)->req_usec_ts = -1;
+	tcp_rsk(req)->req_usec_ts = false;
-	if (tmp_opt.tstamp_ok)
+	if (tmp_opt.tstamp_ok) {
+		tcp_rsk(req)->req_usec_ts = dst_tcp_usec_ts(dst);
-
+	}
```

### File: `net/ipv4/tcp_output.c`

**Changed lines:**
```diff
-	if (tcp_rsk(req)->req_usec_ts < 0)
-		tcp_rsk(req)->req_usec_ts = dst_tcp_usec_ts(dst);
```

### File: `drivers/net/ethernet/ti/am65-cpsw-nuss.c`

**Changed lines:**
```diff
-		mac_control |= CPSW_SL_CTL_RX_FLOW_EN;
+		mac_control |= CPSW_SL_CTL_TX_FLOW_EN;
-		mac_control |= CPSW_SL_CTL_TX_FLOW_EN;
+		mac_control |= CPSW_SL_CTL_RX_FLOW_EN;
```

### File: `include/net/tcp_ao.h`

**Changed lines:**
```diff
-	char hdr_flags[5] = {};						\
+	char hdr_flags[6];						\
+	if (th->psh)							\
+		*f++ = 'P';						\
-		*f++ = 'A';						\
-	if (f != hdr_flags)						\
-		*f = ' ';						\
+		*f++ = '.';						\
+	*f = 0;								\
-		net_info_ratelimited("%s for (%pI4, %d)->(%pI4, %d) %s" fmt "\n", \
+		net_info_ratelimited("%s for %pI4.%d->%pI4.%d [%s] " fmt "\n", \
-		net_info_ratelimited("%s for [%pI6c]:%u->[%pI6c]:%u %s" fmt "\n", \
+		net_info_ratelimited("%s for [%pI6c].%d->[%pI6c].%d [%s]" fmt "\n", \
```

### File: `net/netlink/diag.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Netlink-based socket monitoring/diagnostic interface (sock_diag)");
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
-				net_warn_ratelimited("can't go to NULL chain!\n");
+				tcf_set_drop_reason(res, SKB_DROP_REASON_TC_ERROR);
```

### File: `net/sched/cls_api.c`

**Changed lines:**
```diff
+	u32 orig_reason = res->drop_reason;
-		if (err >= 0)
+		if (err >= 0) {
+			/* Policy drop or drop reason is over-written by
+			 * classifiers with a bogus value(0) */
+			if (err == TC_ACT_SHOT &&
+			    res->drop_reason == SKB_NOT_DROPPED_YET)
+				tcf_set_drop_reason(res, orig_reason);
+		}
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_common.c`

**Changed lines:**
```diff
-	int timeout = 1000;
-		while (timeout) {
-			val = otx2_atomic64_add(incr, ptr);
-			sqe_head = (val >> 20) & 0x3F;
-			sqe_tail = (val >> 28) & 0x3F;
-			if (sqe_head == sqe_tail)
-				break;
-			usleep_range(1, 3);
-			timeout--;
-		}
+		val = otx2_atomic64_add(incr, ptr);
+		sqe_head = (val >> 20) & 0x3F;
+		sqe_tail = (val >> 28) & 0x3F;
+		if (sqe_head != sqe_tail)
+			usleep_range(50, 60);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_common.h`

**Changed lines:**
```diff
+void otx2_free_pending_sqe(struct otx2_nic *pfvf);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_pf.c`

**Changed lines:**
```diff
+	otx2_free_pending_sqe(pf);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_txrx.c`

**Changed lines:**
```diff
+	int tx_pkts = 0, tx_bytes = 0;
+	struct netdev_queue *txq;
+			tx_bytes += skb->len;
+			tx_pkts++;
+	if (likely(tx_pkts)) {
+		if (qidx >= pfvf->hw.tx_queues)
+			qidx -= pfvf->hw.xdp_queues;
+		txq = netdev_get_tx_queue(pfvf->netdev, qidx);
+		netdev_tx_completed_queue(txq, tx_pkts, tx_bytes);
+	}
+void otx2_free_pending_sqe(struct otx2_nic *pfvf)
+{
+	int tx_pkts = 0, tx_bytes = 0;
+	struct sk_buff *skb = NULL;
+	struct otx2_snd_queue *sq;
+	struct netdev_queue *txq;
+	struct sg_list *sg;
+	int sq_idx, sqe;
+
+	for (sq_idx = 0; sq_idx < pfvf->hw.tx_queues; sq_idx++) {
+		sq = &pfvf->qset.sq[sq_idx];
+		for (sqe = 0; sqe < sq->sqe_cnt; sqe++) {
+			sg = &sq->sg[sqe];
+			skb = (struct sk_buff *)sg->skb;
+			if (skb) {
+				tx_bytes += skb->len;
+				tx_pkts++;
+				otx2_dma_unmap_skb_frags(pfvf, sg);
+				dev_kfree_skb_any(skb);
+				sg->skb = (u64)NULL;
+			}
+		}
+
+		if (!tx_pkts)
+			continue;
+		txq = netdev_get_tx_queue(pfvf->netdev, sq_idx);
+		netdev_tx_completed_queue(txq, tx_pkts, tx_bytes);
+		tx_pkts = 0;
+		tx_bytes = 0;
+	}
+}
+
```

### File: `net/ipv4/tcp_ao.c`

**Changed lines:**
```diff
-	 *					- tstamp - wscale - sackperm),
+	 *					- tstamp (including sackperm)
+	 *					- wscale),
+	syn_tcp_option_space -= TCPOLEN_MSS_ALIGNED;
-	syn_tcp_option_space -= TCPOLEN_SACKPERM_ALIGNED;
```

### File: `include/uapi/linux/nfsd_netlink.h`

**Changed lines:**
```diff
-#ifndef _UAPI_LINUX_NFSD_H
-#define _UAPI_LINUX_NFSD_H
+#ifndef _UAPI_LINUX_NFSD_NETLINK_H
+#define _UAPI_LINUX_NFSD_NETLINK_H
-#endif /* _UAPI_LINUX_NFSD_H */
+#endif /* _UAPI_LINUX_NFSD_NETLINK_H */
```

### File: `tools/net/ynl/generated/nfsd-user.c`

**Changed lines:**
```diff
-void nfsd_rpc_status_get_list_free(struct nfsd_rpc_status_get_list *rsp)
+int nfsd_rpc_status_get_rsp_dump_parse(const struct nlmsghdr *nlh, void *data)
-	struct nfsd_rpc_status_get_list *next = rsp;
+	struct nfsd_rpc_status_get_rsp_dump *dst;
+	struct ynl_parse_arg *yarg = data;
+	unsigned int n_compound_ops = 0;
+	const struct nlattr *attr;
+	int i;
+
+	dst = yarg->data;
+
+	if (dst->compound_ops)
+		return ynl_error_parse(yarg, "attribute already present (rpc-status.compound-ops)");
+
+	mnl_attr_for_each(attr, nlh, sizeof(struct genlmsghdr)) {
+		unsigned int type = mnl_attr_get_type(attr);
+
+		if (type == NFSD_A_RPC_STATUS_XID) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
+			dst->_present.xid = 1;
+			dst->xid = mnl_attr_get_u32(attr);
+		} else if (type == NFSD_A_RPC_STATUS_FLAGS) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
+			dst->_present.flags = 1;
+			dst->flags = mnl_attr_get_u32(attr);
+		} else if (type == NFSD_A_RPC_STATUS_PROG) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
+			dst->_present.prog = 1;
+			dst->prog = mnl_attr_get_u32(attr);
+		} else if (type == NFSD_A_RPC_STATUS_VERSION) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
+			dst->_present.version = 1;
+			dst->version = mnl_attr_get_u8(attr);
+		} else if (type == NFSD_A_RPC_STATUS_PROC) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
+			dst->_present.proc = 1;
+			dst->proc = mnl_attr_get_u32(attr);
+		} else if (type == NFSD_A_RPC_STATUS_SERVICE_TIME) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
+			dst->_present.service_time = 1;
+			dst->service_time = mnl_attr_get_u64(attr);
+		} else if (type == NFSD_A_RPC_STATUS_SADDR4) {
+			if (ynl_attr_validate(yarg, attr))
+				return MNL_CB_ERROR;
... (truncated)
```

### File: `tools/net/ynl/generated/nfsd-user.h`

**Changed lines:**
```diff
-struct nfsd_rpc_status_get_list {
-	struct nfsd_rpc_status_get_list *next;
-	struct nfsd_rpc_status_get_rsp obj __attribute__ ((aligned (8)));
+struct nfsd_rpc_status_get_rsp_dump {
+	struct {
+		__u32 xid:1;
+		__u32 flags:1;
+		__u32 prog:1;
+		__u32 version:1;
+		__u32 proc:1;
+		__u32 service_time:1;
+		__u32 saddr4:1;
+		__u32 daddr4:1;
+		__u32 saddr6_len;
+		__u32 daddr6_len;
+		__u32 sport:1;
+		__u32 dport:1;
+	} _present;
+
+	__u32 xid /* big-endian */;
+	__u32 flags;
+	__u32 prog;
+	__u8 version;
+	__u32 proc;
+	__s64 service_time;
+	__u32 saddr4 /* big-endian */;
+	__u32 daddr4 /* big-endian */;
+	void *saddr6;
+	void *daddr6;
+	__u16 sport /* big-endian */;
+	__u16 dport /* big-endian */;
+	unsigned int n_compound_ops;
+	__u32 *compound_ops;
+};
+
+struct nfsd_rpc_status_get_rsp_list {
+	struct nfsd_rpc_status_get_rsp_list *next;
+	struct nfsd_rpc_status_get_rsp_dump obj __attribute__((aligned(8)));
-void nfsd_rpc_status_get_list_free(struct nfsd_rpc_status_get_list *rsp);
+void
+nfsd_rpc_status_get_rsp_list_free(struct nfsd_rpc_status_get_rsp_list *rsp);
-struct nfsd_rpc_status_get_list *nfsd_rpc_status_get_dump(struct ynl_sock *ys);
+struct nfsd_rpc_status_get_rsp_list *
+nfsd_rpc_status_get_dump(struct ynl_sock *ys);
```

### File: `net/smc/af_smc.c`

**Changed lines:**
```diff
-		sock_set_flag(sk, SOCK_DEAD);
+		smc_sock_set_flag(sk, SOCK_DEAD);
-		sock_set_flag(new_sk, SOCK_DEAD);
+		smc_sock_set_flag(new_sk, SOCK_DEAD);
```

### File: `net/smc/smc.h`

**Changed lines:**
```diff
+static inline void smc_sock_set_flag(struct sock *sk, enum sock_flags flag)
+{
+	set_bit(flag, &sk->sk_flags);
+}
+
```

### File: `net/smc/smc_cdc.c`

**Changed lines:**
```diff
-		sock_set_flag(&smc->sk, SOCK_DONE);
+		smc_sock_set_flag(&smc->sk, SOCK_DONE);
```

### File: `net/smc/smc_close.c`

**Changed lines:**
```diff
-	sock_set_flag(sk, SOCK_DEAD);
+	smc_sock_set_flag(sk, SOCK_DEAD);
```

### File: `net/smc/smc_cdc.c`

**Changed lines:**
```diff
+	struct smc_buf_desc *sndbuf_desc;
+	sndbuf_desc = conn->sndbuf_desc;
-	if (!wc_status) {
-		diff = smc_curs_diff(cdcpend->conn->sndbuf_desc->len,
+	if (!wc_status && sndbuf_desc) {
+		diff = smc_curs_diff(sndbuf_desc->len,
-	if (unlikely(!READ_ONCE(conn->sndbuf_desc)))
-		return -ENOBUFS;
-
```

### File: `net/smc/smc_close.c`

**Changed lines:**
```diff
-	cancel_work_sync(&smc->conn.close_work);
+	if (cancel_work_sync(&smc->conn.close_work))
+		sock_put(sk);
```

### File: `drivers/net/ethernet/intel/i40e/i40e_devlink.c`

**Changed lines:**
```diff
-	devlink_port_type_clear(&pf->devlink_port);
```

### File: `drivers/net/ethernet/intel/i40e/i40e_main.c`

**Changed lines:**
```diff
-	if (vsi->type == I40E_VSI_MAIN)
-		i40e_devlink_destroy_port(pf);
+
+	if (vsi->type == I40E_VSI_MAIN)
+		i40e_devlink_destroy_port(pf);
+
-	if (vsi->type == I40E_VSI_MAIN)
-		i40e_devlink_destroy_port(pf);
+	if (vsi->type == I40E_VSI_MAIN)
+		i40e_devlink_destroy_port(pf);
```

### File: `drivers/net/ethernet/intel/ice/ice_lag.c`

**Changed lines:**
```diff
-	struct ice_lag_netdev_list *entry;
-	struct net_device *netdev;
-	list_for_each_entry(entry, lag->netdev_head, node) {
-		netdev = entry->netdev;
-		np = netdev_priv(netdev);
-		pf = np->vsi->back;
-
-		ice_clear_feature_support(pf, ICE_F_SRIOV_LAG);
-	}
+	np = netdev_priv(lag->netdev);
+	pf = np->vsi->back;
+	ice_clear_feature_support(pf, ICE_F_SRIOV_LAG);
```

### File: `drivers/net/ethernet/intel/ice/ice_lag.c`

**Changed lines:**
```diff
-			nl = kzalloc(sizeof(*nl), GFP_KERNEL);
+			nl = kzalloc(sizeof(*nl), GFP_ATOMIC);
-			nd_list = kzalloc(sizeof(*nd_list), GFP_KERNEL);
+			nd_list = kzalloc(sizeof(*nd_list), GFP_ATOMIC);
-			nl = kzalloc(sizeof(*nl), GFP_KERNEL);
+			nl = kzalloc(sizeof(*nl), GFP_ATOMIC);
```

### File: `drivers/net/ethernet/intel/ice/ice_tc_lib.c`

**Changed lines:**
```diff
-static int
-ice_eswitch_tc_parse_action(struct ice_tc_flower_fltr *fltr,
-			    struct flow_action_entry *act)
+static bool ice_tc_is_dev_uplink(struct net_device *dev)
+{
+	return netif_is_ice(dev) || ice_is_tunnel_supported(dev);
+}
+
+static int ice_tc_setup_redirect_action(struct net_device *filter_dev,
+					struct ice_tc_flower_fltr *fltr,
+					struct net_device *target_dev)
+	fltr->action.fltr_act = ICE_FWD_TO_VSI;
+
+	if (ice_is_port_repr_netdev(filter_dev) &&
+	    ice_is_port_repr_netdev(target_dev)) {
+		repr = ice_netdev_to_repr(target_dev);
+
+		fltr->dest_vsi = repr->src_vsi;
+		fltr->direction = ICE_ESWITCH_FLTR_EGRESS;
+	} else if (ice_is_port_repr_netdev(filter_dev) &&
+		   ice_tc_is_dev_uplink(target_dev)) {
+		repr = ice_netdev_to_repr(filter_dev);
+
+		fltr->dest_vsi = repr->src_vsi->back->switchdev.uplink_vsi;
+		fltr->direction = ICE_ESWITCH_FLTR_EGRESS;
+	} else if (ice_tc_is_dev_uplink(filter_dev) &&
+		   ice_is_port_repr_netdev(target_dev)) {
+		repr = ice_netdev_to_repr(target_dev);
+
+		fltr->dest_vsi = repr->src_vsi;
+		fltr->direction = ICE_ESWITCH_FLTR_INGRESS;
+	} else {
+		NL_SET_ERR_MSG_MOD(fltr->extack,
+				   "Unsupported netdevice in switchdev mode");
+		return -EINVAL;
+	}
+
+	return 0;
+}
+
+static int ice_eswitch_tc_parse_action(struct net_device *filter_dev,
+				       struct ice_tc_flower_fltr *fltr,
+				       struct flow_action_entry *act)
+{
+	int err;
+
-		fltr->action.fltr_act = ICE_FWD_TO_VSI;
-
-		if (ice_is_port_repr_netdev(act->dev)) {
-			repr = ice_netdev_to_repr(act->dev);
... (truncated)
```

### File: `drivers/net/ethernet/intel/ice/ice_tc_lib.c`

**Changed lines:**
```diff
+static int
+ice_tc_setup_drop_action(struct net_device *filter_dev,
+			 struct ice_tc_flower_fltr *fltr)
+{
+	fltr->action.fltr_act = ICE_DROP_PACKET;
+
+	if (ice_is_port_repr_netdev(filter_dev)) {
+		fltr->direction = ICE_ESWITCH_FLTR_EGRESS;
+	} else if (ice_tc_is_dev_uplink(filter_dev)) {
+		fltr->direction = ICE_ESWITCH_FLTR_INGRESS;
+	} else {
+		NL_SET_ERR_MSG_MOD(fltr->extack,
+				   "Unsupported netdevice in switchdev mode");
+		return -EINVAL;
+	}
+
+	return 0;
+}
+
-		fltr->action.fltr_act = ICE_DROP_PACKET;
+		err = ice_tc_setup_drop_action(filter_dev, fltr);
+		if (err)
+			return err;
+
```

### File: `drivers/net/ethernet/broadcom/tg3.c`

**Changed lines:**
```diff
-	tg3_power_down(tp);
+	if (system_state == SYSTEM_POWER_OFF)
+		tg3_power_down(tp);
```

### File: `drivers/net/ethernet/intel/idpf/idpf_txrx.c`

**Changed lines:**
```diff
-	const struct skb_shared_info *shinfo = skb_shinfo(skb);
+	const struct skb_shared_info *shinfo;
-	if (!shinfo->gso_size)
+	if (!skb_is_gso(skb))
+	shinfo = skb_shinfo(skb);
+
```

### File: `drivers/s390/net/qeth_core_main.c`

**Changed lines:**
```diff
-	 * check if weed have to switch to non-packing mode or if
+	 * check if we have to switch to non-packing mode or if
```

### File: `drivers/net/ethernet/broadcom/tg3.c`

**Changed lines:**
```diff
-	/* Need to make the tx_cons update visible to tg3_start_xmit()
+	/* Need to make the tx_cons update visible to __tg3_start_xmit()
-	 * memory barrier, there is a small possibility that tg3_start_xmit()
+	 * memory barrier, there is a small possibility that __tg3_start_xmit()
-static netdev_tx_t tg3_start_xmit(struct sk_buff *, struct net_device *);
+static netdev_tx_t __tg3_start_xmit(struct sk_buff *, struct net_device *);
-		tg3_start_xmit(seg, tp->dev);
+		__tg3_start_xmit(seg, tp->dev);
-static netdev_tx_t tg3_start_xmit(struct sk_buff *skb, struct net_device *dev)
+static netdev_tx_t __tg3_start_xmit(struct sk_buff *skb, struct net_device *dev)
-	if (!netdev_xmit_more() || netif_xmit_stopped(txq)) {
-		/* Packets are ready, update Tx producer idx on card. */
-		tw32_tx_mbox(tnapi->prodmbox, entry);
-	}
-
+static netdev_tx_t tg3_start_xmit(struct sk_buff *skb, struct net_device *dev)
+{
+	struct netdev_queue *txq;
+	u16 skb_queue_mapping;
+	netdev_tx_t ret;
+
+	skb_queue_mapping = skb_get_queue_mapping(skb);
+	txq = netdev_get_tx_queue(dev, skb_queue_mapping);
+
+	ret = __tg3_start_xmit(skb, dev);
+
+	/* Notify the hardware that packets are ready by updating the TX ring
+	 * tail pointer. We respect netdev_xmit_more() thus avoiding poking
+	 * the hardware for every packet. To guarantee forward progress the TX
+	 * ring must be drained when it is full as indicated by
+	 * netif_xmit_stopped(). This needs to happen even when the current
+	 * skb was dropped or rejected with NETDEV_TX_BUSY. Otherwise packets
+	 * queued by previous __tg3_start_xmit() calls might get stuck in
+	 * the queue forever.
+	 */
+	if (!netdev_xmit_more() || netif_xmit_stopped(txq)) {
+		struct tg3_napi *tnapi;
+		struct tg3 *tp;
+
+		tp = netdev_priv(dev);
+		tnapi = &tp->napi[skb_queue_mapping];
+
+		if (tg3_flag(tp, ENABLE_TSS))
+			tnapi++;
+
+		tw32_tx_mbox(tnapi->prodmbox, tnapi->tx_prod);
+	}
+
+	return ret;
+}
... (truncated)
```

### File: `net/ipv4/tcp_output.c`

**Changed lines:**
```diff
+static __be32 *process_tcp_ao_options(struct tcp_sock *tp,
+				      const struct tcp_request_sock *tcprsk,
+				      struct tcp_out_options *opts,
+				      struct tcp_key *key, __be32 *ptr)
+{
+#ifdef CONFIG_TCP_AO
+	u8 maclen = tcp_ao_maclen(key->ao_key);
+
+	if (tcprsk) {
+		u8 aolen = maclen + sizeof(struct tcp_ao_hdr);
+
+		*ptr++ = htonl((TCPOPT_AO << 24) | (aolen << 16) |
+			       (tcprsk->ao_keyid << 8) |
+			       (tcprsk->ao_rcv_next));
+	} else {
+		struct tcp_ao_key *rnext_key;
+		struct tcp_ao_info *ao_info;
+
+		ao_info = rcu_dereference_check(tp->ao_info,
+			lockdep_sock_is_held(&tp->inet_conn.icsk_inet.sk));
+		rnext_key = READ_ONCE(ao_info->rnext_key);
+		if (WARN_ON_ONCE(!rnext_key))
+			return ptr;
+		*ptr++ = htonl((TCPOPT_AO << 24) |
+			       (tcp_ao_len(key->ao_key) << 16) |
+			       (key->ao_key->sndid << 8) |
+			       (rnext_key->rcvid));
+	}
+	opts->hash_location = (__u8 *)ptr;
+	ptr += maclen / sizeof(*ptr);
+	if (unlikely(maclen % sizeof(*ptr))) {
+		memset(ptr, TCPOPT_NOP, sizeof(*ptr));
+		ptr++;
+	}
+#endif
+	return ptr;
+}
+
-#ifdef CONFIG_TCP_AO
-		u8 maclen = tcp_ao_maclen(key->ao_key);
-
-		if (tcprsk) {
-			u8 aolen = maclen + sizeof(struct tcp_ao_hdr);
-
-			*ptr++ = htonl((TCPOPT_AO << 24) | (aolen << 16) |
-				       (tcprsk->ao_keyid << 8) |
-				       (tcprsk->ao_rcv_next));
-		} else {
-			struct tcp_ao_key *rnext_key;
-			struct tcp_ao_info *ao_info;
... (truncated)
```

### File: `net/vmw_vsock/virtio_transport_common.c`

**Changed lines:**
```diff
-		if (vsk->peer_shutdown == SHUTDOWN_MASK &&
-		    vsock_stream_has_data(vsk) <= 0 &&
-		    !sock_flag(sk, SOCK_DONE)) {
-			(void)virtio_transport_reset(vsk, NULL);
-			virtio_transport_do_close(vsk, true);
+		if (vsk->peer_shutdown == SHUTDOWN_MASK) {
+			if (vsock_stream_has_data(vsk) <= 0 && !sock_flag(sk, SOCK_DONE)) {
+				(void)virtio_transport_reset(vsk, NULL);
+				virtio_transport_do_close(vsk, true);
+			}
+			/* Remove this socket anyway because the remote peer sent
+			 * the shutdown. This way a new connection will succeed
+			 * if the remote peer uses the same source port,
+			 * even if the old socket is still unreleased, but now disconnected.
+			 */
+			vsock_remove_sock(vsk);
```

### File: `tools/testing/vsock/util.c`

**Changed lines:**
```diff
+	if (fd < 0) {
+		perror("socket");
+		exit(EXIT_FAILURE);
+	}
+	if (fd < 0) {
+		perror("socket");
+		exit(EXIT_FAILURE);
+	}
```

### File: `tools/testing/vsock/util.c`

**Changed lines:**
```diff
-/* Listen on <cid, port> and return the first incoming connection.  The remote
- * address is stored to clientaddrp.  clientaddrp may be NULL.
- */
-static int vsock_accept(unsigned int cid, unsigned int port,
-			struct sockaddr_vm *clientaddrp, int type)
+/* Listen on <cid, port> and return the file descriptor. */
+static int vsock_listen(unsigned int cid, unsigned int port, int type)
-	union {
-		struct sockaddr sa;
-		struct sockaddr_vm svm;
-	} clientaddr;
-	socklen_t clientaddr_len = sizeof(clientaddr.svm);
-	int client_fd;
-	int old_errno;
+	return fd;
+}
+
+/* Listen on <cid, port> and return the first incoming connection.  The remote
+ * address is stored to clientaddrp.  clientaddrp may be NULL.
+ */
+static int vsock_accept(unsigned int cid, unsigned int port,
+			struct sockaddr_vm *clientaddrp, int type)
+{
+	union {
+		struct sockaddr sa;
+		struct sockaddr_vm svm;
+	} clientaddr;
+	socklen_t clientaddr_len = sizeof(clientaddr.svm);
+	int fd, client_fd, old_errno;
+
+	fd = vsock_listen(cid, port, type);
+
```

### File: `tools/testing/vsock/util.c`

**Changed lines:**
```diff
+/* Bind to <bind_port>, connect to <cid, port> and return the file descriptor. */
+int vsock_bind_connect(unsigned int cid, unsigned int port, unsigned int bind_port, int type)
+{
+	struct sockaddr_vm sa_client = {
+		.svm_family = AF_VSOCK,
+		.svm_cid = VMADDR_CID_ANY,
+		.svm_port = bind_port,
+	};
+	struct sockaddr_vm sa_server = {
+		.svm_family = AF_VSOCK,
+		.svm_cid = cid,
+		.svm_port = port,
+	};
+
+	int client_fd, ret;
+
+	client_fd = socket(AF_VSOCK, type, 0);
+	if (client_fd < 0) {
+		perror("socket");
+		exit(EXIT_FAILURE);
+	}
+
+	if (bind(client_fd, (struct sockaddr *)&sa_client, sizeof(sa_client))) {
+		perror("bind");
+		exit(EXIT_FAILURE);
+	}
+
+	timeout_begin(TIMEOUT);
+	do {
+		ret = connect(client_fd, (struct sockaddr *)&sa_server, sizeof(sa_server));
+		timeout_check("connect");
+	} while (ret < 0 && errno == EINTR);
+	timeout_end();
+
+	if (ret < 0) {
+		perror("connect");
+		exit(EXIT_FAILURE);
+	}
+
+	return client_fd;
+}
+
+int vsock_stream_listen(unsigned int cid, unsigned int port)
+{
+	return vsock_listen(cid, port, SOCK_STREAM);
+}
+
```

### File: `tools/testing/vsock/util.h`

**Changed lines:**
```diff
+int vsock_bind_connect(unsigned int cid, unsigned int port,
+		       unsigned int bind_port, int type);
+int vsock_stream_listen(unsigned int cid, unsigned int port);
```

### File: `tools/testing/vsock/vsock_test.c`

**Changed lines:**
```diff
+static void test_double_bind_connect_server(const struct test_opts *opts)
+{
+	int listen_fd, client_fd, i;
+	struct sockaddr_vm sa_client;
+	socklen_t socklen_client = sizeof(sa_client);
+
+	listen_fd = vsock_stream_listen(VMADDR_CID_ANY, 1234);
+
+	for (i = 0; i < 2; i++) {
+		control_writeln("LISTENING");
+
+		timeout_begin(TIMEOUT);
+		do {
+			client_fd = accept(listen_fd, (struct sockaddr *)&sa_client,
+					   &socklen_client);
+			timeout_check("accept");
+		} while (client_fd < 0 && errno == EINTR);
+		timeout_end();
+
+		if (client_fd < 0) {
+			perror("accept");
+			exit(EXIT_FAILURE);
+		}
+
+		/* Waiting for remote peer to close connection */
+		vsock_wait_remote_close(client_fd);
+	}
+
+	close(listen_fd);
+}
+
+static void test_double_bind_connect_client(const struct test_opts *opts)
+{
+	int i, client_fd;
+
+	for (i = 0; i < 2; i++) {
+		/* Wait until server is ready to accept a new connection */
+		control_expectln("LISTENING");
+
+		client_fd = vsock_bind_connect(opts->peer_cid, 1234, 4321, SOCK_STREAM);
+
+		close(client_fd);
+	}
+}
+
+	{
+		.name = "SOCK_STREAM double bind connect",
+		.run_client = test_double_bind_connect_client,
+		.run_server = test_double_bind_connect_server,
+	},
```

### File: `drivers/net/phy/phylink.c`

**Changed lines:**
```diff
+		netif_carrier_off(pl->netdev);
```

### File: `kernel/bpf/cgroup_iter.c`

**Changed lines:**
```diff
-		  PTR_TO_BTF_ID_OR_NULL },
+		  PTR_TO_BTF_ID_OR_NULL | PTR_TRUSTED },
```

### File: `kernel/bpf/task_iter.c`

**Changed lines:**
```diff
-		  PTR_TO_BTF_ID_OR_NULL },
+		  PTR_TO_BTF_ID_OR_NULL | PTR_TRUSTED },
```

### File: `tools/testing/selftests/bpf/progs/iters_css_task.c`

**Changed lines:**
```diff
-	struct cgroup *cgrp, *acquired;
+	struct cgroup *cgrp = ctx->cgroup;
-	u64 cgrp_id;
-
-	cgrp = ctx->cgroup;
-	cgrp_id = cgroup_id(cgrp);
-
-	BPF_SEQ_PRINTF(seq, "%8llu\n", cgrp_id);
+	BPF_SEQ_PRINTF(seq, "%8llu\n", cgroup_id(cgrp));
-	acquired = bpf_cgroup_from_id(cgrp_id);
-	if (!acquired)
-		return 0;
-	css = &acquired->self;
+	css = &cgrp->self;
-	bpf_cgroup_release(acquired);
+
```

### File: `drivers/net/ethernet/realtek/r8169_main.c`

**Changed lines:**
```diff
+	} else if (!(dev->flags & IFF_MULTICAST)) {
+		rx_mode &= ~AcceptMulticast;
```

### File: `net/vmw_vsock/virtio_transport_common.c`

**Changed lines:**
```diff
+	hdr->buf_alloc	= cpu_to_le32(0);
+	hdr->fwd_cnt	= cpu_to_le32(0);
```

### File: `drivers/net/ethernet/freescale/enetc/enetc.c`

**Changed lines:**
```diff
-				       "Reserving %d XDP TXQs does not leave a minimum of %d TXQs for network stack (total %d available)",
+				       "Reserving %d XDP TXQs does not leave a minimum of %d for stack (total %d)",
```

### File: `drivers/net/ppp/ppp_generic.c`

**Changed lines:**
```diff
-	fprog.filter = memdup_user(uprog->filter,
-				   uprog->len * sizeof(struct sock_filter));
+	fprog.filter = memdup_array_user(uprog->filter,
+					 uprog->len, sizeof(struct sock_filter));
```

### File: `net/bridge/netfilter/ebtable_broute.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Force packets to be routed instead of bridged");
```

### File: `net/bridge/netfilter/ebtable_filter.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ebtables legacy filter table");
```

### File: `net/bridge/netfilter/ebtable_nat.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ebtables legacy stateless nat table");
```

### File: `net/bridge/netfilter/ebtables.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ebtables legacy core");
```

### File: `net/bridge/netfilter/nf_conntrack_bridge.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Bridge IPv4 and IPv6 connection tracking");
```

### File: `net/ipv4/netfilter/iptable_nat.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("iptables legacy nat table");
```

### File: `net/ipv4/netfilter/iptable_raw.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("iptables legacy raw table");
```

### File: `net/ipv4/netfilter/nf_defrag_ipv4.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 defragmentation support");
```

### File: `net/ipv4/netfilter/nf_reject_ipv4.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 packet rejection core");
```

### File: `net/ipv6/netfilter/ip6table_nat.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Ip6tables legacy nat table");
```

### File: `net/ipv6/netfilter/ip6table_raw.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Ip6tables legacy raw table");
```

### File: `net/ipv6/netfilter/nf_defrag_ipv6_hooks.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 defragmentation support");
```

### File: `net/ipv6/netfilter/nf_reject_ipv6.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv6 packet rejection core");
```

### File: `net/netfilter/nf_conntrack_broadcast.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Broadcast connection tracking helper");
```

### File: `net/netfilter/nf_conntrack_netlink.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("List and change connection tracking table");
```

### File: `net/netfilter/nf_conntrack_proto.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IPv4 and IPv6 connection tracking");
```

### File: `net/netfilter/nf_nat_core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Network address translation core");
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Framework for packet filtering and classification");
```

### File: `net/netfilter/nfnetlink_osf.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Passive OS fingerprint matching");
```

### File: `net/netfilter/nft_chain_nat.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("nftables network address translation support");
```

### File: `net/netfilter/nft_fib.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Query routing table from nftables");
```

### File: `net/netfilter/nft_fwd_netdev.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("nftables netdev packet forwarding support");
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
+static void nft_setelem_catchall_destroy(struct nft_set_elem_catchall *catchall)
+{
+	list_del_rcu(&catchall->list);
+	kfree_rcu(catchall, rcu);
+}
+
-			list_del_rcu(&catchall->list);
-			kfree_rcu(catchall, rcu);
+			nft_setelem_catchall_destroy(catchall);
-	struct nft_set_elem_catchall *catchall;
+	struct nft_set_elem_catchall *catchall, *next;
+	struct nft_elem_priv *elem_priv;
-	list_for_each_entry_rcu(catchall, &set->catchall_list, list) {
+	list_for_each_entry_safe(catchall, next, &set->catchall_list, list) {
-		nft_trans_gc_elem_add(gc, catchall->elem);
+		elem_priv = catchall->elem;
+		if (sync) {
+			nft_setelem_data_deactivate(gc->net, gc->set, elem_priv);
+			nft_setelem_catchall_destroy(catchall);
+		}
+
+		nft_trans_gc_elem_add(gc, elem_priv);
```

### File: `net/netfilter/ipvs/ip_vs_core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("IP Virtual Server");
```

### File: `net/netfilter/ipvs/ip_vs_dh.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs destination hashing scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_fo.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs weighted failover scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_ftp.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs ftp helper");
```

### File: `net/netfilter/ipvs/ip_vs_lblc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs locality-based least-connection scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_lblcr.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs locality-based least-connection with replication scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_lc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs least connection scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_nq.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs never queue scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_ovf.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs overflow connection scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_pe_sip.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs sip helper");
```

### File: `net/netfilter/ipvs/ip_vs_rr.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs round-robin scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_sed.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs shortest expected delay scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_sh.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs source hashing scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_twos.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs power of twos choice scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_wlc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs weighted least connection scheduler");
```

### File: `net/netfilter/ipvs/ip_vs_wrr.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("ipvs weighted round-robin scheduler");
```

### File: `net/netfilter/xt_recent.c`

**Changed lines:**
```diff
-	char buf[sizeof("+b335:1d35:1e55:dead:c0de:1715:5afe:c0de")];
+	char buf[sizeof("+b335:1d35:1e55:dead:c0de:1715:255.255.255.255")];
```

### File: `net/netfilter/nf_nat_redirect.c`

**Changed lines:**
```diff
+static bool nf_nat_redirect_ipv6_usable(const struct inet6_ifaddr *ifa, unsigned int scope)
+{
+	unsigned int ifa_addr_type = ipv6_addr_type(&ifa->addr);
+
+	if (ifa_addr_type & IPV6_ADDR_MAPPED)
+		return false;
+
+	if ((ifa->flags & IFA_F_TENTATIVE) && (!(ifa->flags & IFA_F_OPTIMISTIC)))
+		return false;
+
+	if (scope) {
+		unsigned int ifa_scope = ifa_addr_type & IPV6_ADDR_SCOPE_MASK;
+
+		if (!(scope & ifa_scope))
+			return false;
+	}
+
+	return true;
+}
+
+		unsigned int scope = ipv6_addr_scope(&ipv6_hdr(skb)->daddr);
-		struct inet6_ifaddr *ifa;
+			const struct inet6_ifaddr *ifa;
+
+				if (!nf_nat_redirect_ipv6_usable(ifa, scope))
+					continue;
+
- nf_conn_act_ct_ext_fill() is called before extension is created with
- Offloading of unidirectional UDP NEW connections is now supported, but ct
```

### File: `include/net/netfilter/nf_conntrack_act_ct.h`

**Changed lines:**
```diff
-static inline struct nf_conn_act_ct_ext *nf_conn_act_ct_ext_add(struct nf_conn *ct)
+static inline void nf_conn_act_ct_ext_fill(struct sk_buff *skb, struct nf_conn *ct,
+					   enum ip_conntrack_info ctinfo)
+{
+#if IS_ENABLED(CONFIG_NET_ACT_CT)
+	struct nf_conn_act_ct_ext *act_ct_ext;
+
+	act_ct_ext = nf_conn_act_ct_ext_find(ct);
+	if (dev_net(skb->dev) == &init_net && act_ct_ext)
+		act_ct_ext->ifindex[CTINFO2DIR(ctinfo)] = skb->dev->ifindex;
+#endif
+}
+
+static inline struct
+nf_conn_act_ct_ext *nf_conn_act_ct_ext_add(struct sk_buff *skb,
+					   struct nf_conn *ct,
+					   enum ip_conntrack_info ctinfo)
+	nf_conn_act_ct_ext_fill(skb, ct, ctinfo);
-static inline void nf_conn_act_ct_ext_fill(struct sk_buff *skb, struct nf_conn *ct,
-					   enum ip_conntrack_info ctinfo)
-{
-#if IS_ENABLED(CONFIG_NET_ACT_CT)
-	struct nf_conn_act_ct_ext *act_ct_ext;
-
-	act_ct_ext = nf_conn_act_ct_ext_find(ct);
-	if (dev_net(skb->dev) == &init_net && act_ct_ext)
-		act_ct_ext->ifindex[CTINFO2DIR(ctinfo)] = skb->dev->ifindex;
-#endif
-}
-
```

### File: `net/openvswitch/conntrack.c`

**Changed lines:**
```diff
-		nf_conn_act_ct_ext_add(ct);
+		nf_conn_act_ct_ext_add(skb, ct, ctinfo);
```

### File: `net/sched/act_ct.c`

**Changed lines:**
```diff
+static void tcf_ct_flow_ct_ext_ifidx_update(struct flow_offload *entry)
+{
+	struct nf_conn_act_ct_ext *act_ct_ext;
+
+	act_ct_ext = nf_conn_act_ct_ext_find(entry->ct);
+	if (act_ct_ext) {
+		tcf_ct_flow_tc_ifidx(entry, act_ct_ext, FLOW_OFFLOAD_DIR_ORIGINAL);
+		tcf_ct_flow_tc_ifidx(entry, act_ct_ext, FLOW_OFFLOAD_DIR_REPLY);
+	}
+}
+
+	nf_conn_act_ct_ext_fill(skb, ct, ctinfo);
+	tcf_ct_flow_ct_ext_ifidx_update(flow);
-			nf_conn_act_ct_ext_add(ct);
+			nf_conn_act_ct_ext_add(skb, ct, ctinfo);
```

### File: `net/kcm/kcmsock.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("KCM (Kernel Connection Multiplexor) sockets");
```

### File: `net/sched/sch_fq.c`

**Changed lines:**
```diff
-	[TCA_FQ_PRIOMAP]		= {
-			.type = NLA_BINARY,
-			.len = sizeof(struct tc_prio_qopt),
-		},
-	[TCA_FQ_WEIGHTS]		= {
-			.type = NLA_BINARY,
-			.len = FQ_BANDS * sizeof(s32),
-		},
+	[TCA_FQ_PRIOMAP]		= NLA_POLICY_EXACT_LEN(sizeof(struct tc_prio_qopt)),
+	[TCA_FQ_WEIGHTS]		= NLA_POLICY_EXACT_LEN(FQ_BANDS * sizeof(s32)),
```

### File: `drivers/ptp/ptp_chardev.c`

**Changed lines:**
```diff
-	if (result < 0)
-		ptp_release(pccontext);
```

### File: `drivers/ptp/ptp_chardev.c`

**Changed lines:**
```diff
+	unsigned long flags;
+	spin_lock_irqsave(&ptp->tsevqs_lock, flags);
+	spin_unlock_irqrestore(&ptp->tsevqs_lock, flags);
+	struct ptp_clock *ptp =
+		container_of(pccontext->clk, struct ptp_clock, clock);
-	if (queue) {
-		debugfs_remove(queue->debugfs_instance);
-		pccontext->private_clkdata = NULL;
-		spin_lock_irqsave(&queue->lock, flags);
-		list_del(&queue->qlist);
-		spin_unlock_irqrestore(&queue->lock, flags);
-		bitmap_free(queue->mask);
-		kfree(queue);
-	}
+	debugfs_remove(queue->debugfs_instance);
+	pccontext->private_clkdata = NULL;
+	spin_lock_irqsave(&ptp->tsevqs_lock, flags);
+	list_del(&queue->qlist);
+	spin_unlock_irqrestore(&ptp->tsevqs_lock, flags);
+	bitmap_free(queue->mask);
+	kfree(queue);
```

### File: `drivers/ptp/ptp_clock.c`

**Changed lines:**
```diff
+	spin_lock_irqsave(&ptp->tsevqs_lock, flags);
-	spin_lock_irqsave(&tsevq->lock, flags);
-	spin_unlock_irqrestore(&tsevq->lock, flags);
+	spin_unlock_irqrestore(&ptp->tsevqs_lock, flags);
+	spin_lock_init(&ptp->tsevqs_lock);
+	unsigned long flags;
+		spin_lock_irqsave(&ptp->tsevqs_lock, flags);
+		spin_unlock_irqrestore(&ptp->tsevqs_lock, flags);
```

### File: `drivers/ptp/ptp_private.h`

**Changed lines:**
```diff
+	spinlock_t tsevqs_lock; /* protects tsevqs from concurrent access */
```

### File: `drivers/net/ethernet/ti/icssg/icss_iep.c`

**Changed lines:**
```diff
-	writel(upper_32_bits(ns), iep->base + iep->plat_data->reg_offs[ICSS_IEP_COUNT_REG0]);
+	writel(lower_32_bits(ns), iep->base + iep->plat_data->reg_offs[ICSS_IEP_COUNT_REG0]);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=1628c6877f371194b603330c324828d03e0eacda

### Commit Message
```
[PATCH] virtio_vdpa: don't warn when fail to disable vq

There's no guarantee that the device can disable a specific virtqueue
through set_vq_ready(). One example is the modern virtio-pci
device. So this patch removes the warning.

Signed-off-by: Jason Wang <jasowang@redhat.com>
Link: https://lore.kernel.org/r/20210104065503.199631-19-jasowang@redhat.com
Signed-off-by: Michael S. Tsirkin <mst@redhat.com>
---
 drivers/virtio/virtio_vdpa.c | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

### File: `drivers/virtio/virtio_vdpa.c`

**Changed lines:**
```diff
-	/* Select and deactivate the queue */
+	/* Select and deactivate the queue (best effort) */
-	WARN_ON(ops->get_vq_ready(vdpa, index));
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b84acc11b1c9552c9ca3a099b1610a6018619332

### Commit Message
```
[PATCH 1/5] fbdev/core: Use list_for_each_entry() helper

Convert list_for_each() to list_for_each_entry() so that the pos
list_head pointer and list_entry() call are no longer needed, which
can reduce a few lines of code. No functional changed.

Signed-off-by: Jinjie Ruan <ruanjinjie@huawei.com>
Signed-off-by: Helge Deller <deller@gmx.de>
---
 drivers/video/fbdev/core/fbsysfs.c |  8 ++------
 drivers/video/fbdev/core/modedb.c  | 22 +++++-----------------
 2 files changed, 7 insertions(+), 23 deletions(-)
```

### File: `drivers/video/fbdev/core/fbsysfs.c`

**Changed lines:**
```diff
-	struct list_head *pos;
-	list_for_each(pos, &fb_info->modelist) {
-		modelist = list_entry(pos, struct fb_modelist, list);
+	list_for_each_entry(modelist, &fb_info->modelist, list) {
-	struct list_head *pos;
-	list_for_each(pos, &fb_info->modelist) {
-		modelist = list_entry(pos, struct fb_modelist, list);
+	list_for_each_entry(modelist, &fb_info->modelist, list) {
```

### File: `drivers/video/fbdev/core/modedb.c`

**Changed lines:**
```diff
-	struct list_head *pos;
-	list_for_each(pos, head) {
+	list_for_each_entry(modelist, head, list) {
-
-		modelist = list_entry(pos, struct fb_modelist, list);
-	struct list_head *pos;
-	list_for_each(pos, head) {
+	list_for_each_entry(modelist, head, list) {
-
-		modelist = list_entry(pos, struct fb_modelist, list);
-	struct list_head *pos;
-	list_for_each(pos, head) {
-		modelist = list_entry(pos, struct fb_modelist, list);
+	list_for_each_entry(modelist, head, list) {
-	struct list_head *pos;
-	list_for_each(pos, head) {
-		modelist = list_entry(pos, struct fb_modelist, list);
+	list_for_each_entry(modelist, head, list) {
-	struct list_head *pos;
-	list_for_each(pos, head) {
-		modelist = list_entry(pos, struct fb_modelist, list);
+	list_for_each_entry(modelist, head, list) {
```

### File: `drivers/video/fbdev/Kconfig`

**Changed lines:**
```diff
-config FB_MX3
-	tristate "MX3 Framebuffer support"
-	depends on FB && MX3_IPU
-	select BACKLIGHT_CLASS_DEVICE
-	select FB_IOMEM_HELPERS
-	default y
-	help
-	  This is a framebuffer device for the i.MX31 LCD Controller. So
-	  far only synchronous displays are supported. If you plan to use
-	  an LCD display with your i.MX31 system, say Y here.
-
```

### File: `drivers/video/fbdev/Makefile`

**Changed lines:**
```diff
-obj-$(CONFIG_FB_MX3)		  += mx3fb.o
```

### File: `drivers/video/fbdev/mx3fb.c`

**Changed lines:**
```diff
-// SPDX-License-Identifier: GPL-2.0-only
-/*
- * Copyright (C) 2008
- * Guennadi Liakhovetski, DENX Software Engineering, <lg@denx.de>
- *
- * Copyright 2004-2007 Freescale Semiconductor, Inc. All Rights Reserved.
- */
-
-#include <linux/module.h>
-#include <linux/kernel.h>
-#include <linux/platform_device.h>
-#include <linux/sched.h>
-#include <linux/errno.h>
-#include <linux/string.h>
-#include <linux/interrupt.h>
-#include <linux/slab.h>
-#include <linux/fb.h>
-#include <linux/delay.h>
-#include <linux/init.h>
-#include <linux/ioport.h>
-#include <linux/dma-mapping.h>
-#include <linux/dmaengine.h>
-#include <linux/console.h>
-#include <linux/clk.h>
-#include <linux/mutex.h>
-#include <linux/dma/ipu-dma.h>
-#include <linux/backlight.h>
-
-#include <linux/dma/imx-dma.h>
-#include <linux/platform_data/video-mx3fb.h>
-
-#include <asm/io.h>
-#include <linux/uaccess.h>
-
-#define MX3FB_NAME		"mx3_sdc_fb"
-
-#define MX3FB_REG_OFFSET	0xB4
-
-/* SDC Registers */
-#define SDC_COM_CONF		(0xB4 - MX3FB_REG_OFFSET)
-#define SDC_GW_CTRL		(0xB8 - MX3FB_REG_OFFSET)
-#define SDC_FG_POS		(0xBC - MX3FB_REG_OFFSET)
-#define SDC_BG_POS		(0xC0 - MX3FB_REG_OFFSET)
-#define SDC_CUR_POS		(0xC4 - MX3FB_REG_OFFSET)
-#define SDC_PWM_CTRL		(0xC8 - MX3FB_REG_OFFSET)
-#define SDC_CUR_MAP		(0xCC - MX3FB_REG_OFFSET)
-#define SDC_HOR_CONF		(0xD0 - MX3FB_REG_OFFSET)
-#define SDC_VER_CONF		(0xD4 - MX3FB_REG_OFFSET)
-#define SDC_SHARP_CONF_1	(0xD8 - MX3FB_REG_OFFSET)
-#define SDC_SHARP_CONF_2	(0xDC - MX3FB_REG_OFFSET)
... (truncated)
```

### File: `include/linux/platform_data/video-mx3fb.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-/*
- * Copyright (C) 2008
- * Guennadi Liakhovetski, DENX Software Engineering, <lg@denx.de>
- */
-
-#ifndef __ASM_ARCH_MX3FB_H__
-#define __ASM_ARCH_MX3FB_H__
-
-#include <linux/device.h>
-#include <linux/fb.h>
-
-/* Proprietary FB_SYNC_ flags */
-#define FB_SYNC_OE_ACT_HIGH	0x80000000
-#define FB_SYNC_CLK_INVERT	0x40000000
-#define FB_SYNC_DATA_INVERT	0x20000000
-#define FB_SYNC_CLK_IDLE_EN	0x10000000
-#define FB_SYNC_SHARP_MODE	0x08000000
-#define FB_SYNC_SWAP_RGB	0x04000000
-#define FB_SYNC_CLK_SEL_EN	0x02000000
-
-/*
- * Specify the way your display is connected. The IPU can arbitrarily
- * map the internal colors to the external data lines. We only support
- * the following mappings at the moment.
- */
-enum disp_data_mapping {
-	/* blue -> d[0..5], green -> d[6..11], red -> d[12..17] */
-	IPU_DISP_DATA_MAPPING_RGB666,
-	/* blue -> d[0..4], green -> d[5..10], red -> d[11..15] */
-	IPU_DISP_DATA_MAPPING_RGB565,
-	/* blue -> d[0..7], green -> d[8..15], red -> d[16..23] */
-	IPU_DISP_DATA_MAPPING_RGB888,
-};
-
-/**
- * struct mx3fb_platform_data - mx3fb platform data
- *
- * @dma_dev:	pointer to the dma-device, used for dma-slave connection
- * @mode:	pointer to a platform-provided per mxc_register_fb() videomode
- */
-struct mx3fb_platform_data {
-	struct device			*dma_dev;
-	const char			*name;
-	const struct fb_videomode	*mode;
-	int				num_modes;
-	enum disp_data_mapping		disp_data_fmt;
-};
-
-#endif
```

### File: `drivers/video/fbdev/neofb.c`

**Changed lines:**
```diff
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 128");
+		strscpy(info->fix.id, "MagicGraph128", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 128V");
+		strscpy(info->fix.id, "MagicGraph128V", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 128ZV");
+		strscpy(info->fix.id, "MagicGraph128ZV", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 128ZV+");
+		strscpy(info->fix.id, "Mag.Graph128ZV+", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 128XD");
+		strscpy(info->fix.id, "MagicGraph128XD", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 256AV");
+		strscpy(info->fix.id, "MagicGraph256AV", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 256AV+");
+		strscpy(info->fix.id, "Mag.Graph256AV+", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 256ZX");
+		strscpy(info->fix.id, "MagicGraph256ZX", sizeof(info->fix.id));
-		snprintf(info->fix.id, sizeof(info->fix.id),
-				"MagicGraph 256XL+");
+		strscpy(info->fix.id, "Mag.Graph256XL+", sizeof(info->fix.id));
```

### File: `drivers/video/fbdev/ssd1307fb.c`

**Changed lines:**
```diff
-	int need_pwm;
-	int need_chargepump;
+	bool need_pwm;
+	bool need_chargepump;
```

### File: `include/linux/fb.h`

**Changed lines:**
```diff
-/* drivers/video/fbmem.c */
+/* fbmem.c */
-/* drivers/video/fb_defio.c */
+/* fb_defio.c */
-/* drivers/video/fbmon.c */
+/* fbmon.c */
-/* drivers/video/modedb.c */
+/* modedb.c */
-/* drivers/video/fbcmap.c */
+/* fbcmap.c */
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=736b5545d39ca59d4332a60e56cc8a1a5e264a8e

### Commit Message
```
[PATCH 01/88] net: fill in MODULE_DESCRIPTION()s for SLIP

W=1 builds now warn if module is built without a MODULE_DESCRIPTION().
Add descriptions to the Serial Line (SLIP) protocol modules.

Signed-off-by: Breno Leitao <leitao@debian.org>
Link: https://lore.kernel.org/r/20240108181610.2697017-3-leitao@debian.org
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 drivers/net/slip/slhc.c | 1 +
 drivers/net/slip/slip.c | 1 +
 2 files changed, 2 insertions(+)
```

### File: `drivers/net/slip/slhc.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Compression helpers for SLIP (serial line)");
```

### File: `drivers/net/slip/slip.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("SLIP (serial line) protocol module");
```

### File: `net/hsr/hsr_main.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("High-availability Seamless Redundancy (HSR) driver");
```

### File: `net/nfc/digital_core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NFC Digital protocol stack");
```

### File: `net/nfc/nci/core.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NFC Controller Interface");
```

### File: `net/nfc/nci/spi.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("NFC Controller Interface (NCI) SPI link layer");
```

### File: `net/sunrpc/auth_gss/auth_gss.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Sun RPC Kerberos RPCSEC_GSS client authentication");
```

### File: `net/sunrpc/auth_gss/gss_krb5_mech.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Sun RPC Kerberos 5 module");
```

### File: `net/sunrpc/sunrpc_syms.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Sun RPC core");
```

### File: `drivers/net/wan/slic_ds26522.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Slic Maxim DS26522 driver");
```

### File: `drivers/net/ethernet/neterion/s2io.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Neterion 10GbE driver");
```

### File: `CREDITS`

**Changed lines:**
```diff
+N: John Crispin
+E: john@phrozen.org
+D: MediaTek MT7623 Gigabit ethernet support
+
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	John Crispin <john@phrozen.org>
```

### File: `CREDITS`

**Changed lines:**
```diff
+N: Landen Chao
+E: Landen.Chao@mediatek.com
+D: MT7531 Ethernet switch support
+
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Landen Chao <Landen.Chao@mediatek.com>
```

### File: `CREDITS`

**Changed lines:**
```diff
+N: Thomas Petazzoni
+E: thomas.petazzoni@bootlin.com
+D: Driver for the Marvell Armada 370/XP network unit.
+
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Thomas Petazzoni <thomas.petazzoni@bootlin.com>
-S:	Maintained
+S:	Orphan
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Derek Chickles <dchickles@marvell.com>
-M:	Satanand Burla <sburla@marvell.com>
-M:	Felix Manlunas <fmanlunas@marvell.com>
-S:	Supported
+S:	Orphan
```

### File: `CREDITS`

**Changed lines:**
```diff
+N: Johan Hedberg
+E: johan.hedberg@gmail.com
+D: Bluetooth subsystem maintainer
+
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Johan Hedberg <johan.hedberg@gmail.com>
```

### File: `CREDITS`

**Changed lines:**
```diff
+D: AX25 maintainer
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-M:	Ralf Baechle <ralf@linux-mips.org>
-S:	Maintained
+S:	Orphan
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-R:	Dany Madden <danymadden@us.ibm.com>
```

### File: `drivers/net/ethernet/wangxun/Kconfig`

**Changed lines:**
```diff
-	select PHYLIB
+	select PHYLINK
```

### File: `tools/testing/selftests/net/tcp_ao/Makefile`

**Changed lines:**
```diff
-$(OUTPUT)/bench-lookups_ipv4: LDFLAGS+= -lm
-$(OUTPUT)/bench-lookups_ipv6: LDFLAGS+= -lm
+$(OUTPUT)/bench-lookups_ipv4: LDLIBS+= -lm
+$(OUTPUT)/bench-lookups_ipv6: LDLIBS+= -lm
```

### File: `drivers/net/ethernet/qualcomm/rmnet/rmnet_config.c`

**Changed lines:**
```diff
-	.maxtype	= __IFLA_RMNET_MAX,
+	.maxtype	= IFLA_RMNET_MAX,
```

### File: `net/dsa/user.c`

**Changed lines:**
```diff
-	struct dsa_port *dp = dsa_user_to_port(dev);
+	struct dsa_port *dp;
+	dp = dsa_user_to_port(dev);
-	struct dsa_port *dp = dsa_user_to_port(dev);
+	struct dsa_port *dp;
+	dp = dsa_user_to_port(dev);
+
-EAGAIN - and the CHALLENGE packet is put back on the Rx queue to retry,
```

### File: `net/rxrpc/ar-internal.h`

**Changed lines:**
```diff
+void rxrpc_local_dont_fragment(const struct rxrpc_local *local, bool set);
```

### File: `net/rxrpc/local_object.c`

**Changed lines:**
```diff
+/*
+ * Set or clear the Don't Fragment flag on a socket.
+ */
+void rxrpc_local_dont_fragment(const struct rxrpc_local *local, bool set)
+{
+	if (set)
+		ip_sock_set_mtu_discover(local->socket->sk, IP_PMTUDISC_DO);
+	else
+		ip_sock_set_mtu_discover(local->socket->sk, IP_PMTUDISC_DONT);
+}
+
-		ip_sock_set_mtu_discover(usk, IP_PMTUDISC_DO);
+		rxrpc_local_dont_fragment(local, true);
```

### File: `net/rxrpc/output.c`

**Changed lines:**
```diff
-		ip_sock_set_mtu_discover(conn->local->socket->sk,
-					 IP_PMTUDISC_DONT);
+		rxrpc_local_dont_fragment(conn->local, false);
-		ip_sock_set_mtu_discover(conn->local->socket->sk,
-					 IP_PMTUDISC_DO);
+		rxrpc_local_dont_fragment(conn->local, true);
```

### File: `net/rxrpc/rxkad.c`

**Changed lines:**
```diff
+	rxrpc_local_dont_fragment(conn->local, false);
+	rxrpc_local_dont_fragment(conn->local, true);
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
-	if (tb[IFLA_MASTER]) {
-		err = do_set_master(dev, nla_get_u32(tb[IFLA_MASTER]), extack);
-		if (err)
-			goto errout;
-		status |= DO_SETLINK_MODIFIED;
-	}
-
+	if (tb[IFLA_MASTER]) {
+		err = do_set_master(dev, nla_get_u32(tb[IFLA_MASTER]), extack);
+		if (err)
+			goto errout;
+		status |= DO_SETLINK_MODIFIED;
+	}
+
```

### File: `tools/testing/selftests/net/rtnetlink.sh`

**Changed lines:**
```diff
+	kci_test_enslave_bonding
+kci_test_enslave_bonding()
+{
+	local testns="testns"
+	local bond="bond123"
+	local dummy="dummy123"
+	local ret=0
+
+	run_cmd ip netns add "$testns"
+	if [ $ret -ne 0 ]; then
+		end_test "SKIP bonding tests: cannot add net namespace $testns"
+		return $ksft_skip
+	fi
+
+	run_cmd ip -netns $testns link add dev $bond type bond mode balance-rr
+	run_cmd ip -netns $testns link add dev $dummy type dummy
+	run_cmd ip -netns $testns link set dev $dummy up
+	run_cmd ip -netns $testns link set dev $dummy master $bond down
+	if [ $ret -ne 0 ]; then
+		end_test "FAIL: initially up interface added to a bond and set down"
+		ip netns del "$testns"
+		return 1
+	fi
+
+	end_test "PASS: enslave interface in a bond"
+	ip netns del "$testns"
+}
+
```

### File: `drivers/net/ethernet/marvell/octeontx2/af/rpm.c`

**Changed lines:**
```diff
+	u16 max_lmac;
-	fifo_len = rpm->mac_ops->fifo_len / 2;
+	max_lmac = (rpm_read(rpm, 0, CGX_CONST) >> 24) & 0xFF;
+	if (max_lmac > 4)
+		fifo_len = rpm->mac_ops->fifo_len / 2;
+	else
+		fifo_len = rpm->mac_ops->fifo_len;
```

### File: `drivers/net/virtio_net.c`

**Changed lines:**
```diff
-	int ret = -ENOMEM;
-	int i, total_vqs;
+	int ret = -ENOMEM;
+	int total_vqs;
+	u16 i;
-		sprintf(vi->rq[i].name, "input.%d", i);
-		sprintf(vi->sq[i].name, "output.%d", i);
+		sprintf(vi->rq[i].name, "input.%u", i);
+		sprintf(vi->sq[i].name, "output.%u", i);
```

### File: `drivers/net/ethernet/ti/am65-cpsw-nuss.c`

**Changed lines:**
```diff
-#define AM65_CPSW_MAX_PACKET_SIZE	(VLAN_ETH_FRAME_LEN + ETH_FCS_LEN)
+#define AM65_CPSW_MAX_PACKET_SIZE	2024
-	port->ndev->max_mtu = AM65_CPSW_MAX_PACKET_SIZE;
+	port->ndev->max_mtu = AM65_CPSW_MAX_PACKET_SIZE -
+			      (VLAN_ETH_HLEN + ETH_FCS_LEN);
```

### File: `drivers/net/amt.c`

**Changed lines:**
```diff
-#include <net/sch_generic.h>
+#include <net/pkt_sched.h>
-	BUILD_BUG_ON(sizeof(struct amt_skb_cb) + sizeof(struct qdisc_skb_cb) >
+	BUILD_BUG_ON(sizeof(struct amt_skb_cb) + sizeof(struct tc_skb_cb) >
-		sizeof(struct qdisc_skb_cb));
+		sizeof(struct tc_skb_cb));
```

### File: `drivers/net/phy/micrel.c`

**Changed lines:**
```diff
+#define LAN8841_PTP_RX_VERSION			374
+#define LAN8841_PTP_TX_VERSION			438
+	/* Disable checking for minorVersionPTP field */
+	phy_write_mmd(phydev, KSZ9131RN_MMD_COMMON_CTRL_REG,
+		      LAN8841_PTP_RX_VERSION, 0xff00);
+	phy_write_mmd(phydev, KSZ9131RN_MMD_COMMON_CTRL_REG,
+		      LAN8841_PTP_TX_VERSION, 0xff00);
+
- Only access to the standard registers (0 through 31) is supported.
- Access to MMD address spaces other than MMD address space 1 is possible
- Access to MMD address space 1 is not possible.
```

### File: `drivers/net/phy/micrel.c`

**Changed lines:**
```diff
+	.soft_reset	= genphy_soft_reset,
```

### File: `drivers/net/ethernet/wangxun/libwx/wx_lib.c`

**Changed lines:**
```diff
+MODULE_DESCRIPTION("Common library for Wangxun(R) Ethernet drivers.");
```

### File: `drivers/net/ethernet/cavium/liquidio/cn23xx_pf_device.c`

**Changed lines:**
```diff
-	mbox_cmd.fn = (octeon_mbox_callback_t)cn23xx_get_vf_stats_callback;
+	mbox_cmd.fn = cn23xx_get_vf_stats_callback;
```

### File: `drivers/net/ethernet/cavium/liquidio/cn23xx_vf_device.c`

**Changed lines:**
```diff
-	mbox_cmd.fn = (octeon_mbox_callback_t)octeon_pfvf_hs_callback;
+	mbox_cmd.fn = octeon_pfvf_hs_callback;
```

### File: `drivers/net/ethernet/cavium/liquidio/octeon_mailbox.h`

**Changed lines:**
```diff
-typedef void (*octeon_mbox_callback_t)(void *, void *, void *);
+struct octeon_mbox_cmd;
+
+typedef void (*octeon_mbox_callback_t)(struct octeon_device *,
+				       struct octeon_mbox_cmd *, void *);
- OPTION_MPTCP_MPJ_SYN
- OPTION_MPTCP_MPJ_SYNACK
- OPTION_MPTCP_MPJ_ACK
```

### File: `net/mptcp/options.c`

**Changed lines:**
```diff
-		mp_opt->suboptions |= OPTIONS_MPTCP_MPJ;
+			mp_opt->suboptions |= OPTION_MPTCP_MPJ_SYN;
+			mp_opt->suboptions |= OPTION_MPTCP_MPJ_SYNACK;
+			mp_opt->suboptions |= OPTION_MPTCP_MPJ_ACK;
-		} else {
-			mp_opt->suboptions &= ~OPTIONS_MPTCP_MPJ;
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
-		if (!(mp_opt.suboptions & OPTIONS_MPTCP_MPJ) ||
+		if (!(mp_opt.suboptions & OPTION_MPTCP_MPJ_ACK) ||
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
-		if (!(mp_opt.suboptions & OPTIONS_MPTCP_MPJ)) {
+		if (!(mp_opt.suboptions & OPTION_MPTCP_MPJ_SYNACK)) {
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
-	opt_mp_join = !!(mp_opt.suboptions & OPTIONS_MPTCP_MPJ);
+	opt_mp_join = !!(mp_opt.suboptions & OPTION_MPTCP_MPJ_SYN);
-	opt_mp_join = !!(mp_opt.suboptions & OPTIONS_MPTCP_MPJ);
+	opt_mp_join = !!(mp_opt.suboptions & OPTION_MPTCP_MPJ_ACK);
- subflow_check_req() should use OPTION_MPTCP_MPC_SYN.
- mptcp_subflow_init_cookie_req() should use OPTION_MPTCP_MPC_ACK.
- subflow_finish_connect() should use OPTION_MPTCP_MPC_SYNACK
- subflow_syn_recv_sock should use OPTION_MPTCP_MPC_ACK
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
-	opt_mp_capable = !!(mp_opt.suboptions & OPTIONS_MPTCP_MPC);
+	opt_mp_capable = !!(mp_opt.suboptions & OPTION_MPTCP_MPC_SYN);
-	opt_mp_capable = !!(mp_opt.suboptions & OPTIONS_MPTCP_MPC);
+	opt_mp_capable = !!(mp_opt.suboptions & OPTION_MPTCP_MPC_ACK);
-		if (!(mp_opt.suboptions & OPTIONS_MPTCP_MPC)) {
+		if (!(mp_opt.suboptions & OPTION_MPTCP_MPC_SYNACK)) {
-		if (!(mp_opt.suboptions & OPTIONS_MPTCP_MPC))
+		if (!(mp_opt.suboptions & OPTION_MPTCP_MPC_ACK))
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_ethtool.c`

**Changed lines:**
```diff
-	if (priv->hw->pcs & STMMAC_PCS_RGMII ||
-	    priv->hw->pcs & STMMAC_PCS_SGMII) {
+	if (!(priv->plat->flags & STMMAC_FLAG_HAS_INTEGRATED_PCS) &&
+	    (priv->hw->pcs & STMMAC_PCS_RGMII ||
+	     priv->hw->pcs & STMMAC_PCS_SGMII)) {
-	if (priv->hw->pcs & STMMAC_PCS_RGMII ||
-	    priv->hw->pcs & STMMAC_PCS_SGMII) {
+	if (!(priv->plat->flags & STMMAC_FLAG_HAS_INTEGRATED_PCS) &&
+	    (priv->hw->pcs & STMMAC_PCS_RGMII ||
+	     priv->hw->pcs & STMMAC_PCS_SGMII)) {
```

### File: `net/ipv4/udp.c`

**Changed lines:**
```diff
-		up->pending = 0;
+		WRITE_ONCE(up->pending, 0);
-	up->pending = 0;
+	WRITE_ONCE(up->pending, 0);
-	if (up->pending) {
+	if (READ_ONCE(up->pending)) {
-	up->pending = AF_INET;
+	WRITE_ONCE(up->pending, AF_INET);
-		up->pending = 0;
+		WRITE_ONCE(up->pending, 0);
-	if (!up->pending || udp_test_bit(CORK, sk))
+	if (!READ_ONCE(up->pending) || udp_test_bit(CORK, sk))
```

### File: `net/ipv6/udp.c`

**Changed lines:**
```diff
-		up->pending = 0;
+		WRITE_ONCE(up->pending, 0);
-	up->pending = 0;
+	WRITE_ONCE(up->pending, 0);
-	} else if (!up->pending) {
+	} else if (!READ_ONCE(up->pending)) {
-	if (up->pending) {
-		if (up->pending == AF_INET)
+	if (READ_ONCE(up->pending)) {
+		if (READ_ONCE(up->pending) == AF_INET)
-	up->pending = AF_INET6;
+	WRITE_ONCE(up->pending, AF_INET6);
-		up->pending = 0;
+		WRITE_ONCE(up->pending, 0);
-	if (!up->pending || udp_test_bit(CORK, sk))
+	if (!READ_ONCE(up->pending) || udp_test_bit(CORK, sk))
```

### File: `net/sched/cls_api.c`

**Changed lines:**
```diff
+static bool tcf_block_tracks_dev(struct tcf_block *block,
+				 struct tcf_block_ext_info *ei)
+{
+	return tcf_block_shared(block) &&
+	       (ei->binder_type == FLOW_BLOCK_BINDER_TYPE_CLSACT_INGRESS ||
+		ei->binder_type == FLOW_BLOCK_BINDER_TYPE_CLSACT_EGRESS);
+}
+
-	if (tcf_block_shared(block)) {
+	if (tcf_block_tracks_dev(block, ei)) {
-	if (tcf_block_shared(block))
+	if (tcf_block_tracks_dev(block, ei))
```

### File: `include/linux/virtio_net.h`

**Changed lines:**
```diff
+#include <linux/ip.h>
+#include <linux/ipv6.h>
+	unsigned int nh_min_len = sizeof(struct iphdr);
+			nh_min_len = sizeof(struct ipv6hdr);
-		p_off = skb_transport_offset(skb) + thlen;
+		nh_min_len = max_t(u32, nh_min_len, skb_transport_offset(skb));
+		p_off = nh_min_len + thlen;
-			p_off = thlen;
+			p_off = nh_min_len + thlen;
```

### File: `include/net/netdev_queues.h`

**Changed lines:**
```diff
-		if (pkts && likely(get_desc > start_thrs)) {		\
+		if (pkts && likely(get_desc >= start_thrs)) {		\
```

### File: `net/ipv4/udp.c`

**Changed lines:**
```diff
-		state->bucket--;
```

### File: `net/ipv4/udp.c`

**Changed lines:**
```diff
+	int resume_bucket, resume_offset;
+	resume_bucket = state->bucket;
+	resume_offset = iter->offset;
+
-	if (iter->st_bucket_done) {
+	if (iter->st_bucket_done)
-		iter->offset = 0;
-	}
-		if (hlist_empty(&hslot2->head)) {
-			iter->offset = 0;
+		if (hlist_empty(&hslot2->head))
-		}
+		iter->offset = 0;
-				if (iter->offset) {
-					--iter->offset;
+				if (state->bucket == resume_bucket &&
+				    iter->offset < resume_offset) {
+					++iter->offset;
-
-		/* Reset the current bucket's offset before moving to the next bucket. */
-		iter->offset = 0;
```

### File: `tools/testing/selftests/bpf/prog_tests/sock_iter_batch.c`

**Changed lines:**
```diff
+// SPDX-License-Identifier: GPL-2.0
+// Copyright (c) 2024 Meta
+
+#include <test_progs.h>
+#include "network_helpers.h"
+#include "sock_iter_batch.skel.h"
+
+#define TEST_NS "sock_iter_batch_netns"
+
+static const int nr_soreuse = 4;
+
+static void do_test(int sock_type, bool onebyone)
+{
+	int err, i, nread, to_read, total_read, iter_fd = -1;
+	int first_idx, second_idx, indices[nr_soreuse];
+	struct bpf_link *link = NULL;
+	struct sock_iter_batch *skel;
+	int *fds[2] = {};
+
+	skel = sock_iter_batch__open();
+	if (!ASSERT_OK_PTR(skel, "sock_iter_batch__open"))
+		return;
+
+	/* Prepare 2 buckets of sockets in the kernel hashtable */
+	for (i = 0; i < ARRAY_SIZE(fds); i++) {
+		int local_port;
+
+		fds[i] = start_reuseport_server(AF_INET6, sock_type, "::1", 0, 0,
+						nr_soreuse);
+		if (!ASSERT_OK_PTR(fds[i], "start_reuseport_server"))
+			goto done;
+		local_port = get_socket_local_port(*fds[i]);
+		if (!ASSERT_GE(local_port, 0, "get_socket_local_port"))
+			goto done;
+		skel->rodata->ports[i] = ntohs(local_port);
+	}
+
+	err = sock_iter_batch__load(skel);
+	if (!ASSERT_OK(err, "sock_iter_batch__load"))
+		goto done;
+
+	link = bpf_program__attach_iter(sock_type == SOCK_STREAM ?
+					skel->progs.iter_tcp_soreuse :
+					skel->progs.iter_udp_soreuse,
+					NULL);
+	if (!ASSERT_OK_PTR(link, "bpf_program__attach_iter"))
+		goto done;
+
+	iter_fd = bpf_iter_create(bpf_link__fd(link));
+	if (!ASSERT_GE(iter_fd, 0, "bpf_iter_create"))
... (truncated)
```

### File: `tools/testing/selftests/bpf/progs/bpf_tracing_net.h`

**Changed lines:**
```diff
+#define udp_portaddr_hash	inet.sk.__sk_common.skc_u16hashes[1]
+
+#define sk_net			__sk_common.skc_net
```

### File: `tools/testing/selftests/bpf/progs/sock_iter_batch.c`

**Changed lines:**
```diff
+// SPDX-License-Identifier: GPL-2.0
+// Copyright (c) 2024 Meta
+
+#include "vmlinux.h"
+#include <bpf/bpf_helpers.h>
+#include <bpf/bpf_core_read.h>
+#include <bpf/bpf_endian.h>
+#include "bpf_tracing_net.h"
+#include "bpf_kfuncs.h"
+
+#define ATTR __always_inline
+#include "test_jhash.h"
+
+static bool ipv6_addr_loopback(const struct in6_addr *a)
+{
+	return (a->s6_addr32[0] | a->s6_addr32[1] |
+		a->s6_addr32[2] | (a->s6_addr32[3] ^ bpf_htonl(1))) == 0;
+}
+
+volatile const __u16 ports[2];
+unsigned int bucket[2];
+
+SEC("iter/tcp")
+int iter_tcp_soreuse(struct bpf_iter__tcp *ctx)
+{
+	struct sock *sk = (struct sock *)ctx->sk_common;
+	struct inet_hashinfo *hinfo;
+	unsigned int hash;
+	struct net *net;
+	int idx;
+
+	if (!sk)
+		return 0;
+
+	sk = bpf_rdonly_cast(sk, bpf_core_type_id_kernel(struct sock));
+	if (sk->sk_family != AF_INET6 ||
+	    sk->sk_state != TCP_LISTEN ||
+	    !ipv6_addr_loopback(&sk->sk_v6_rcv_saddr))
+		return 0;
+
+	if (sk->sk_num == ports[0])
+		idx = 0;
+	else if (sk->sk_num == ports[1])
+		idx = 1;
+	else
+		return 0;
+
+	/* bucket selection as in inet_lhash2_bucket_sk() */
+	net = sk->sk_net.net;
+	hash = jhash2(sk->sk_v6_rcv_saddr.s6_addr32, 4, net->hash_mix);
... (truncated)
```

### File: `tools/testing/selftests/bpf/progs/test_jhash.h`

**Changed lines:**
```diff
+
+static __always_inline u32 jhash2(const u32 *k, u32 length, u32 initval)
+{
+	u32 a, b, c;
+
+	/* Set up the internal state */
+	a = b = c = JHASH_INITVAL + (length<<2) + initval;
+
+	/* Handle most of the key */
+	while (length > 3) {
+		a += k[0];
+		b += k[1];
+		c += k[2];
+		__jhash_mix(a, b, c);
+		length -= 3;
+		k += 3;
+	}
+
+	/* Handle the last 3 u32's */
+	switch (length) {
+	case 3: c += k[2];
+	case 2: b += k[1];
+	case 1: a += k[0];
+		__jhash_final(a, b, c);
+		break;
+	case 0:	/* Nothing left to add */
+		break;
+	}
+
+	return c;
+}
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
-			if (full_record || eor || sk_msg_full(msg_pl))
+
+			if (sk_msg_full(msg_pl))
+				full_record = true;
+
+			if (full_record || eor)
```

### File: `tools/testing/selftests/net/tls.c`

**Changed lines:**
```diff
+TEST_F(tls, splice_more)
+{
+	unsigned int f = SPLICE_F_NONBLOCK | SPLICE_F_MORE | SPLICE_F_GIFT;
+	int send_len = TLS_PAYLOAD_MAX_LEN;
+	char mem_send[TLS_PAYLOAD_MAX_LEN];
+	int i, send_pipe = 1;
+	int p[2];
+
+	ASSERT_GE(pipe(p), 0);
+	EXPECT_GE(write(p[1], mem_send, send_len), 0);
+	for (i = 0; i < 32; i++)
+		EXPECT_EQ(splice(p[0], NULL, self->fd, NULL, send_pipe, f), 1);
+}
+
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+M:	Marcin Wojtas <marcin.s.wojtas@gmail.com>
-S:	Orphan
-F:	drivers/net/ethernet/marvell/mvneta.*
+S:	Maintained
+F:	drivers/net/ethernet/marvell/mvneta*
```

### File: `drivers/net/ethernet/renesas/ravb_main.c`

**Changed lines:**
```diff
-	u32 dma_addr;
+	dma_addr_t dma_addr;
```

### File: `tools/testing/selftests/drivers/net/bonding/mode-1-recovery-updelay.sh`

**Changed lines:**
```diff
-#!/bin/sh
+#!/bin/bash
```

### File: `tools/testing/selftests/drivers/net/bonding/mode-2-recovery-updelay.sh`

**Changed lines:**
```diff
-#!/bin/sh
+#!/bin/bash
```

### File: `tools/testing/selftests/net/forwarding/lib.sh`

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac.h`

**Changed lines:**
```diff
+	bool wol_irq_disabled;
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_ethtool.c`

**Changed lines:**
```diff
-		enable_irq_wake(priv->wol_irq);
+		/* Avoid unbalanced enable_irq_wake calls */
+		if (priv->wol_irq_disabled)
+			enable_irq_wake(priv->wol_irq);
+		priv->wol_irq_disabled = false;
-		disable_irq_wake(priv->wol_irq);
+		/* Avoid unbalanced disable_irq_wake calls */
+		if (!priv->wol_irq_disabled)
+			disable_irq_wake(priv->wol_irq);
+		priv->wol_irq_disabled = true;
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
+	priv->wol_irq_disabled = true;
```

### File: `tools/testing/selftests/drivers/net/netdevsim/ethtool-common.sh`

**Changed lines:**
```diff
+    udevadm settle
```

### File: `tools/testing/selftests/drivers/net/netdevsim/udp_tunnel_nic.sh`

**Changed lines:**
```diff
+    udevadm settle
```

### File: `tools/testing/selftests/drivers/net/netdevsim/ethtool-fec.sh`

**Changed lines:**
```diff
+# Since commit 2b3ddcb35357 ("ethtool: fec: Change the prompt ...")
+# in ethtool CLI the Configured lines start with Supported/Configured.
+configured=$($ETHTOOL --show-fec $NSIM_NETDEV | tail -2 | head -1 | cut -d' ' -f1)
+
-check $? "$s" "Configured FEC encodings: None
+check $? "$s" "$configured FEC encodings: None
-check $? "$s" "Configured FEC encodings: Auto
+check $? "$s" "$configured FEC encodings: Auto
-    check $? "$s" "Configured FEC encodings: Off
+    check $? "$s" "$configured FEC encodings: Off
-    check $? "$s" "Configured FEC encodings: BaseR
+    check $? "$s" "$configured FEC encodings: BaseR
-    check $? "$s" "Configured FEC encodings: ${o^^}
+    check $? "$s" "$configured FEC encodings: ${o^^}
-check $? "$s" "Configured FEC encodings: RS LLRS
+check $? "$s" "$configured FEC encodings: RS LLRS
-check $? "$s" "Configured FEC encodings: Auto Off RS
+check $? "$s" "$configured FEC encodings: Auto Off RS
```

### File: `tools/testing/selftests/drivers/net/bonding/config`

**Changed lines:**
```diff
+CONFIG_BRIDGE=y
+CONFIG_DUMMY=y
+CONFIG_VETH=y
```

### File: `kernel/bpf/verifier.c`

**Changed lines:**
```diff
+	case PTR_TO_FLOW_KEYS:
+		if (known)
+			break;
+		fallthrough;
```

### File: `tools/testing/selftests/bpf/progs/verifier_value_illegal_alu.c`

**Changed lines:**
```diff
+SEC("flow_dissector")
+__description("flow_keys illegal alu op with variable offset")
+__failure __msg("R7 pointer arithmetic on flow_keys prohibited")
+__naked void flow_keys_illegal_variable_offset_alu(void)
+{
+	asm volatile("					\
+	r6 = r1;					\
+	r7 = *(u64*)(r6 + %[flow_keys_off]);		\
+	r8 = 8;						\
+	r8 /= 1;					\
+	r8 &= 8;					\
+	r7 += r8;					\
+	r0 = *(u64*)(r7 + 0);				\
+	exit;						\
+"	:
+	: __imm_const(flow_keys_off, offsetof(struct __sk_buff, flow_keys))
+	: __clobber_all);
+}
+
```

### File: `drivers/net/dsa/vitesse-vsc73xx-core.c`

**Changed lines:**
```diff
+	if (!vsc->gc.label)
+		return -ENOMEM;
```

### File: `drivers/net/phy/sfp-bus.c`

**Changed lines:**
```diff
-	phylink_set(modes, Autoneg);
-	phylink_set(modes, Pause);
-	phylink_set(modes, Asym_Pause);
-
+	phylink_set(modes, Autoneg);
+	phylink_set(modes, Pause);
+	phylink_set(modes, Asym_Pause);
+
```

### File: `tools/testing/selftests/net/rtnetlink.sh`

**Changed lines:**
```diff
-	local testns="testns"
-	local dummy="dummy123"
-	run_cmd ip netns add "$testns"
-	if [ $ret -ne 0 ]; then
+	setup_ns testns
+	if [ $? -ne 0 ]; then
-	run_cmd ip -netns $testns link add dev $dummy type dummy
-	run_cmd ip -netns $testns link set dev $dummy up
-	run_cmd ip -netns $testns link set dev $dummy master $bond down
+	run_cmd ip -netns $testns link add dev $devdummy type dummy
+	run_cmd ip -netns $testns link set dev $devdummy up
+	run_cmd ip -netns $testns link set dev $devdummy master $bond down
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
+/**
+ * stmmac_has_ip_ethertype() - Check if packet has IP ethertype
+ * @skb: socket buffer to check
+ *
+ * Check if a packet has an ethertype that will trigger the IP header checks
+ * and IP/TCP checksum engine of the stmmac core.
+ *
+ * Return: true if the ethertype can trigger the checksum engine, false
+ * otherwise
+ */
+static bool stmmac_has_ip_ethertype(struct sk_buff *skb)
+{
+	int depth = 0;
+	__be16 proto;
+
+	proto = __vlan_get_protocol(skb, eth_header_parse_protocol(skb),
+				    &depth);
+
+	return (depth <= ETH_HLEN) &&
+		(proto == htons(ETH_P_IP) || proto == htons(ETH_P_IPV6));
+}
+
+	 *
+	 * Packets that won't trigger the COE e.g. most DSA-tagged packets will
+	 * also have to be checksummed in software.
-	    priv->plat->tx_queues_cfg[queue].coe_unsupported) {
+	    (priv->plat->tx_queues_cfg[queue].coe_unsupported ||
+	     !stmmac_has_ip_ethertype(skb))) {
-	if (unlikely(!coe))
+	if (unlikely(!coe) || !stmmac_has_ip_ethertype(skb))
-		if (unlikely(!coe))
+		if (unlikely(!coe) || !stmmac_has_ip_ethertype(skb))
```

### File: `net/mptcp/subflow.c`

**Changed lines:**
```diff
-		if (!(mp_opt.suboptions & OPTION_MPTCP_MPC_ACK))
+		if (!(mp_opt.suboptions &
+		      (OPTION_MPTCP_MPC_SYN | OPTION_MPTCP_MPC_ACK)))
```

### File: `drivers/net/netdevsim/netdev.c`

**Changed lines:**
```diff
+static void nsim_exit_netdevsim(struct netdevsim *ns)
+{
+	nsim_udp_tunnels_info_destroy(ns->netdev);
+	mock_phc_destroy(ns->phc);
+}
+
-		nsim_udp_tunnels_info_destroy(dev);
-	mock_phc_destroy(ns->phc);
+		nsim_exit_netdevsim(ns);
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-	if (nla[NFTA_SET_POLICY] != NULL)
+	if (nla[NFTA_SET_POLICY] != NULL) {
+		switch (desc.policy) {
+		case NFT_SET_POL_PERFORMANCE:
+		case NFT_SET_POL_MEMORY:
+			break;
+		default:
+			return -EOPNOTSUPP;
+		}
+	}
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
+	if (WARN_ON_ONCE(type->maxattr > NFT_EXPR_MAXATTR))
+		return -ENOMEM;
+
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-	if (src->ops->clone) {
-		dst->ops = src->ops;
-		err = src->ops->clone(dst, src);
-		if (err < 0)
-			return err;
-	} else {
-		memcpy(dst, src, src->ops->size);
-	}
+	if (WARN_ON_ONCE(!src->ops->clone))
+		return -EINVAL;
+
+	dst->ops = src->ops;
+	err = src->ops->clone(dst, src);
+	if (err < 0)
+		return err;
```

### File: `net/netfilter/nft_limit.c`

**Changed lines:**
```diff
+	bool invert = false;
+	if (tb[NFTA_LIMIT_FLAGS]) {
+		u32 flags = ntohl(nla_get_be32(tb[NFTA_LIMIT_FLAGS]));
+
+		if (flags & ~NFT_LIMIT_F_INV)
+			return -EOPNOTSUPP;
+
+		if (flags & NFT_LIMIT_F_INV)
+			invert = true;
+	}
+
-
-	if (tb[NFTA_LIMIT_FLAGS]) {
-		u32 flags = ntohl(nla_get_be32(tb[NFTA_LIMIT_FLAGS]));
-
-		if (flags & NFT_LIMIT_F_INV)
-			priv->invert = true;
-	}
+	priv->invert = invert;
```

### File: `net/netfilter/nfnetlink_log.c`

**Changed lines:**
```diff
-			struct net_device *physindev;
+			int physinif;
-			physindev = nf_bridge_get_physindev(skb);
-			if (physindev &&
+			physinif = nf_bridge_get_physinif(skb);
+			if (physinif &&
-					 htonl(physindev->ifindex)))
+					 htonl(physinif)))
```

### File: `net/netfilter/nf_queue.c`

**Changed lines:**
```diff
-	struct nf_bridge_info *nf_bridge;
-	nf_bridge = nf_bridge_info_get(skb);
-	if (nf_bridge) {
+	if (nf_bridge_info_exists(skb)) {
```

### File: `include/linux/netfilter_bridge.h`

**Changed lines:**
```diff
-nf_bridge_get_physindev(const struct sk_buff *skb)
+nf_bridge_get_physindev(const struct sk_buff *skb, struct net *net)
```

### File: `net/ipv4/netfilter/nf_reject_ipv4.c`

**Changed lines:**
```diff
-	br_indev = nf_bridge_get_physindev(oldskb);
+	br_indev = nf_bridge_get_physindev(oldskb, net);
```

### File: `net/ipv6/netfilter/nf_reject_ipv6.c`

**Changed lines:**
```diff
-	br_indev = nf_bridge_get_physindev(oldskb);
+	br_indev = nf_bridge_get_physindev(oldskb, net);
```

### File: `net/netfilter/ipset/ip_set_hash_netiface.c`

**Changed lines:**
```diff
-static const char *get_physindev_name(const struct sk_buff *skb)
+static const char *get_physindev_name(const struct sk_buff *skb, struct net *net)
-	struct net_device *dev = nf_bridge_get_physindev(skb);
+	struct net_device *dev = nf_bridge_get_physindev(skb, net);
-		const char *eiface = SRCDIR ? get_physindev_name(skb) :
+		const char *eiface = SRCDIR ? get_physindev_name(skb, xt_net(par)) :
-		const char *eiface = SRCDIR ? get_physindev_name(skb) :
+		const char *eiface = SRCDIR ? get_physindev_name(skb, xt_net(par)) :
```

### File: `net/netfilter/nf_log_syslog.c`

**Changed lines:**
```diff
-			  const struct nf_loginfo *loginfo, const char *prefix)
+			  const struct nf_loginfo *loginfo, const char *prefix,
+			  struct net *net)
-	physindev = nf_bridge_get_physindev(skb);
+	physindev = nf_bridge_get_physindev(skb, net);
-				  prefix);
+				  prefix, net);
-				  out, loginfo, prefix);
+				  out, loginfo, prefix, net);
-				  loginfo, prefix);
+				  loginfo, prefix, net);
-				  prefix);
+				  prefix, net);
```

### File: `net/netfilter/nf_queue.c`

**Changed lines:**
```diff
-		entry->physin = nf_bridge_get_physindev(skb);
+		entry->physin = nf_bridge_get_physindev(skb, entry->state.net);
```

### File: `net/netfilter/xt_physdev.c`

**Changed lines:**
```diff
-	physdev = nf_bridge_get_physindev(skb);
+	physdev = nf_bridge_get_physindev(skb, xt_net(par));
```

### File: `include/linux/netfilter_bridge.h`

**Changed lines:**
```diff
-	return nf_bridge->physindev ? nf_bridge->physindev->ifindex : 0;
+	return nf_bridge->physinif;
-	return nf_bridge ? nf_bridge->physindev : NULL;
+	return nf_bridge ? dev_get_by_index_rcu(net, nf_bridge->physinif) : NULL;
```

### File: `include/linux/skbuff.h`

**Changed lines:**
```diff
-	struct net_device	*physindev;
+	int			physinif;
```

### File: `net/bridge/br_netfilter_hooks.c`

**Changed lines:**
```diff
+			struct net_device *br_indev;
+
+			br_indev = nf_bridge_get_physindev(skb, net);
+			if (!br_indev) {
+				neigh_release(neigh);
+				goto free_skb;
+			}
+
-			skb->dev = nf_bridge->physindev;
+			skb->dev = br_indev;
+
-	struct net_device *dev = skb->dev;
+	struct net_device *dev = skb->dev, *br_indev;
+	br_indev = nf_bridge_get_physindev(skb, net);
+	if (!br_indev) {
+		kfree_skb(skb);
+		return 0;
+	}
+
-				skb->dev = nf_bridge->physindev;
+				skb->dev = br_indev;
-		rt = bridge_parent_rtable(nf_bridge->physindev);
+		rt = bridge_parent_rtable(br_indev);
-	skb->dev = nf_bridge->physindev;
+	skb->dev = br_indev;
-	nf_bridge->physindev = skb->dev;
+	nf_bridge->physinif = skb->dev->ifindex;
-		in = nf_bridge->physindev;
+		in = nf_bridge_get_physindev(skb, net);
+		if (!in) {
+			kfree_skb(skb);
+			return 0;
+		}
+	struct net_device *br_indev;
+
+	br_indev = nf_bridge_get_physindev(skb, dev_net(skb->dev));
+	if (!br_indev) {
+		kfree_skb(skb);
+		return;
+	}
-	skb->dev = nf_bridge->physindev;
+	skb->dev = br_indev;
```

### File: `net/bridge/br_netfilter_ipv6.c`

**Changed lines:**
```diff
-	struct net_device *dev = skb->dev;
+	struct net_device *dev = skb->dev, *br_indev;
+	br_indev = nf_bridge_get_physindev(skb, net);
+	if (!br_indev) {
+		kfree_skb(skb);
+		return 0;
+	}
+
-			skb->dev = nf_bridge->physindev;
+			skb->dev = br_indev;
-		rt = bridge_parent_rtable(nf_bridge->physindev);
+		rt = bridge_parent_rtable(br_indev);
-	skb->dev = nf_bridge->physindev;
+	skb->dev = br_indev;
```

### File: `net/ipv4/netfilter/nf_reject_ipv4.c`

**Changed lines:**
```diff
-	struct net_device *br_indev __maybe_unused;
-	br_indev = nf_bridge_get_physindev(oldskb, net);
-	if (br_indev) {
+	if (nf_bridge_info_exists(oldskb)) {
+		struct net_device *br_indev;
+
+		br_indev = nf_bridge_get_physindev(oldskb, net);
+		if (!br_indev)
+			goto free_nskb;
```

### File: `net/ipv6/netfilter/nf_reject_ipv6.c`

**Changed lines:**
```diff
-	struct net_device *br_indev __maybe_unused;
-	br_indev = nf_bridge_get_physindev(oldskb, net);
-	if (br_indev) {
+	if (nf_bridge_info_exists(oldskb)) {
+		struct net_device *br_indev;
+
+		br_indev = nf_bridge_get_physindev(oldskb, net);
+		if (!br_indev) {
+			kfree_skb(nskb);
+			return;
+		}
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-		if (!nft_is_active(net, ext))
+		if (!nft_is_active_next(net, ext))
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
+	u32 num_regs = 0, key_num_regs = 0;
-	u32 num_regs = 0;
+	key_num_regs = DIV_ROUND_UP(desc->klen, sizeof(u32));
+	if (key_num_regs != num_regs)
+		return -EINVAL;
+
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-	if (nft_set_elem_expired(ext))
+	if (nft_set_elem_expired(ext) || nft_set_elem_is_dead(ext))
```

### File: `net/netfilter/nf_tables_api.c`

**Changed lines:**
```diff
-		if (desc.field_count > 1 && !(flags & NFT_SET_CONCAT))
+		if (desc.field_count > 1) {
+			if (!(flags & NFT_SET_CONCAT))
+				return -EINVAL;
+		} else if (flags & NFT_SET_CONCAT) {
+		}
```

### File: `net/netfilter/ipvs/ip_vs_xmit.c`

**Changed lines:**
```diff
-			__IP6_INC_STATS(net, idev, IPSTATS_MIB_INHDRERRORS);
+			IP6_INC_STATS(net, idev, IPSTATS_MIB_INHDRERRORS);
-			__IP_INC_STATS(net, IPSTATS_MIB_INHDRERRORS);
+			IP_INC_STATS(net, IPSTATS_MIB_INHDRERRORS);
```

### File: `tools/lib/bpf/libbpf.c`

**Changed lines:**
```diff
+static int probe_kern_arg_ctx_tag(void)
+{
+	/* To minimize merge conflicts with BPF token series that refactors
+	 * feature detection code a lot, we don't integrate
+	 * probe_kern_arg_ctx_tag() into kernel_supports() feature-detection
+	 * framework yet, doing our own caching internally.
+	 * This will be cleaned up a bit later when bpf/bpf-next trees settle.
+	 */
+	static int cached_result = -1;
+	static const char strs[] = "\0a\0b\0arg:ctx\0";
+	const __u32 types[] = {
+		/* [1] INT */
+		BTF_TYPE_INT_ENC(1 /* "a" */, BTF_INT_SIGNED, 0, 32, 4),
+		/* [2] PTR -> VOID */
+		BTF_TYPE_ENC(0, BTF_INFO_ENC(BTF_KIND_PTR, 0, 0), 0),
+		/* [3] FUNC_PROTO `int(void *a)` */
+		BTF_TYPE_ENC(0, BTF_INFO_ENC(BTF_KIND_FUNC_PROTO, 0, 1), 1),
+		BTF_PARAM_ENC(1 /* "a" */, 2),
+		/* [4] FUNC 'a' -> FUNC_PROTO (main prog) */
+		BTF_TYPE_ENC(1 /* "a" */, BTF_INFO_ENC(BTF_KIND_FUNC, 0, BTF_FUNC_GLOBAL), 3),
+		/* [5] FUNC_PROTO `int(void *b __arg_ctx)` */
+		BTF_TYPE_ENC(0, BTF_INFO_ENC(BTF_KIND_FUNC_PROTO, 0, 1), 1),
+		BTF_PARAM_ENC(3 /* "b" */, 2),
+		/* [6] FUNC 'b' -> FUNC_PROTO (subprog) */
+		BTF_TYPE_ENC(3 /* "b" */, BTF_INFO_ENC(BTF_KIND_FUNC, 0, BTF_FUNC_GLOBAL), 5),
+		/* [7] DECL_TAG 'arg:ctx' -> func 'b' arg 'b' */
+		BTF_TYPE_DECL_TAG_ENC(5 /* "arg:ctx" */, 6, 0),
+	};
+	const struct bpf_insn insns[] = {
+		/* main prog */
+		BPF_CALL_REL(+1),
+		BPF_EXIT_INSN(),
+		/* global subprog */
+		BPF_EMIT_CALL(BPF_FUNC_get_func_ip), /* needs PTR_TO_CTX */
+		BPF_EXIT_INSN(),
+	};
+	const struct bpf_func_info_min func_infos[] = {
+		{ 0, 4 }, /* main prog -> FUNC 'a' */
+		{ 2, 6 }, /* subprog -> FUNC 'b' */
+	};
+	LIBBPF_OPTS(bpf_prog_load_opts, opts);
+	int prog_fd, btf_fd, insn_cnt = ARRAY_SIZE(insns);
+
+	if (cached_result >= 0)
+		return cached_result;
+
+	btf_fd = libbpf__load_raw_btf((char *)types, sizeof(types), strs, sizeof(strs));
+	if (btf_fd < 0)
+		return 0;
+
... (truncated)
```

### File: `tools/testing/selftests/bpf/prog_tests/test_global_funcs.c`

**Changed lines:**
```diff
+	struct btf *kern_btf = NULL;
+
+	kern_btf = btf__load_vmlinux_btf();
+	if (!ASSERT_OK_PTR(kern_btf, "kern_btf_load"))
+		return;
+
+	/* simple detection of kernel native arg:ctx tag support */
+	if (btf__find_by_name_kind(kern_btf, "bpf_subprog_arg_info", BTF_KIND_STRUCT) > 0) {
+		test__skip();
+		btf__free(kern_btf);
+		return;
+	}
+	btf__free(kern_btf);
```

### File: `include/linux/btf.h`

**Changed lines:**
```diff
-const struct btf_member *
+const struct btf_type *
```

### File: `kernel/bpf/btf.c`

**Changed lines:**
```diff
-const struct btf_member *
-btf_get_prog_ctx_type(struct bpf_verifier_log *log, const struct btf *btf,
-		      const struct btf_type *t, enum bpf_prog_type prog_type,
-		      int arg)
+static const struct btf_type *find_canonical_prog_ctx_type(enum bpf_prog_type prog_type)
-	const struct btf_type *ctx_struct;
-	const char *tname, *ctx_tname;
-	if (!conv_struct) {
-		bpf_log(log, "btf_vmlinux is malformed\n");
+	if (!conv_struct)
-	}
+	/* prog_type is valid bpf program type. No need for bounds check. */
+	ctx_type = btf_type_member(conv_struct) + bpf_ctx_convert_map[prog_type] * 2;
+	/* ctx_type is a pointer to prog_ctx_type in vmlinux.
+	 * Like 'struct __sk_buff'
+	 */
+	return btf_type_by_id(btf_vmlinux, ctx_type->type);
+}
+
+static int find_kern_ctx_type_id(enum bpf_prog_type prog_type)
+{
+	const struct btf_type *conv_struct;
+	const struct btf_member *ctx_type;
+
+	conv_struct = bpf_ctx_convert.t;
+	if (!conv_struct)
+		return -EFAULT;
+	/* prog_type is valid bpf program type. No need for bounds check. */
+	ctx_type = btf_type_member(conv_struct) + bpf_ctx_convert_map[prog_type] * 2 + 1;
+	/* ctx_type is a pointer to prog_ctx_type in vmlinux.
+	 * Like 'struct sk_buff'
+	 */
+	return ctx_type->type;
+}
+
+const struct btf_type *
+btf_get_prog_ctx_type(struct bpf_verifier_log *log, const struct btf *btf,
+		      const struct btf_type *t, enum bpf_prog_type prog_type,
+		      int arg)
+{
+	const struct btf_type *ctx_type;
+	const char *tname, *ctx_tname;
+
-	/* prog_type is valid bpf program type. No need for bounds check. */
-	ctx_type = btf_type_member(conv_struct) + bpf_ctx_convert_map[prog_type] * 2;
-	/* ctx_struct is a pointer to prog_ctx_type in vmlinux.
-	 * Like 'struct __sk_buff'
-	 */
-	ctx_struct = btf_type_by_id(btf_vmlinux, ctx_type->type);
-	if (!ctx_struct)
... (truncated)
```

### File: `kernel/bpf/btf.c`

**Changed lines:**
```diff
+/* forward declarations for arch-specific underlying types of
+ * bpf_user_pt_regs_t; this avoids the need for arch-specific #ifdef
+ * compilation guards below for BPF_PROG_TYPE_PERF_EVENT checks, but still
+ * works correctly with __builtin_types_compatible_p() on respective
+ * architectures
+ */
+struct user_regs_struct;
+struct user_pt_regs;
+
+static int btf_validate_prog_ctx_type(struct bpf_verifier_log *log, const struct btf *btf,
+				      const struct btf_type *t, int arg,
+				      enum bpf_prog_type prog_type,
+				      enum bpf_attach_type attach_type)
+{
+	const struct btf_type *ctx_type;
+	const char *tname, *ctx_tname;
+
+	if (!btf_is_ptr(t)) {
+		bpf_log(log, "arg#%d type isn't a pointer\n", arg);
+		return -EINVAL;
+	}
+	t = btf_type_by_id(btf, t->type);
+
+	/* KPROBE and PERF_EVENT programs allow bpf_user_pt_regs_t typedef */
+	if (prog_type == BPF_PROG_TYPE_KPROBE || prog_type == BPF_PROG_TYPE_PERF_EVENT) {
+		while (btf_type_is_modifier(t) && !btf_type_is_typedef(t))
+			t = btf_type_by_id(btf, t->type);
+
+		if (btf_type_is_typedef(t)) {
+			tname = btf_name_by_offset(btf, t->name_off);
+			if (tname && strcmp(tname, "bpf_user_pt_regs_t") == 0)
+				return 0;
+		}
+	}
+
+	/* all other program types don't use typedefs for context type */
+	while (btf_type_is_modifier(t))
+		t = btf_type_by_id(btf, t->type);
+
+	/* `void *ctx __arg_ctx` is always valid */
+	if (btf_type_is_void(t))
+		return 0;
+
+	tname = btf_name_by_offset(btf, t->name_off);
+	if (str_is_empty(tname)) {
+		bpf_log(log, "arg#%d type doesn't have a name\n", arg);
+		return -EINVAL;
+	}
+
+	/* special cases */
... (truncated)
```

### File: `tools/testing/selftests/bpf/progs/verifier_global_subprogs.c`

**Changed lines:**
```diff
+#include <bpf/bpf_tracing.h>
+__weak int raw_tp_canonical(struct bpf_raw_tracepoint_args *ctx __arg_ctx)
+{
+	return 0;
+}
+
+__weak int raw_tp_u64_array(u64 *ctx __arg_ctx)
+{
+	return 0;
+}
+
-	return subprog_ctx_tag(ctx);
+	return subprog_ctx_tag(ctx) + raw_tp_canonical(ctx) + raw_tp_u64_array(ctx);
+}
+
+SEC("?raw_tp.w")
+__success __log_level(2)
+int arg_tag_ctx_raw_tp_writable(void *ctx)
+{
+	return subprog_ctx_tag(ctx) + raw_tp_canonical(ctx) + raw_tp_u64_array(ctx);
+}
+
+SEC("?tp_btf/sys_enter")
+__success __log_level(2)
+int arg_tag_ctx_raw_tp_btf(void *ctx)
+{
+	return subprog_ctx_tag(ctx) + raw_tp_canonical(ctx) + raw_tp_u64_array(ctx);
+}
+
+struct whatever { };
+
+__weak int tp_whatever(struct whatever *ctx __arg_ctx)
+{
+	return 0;
-	return subprog_ctx_tag(ctx);
+	return subprog_ctx_tag(ctx) + tp_whatever(ctx);
+}
+
+__weak int kprobe_subprog_pt_regs(struct pt_regs *ctx __arg_ctx)
+{
+	return 0;
+}
+
+__weak int kprobe_subprog_typedef(bpf_user_pt_regs_t *ctx __arg_ctx)
+{
+	return 0;
-	return subprog_ctx_tag(ctx);
+	return subprog_ctx_tag(ctx) +
+	       kprobe_subprog_pt_regs(ctx) +
+	       kprobe_subprog_typedef(ctx);
... (truncated)
```

### File: `tools/lib/bpf/libbpf.c`

**Changed lines:**
```diff
+static bool need_func_arg_type_fixup(const struct btf *btf, const struct bpf_program *prog,
+				     const char *subprog_name, int arg_idx,
+				     int arg_type_id, const char *ctx_name)
+{
+	const struct btf_type *t;
+	const char *tname;
+
+	/* check if existing parameter already matches verifier expectations */
+	t = skip_mods_and_typedefs(btf, arg_type_id, NULL);
+	if (!btf_is_ptr(t))
+		goto out_warn;
+
+	/* typedef bpf_user_pt_regs_t is a special PITA case, valid for kprobe
+	 * and perf_event programs, so check this case early on and forget
+	 * about it for subsequent checks
+	 */
+	while (btf_is_mod(t))
+		t = btf__type_by_id(btf, t->type);
+	if (btf_is_typedef(t) &&
+	    (prog->type == BPF_PROG_TYPE_KPROBE || prog->type == BPF_PROG_TYPE_PERF_EVENT)) {
+		tname = btf__str_by_offset(btf, t->name_off) ?: "<anon>";
+		if (strcmp(tname, "bpf_user_pt_regs_t") == 0)
+			return false; /* canonical type for kprobe/perf_event */
+	}
+
+	/* now we can ignore typedefs moving forward */
+	t = skip_mods_and_typedefs(btf, t->type, NULL);
+
+	/* if it's `void *`, definitely fix up BTF info */
+	if (btf_is_void(t))
+		return true;
+
+	/* if it's already proper canonical type, no need to fix up */
+	tname = btf__str_by_offset(btf, t->name_off) ?: "<anon>";
+	if (btf_is_struct(t) && strcmp(tname, ctx_name) == 0)
+		return false;
+
+	/* special cases */
+	switch (prog->type) {
+	case BPF_PROG_TYPE_KPROBE:
+	case BPF_PROG_TYPE_PERF_EVENT:
+		/* `struct pt_regs *` is expected, but we need to fix up */
+		if (btf_is_struct(t) && strcmp(tname, "pt_regs") == 0)
+			return true;
+		break;
+	case BPF_PROG_TYPE_RAW_TRACEPOINT:
+	case BPF_PROG_TYPE_RAW_TRACEPOINT_WRITABLE:
+		/* allow u64* as ctx */
+		if (btf_is_int(t) && t->size == 8)
+			return true;
... (truncated)
```

### File: `tools/testing/selftests/drivers/net/netdevsim/config`

**Changed lines:**
```diff
+CONFIG_DUMMY=y
+CONFIG_GENEVE=m
+CONFIG_IPV6=y
+CONFIG_NETDEVSIM=m
+CONFIG_NET_SCH_MQPRIO=y
+CONFIG_NET_SCH_MULTIQ=y
+CONFIG_NET_SCH_PRIO=y
+CONFIG_PSAMPLE=y
+CONFIG_PTP_1588_CLOCK_MOCK=y
+CONFIG_VXLAN=m
```

### File: `tools/testing/selftests/drivers/net/bonding/config`

**Changed lines:**
```diff
+CONFIG_IPV6=y
+CONFIG_NET_ACT_GACT=y
+CONFIG_NET_CLS_FLOWER=y
+CONFIG_NET_SCH_INGRESS=y
+CONFIG_NLMON=y
```

### File: `net/ethtool/features.c`

**Changed lines:**
```diff
+	ret = ethnl_ops_begin(dev);
+	if (ret < 0)
+		goto out_rtnl;
-		goto out_rtnl;
+		goto out_ops;
-		goto out_rtnl;
+		goto out_ops;
+out_ops:
+	ethnl_ops_complete(dev);
```

### File: `drivers/net/ethernet/mellanox/mlxsw/spectrum_acl_erp.c`

**Changed lines:**
```diff
+	unsigned long index;
-	*p_index = gen_pool_alloc(erp_core->erp_tables, num_rows * entry_size);
-	if (*p_index == 0)
+	index = gen_pool_alloc(erp_core->erp_tables, num_rows * entry_size);
+	if (!index)
-	*p_index -= MLXSW_SP_ACL_ERP_GENALLOC_OFFSET;
+
+	*p_index = index - MLXSW_SP_ACL_ERP_GENALLOC_OFFSET;
```

### File: `tools/testing/selftests/drivers/net/mlxsw/spectrum-2/tc_flower.sh`

**Changed lines:**
```diff
-	bloom_simple_test bloom_complex_test bloom_delta_test"
+	bloom_simple_test bloom_complex_test bloom_delta_test \
+	max_erp_entries_test"
+max_erp_entries_test()
+{
+	# The number of eRP entries is limited. Once the maximum number of eRPs
+	# has been reached, filters cannot be added. This test verifies that
+	# when this limit is reached, inserstion fails without crashing.
+
+	RET=0
+
+	local num_masks=32
+	local num_regions=15
+	local chain_failed
+	local mask_failed
+	local ret
+
+	if [[ "$tcflags" != "skip_sw" ]]; then
+		return 0;
+	fi
+
+	for ((i=1; i < $num_regions; i++)); do
+		for ((j=$num_masks; j >= 0; j--)); do
+			tc filter add dev $h2 ingress chain $i protocol ip \
+				pref $i	handle $j flower $tcflags \
+				dst_ip 192.1.0.0/$j &> /dev/null
+			ret=$?
+
+			if [ $ret -ne 0 ]; then
+				chain_failed=$i
+				mask_failed=$j
+				break 2
+			fi
+		done
+	done
+
+	# We expect to exceed the maximum number of eRP entries, so that
+	# insertion eventually fails. Otherwise, the test should be adjusted to
+	# add more filters.
+	check_fail $ret "expected to exceed number of eRP entries"
+
+	for ((; i >= 1; i--)); do
+		for ((j=0; j <= $num_masks; j++)); do
+			tc filter del dev $h2 ingress chain $i protocol ip \
+				pref $i handle $j flower &> /dev/null
+		done
+	done
+
+	log_test "max eRP entries test ($tcflags). " \
+		"max chain $chain_failed, mask $mask_failed"
... (truncated)
```

### File: `drivers/net/ethernet/mellanox/mlxsw/spectrum_acl_tcam.c`

**Changed lines:**
```diff
+	struct mlxsw_sp_acl_tcam *tcam = mlxsw_sp_acl_to_tcam(mlxsw_sp->acl);
-	mlxsw_sp_acl_tcam_region_id_put(region->group->tcam,
-					region->id);
+	mlxsw_sp_acl_tcam_region_id_put(tcam, region->id);
```

### File: `drivers/net/ethernet/mellanox/mlxsw/spectrum_acl_tcam.c`

**Changed lines:**
```diff
+	tcam->max_group_size = min_t(unsigned int, tcam->max_group_size,
+				     MLXSW_REG_PAGT_ACL_MAX_NUM);
```

### File: `tools/testing/selftests/drivers/net/mlxsw/spectrum-2/tc_flower.sh`

**Changed lines:**
```diff
-	max_erp_entries_test"
+	max_erp_entries_test max_group_size_test"
+max_group_size_test()
+{
+	# The number of ACLs in an ACL group is limited. Once the maximum
+	# number of ACLs has been reached, filters cannot be added. This test
+	# verifies that when this limit is reached, insertion fails without
+	# crashing.
+
+	RET=0
+
+	local num_acls=32
+	local max_size
+	local ret
+
+	if [[ "$tcflags" != "skip_sw" ]]; then
+		return 0;
+	fi
+
+	for ((i=1; i < $num_acls; i++)); do
+		if [[ $(( i % 2 )) == 1 ]]; then
+			tc filter add dev $h2 ingress pref $i proto ipv4 \
+				flower $tcflags dst_ip 198.51.100.1/32 \
+				ip_proto tcp tcp_flags 0x01/0x01 \
+				action drop &> /dev/null
+		else
+			tc filter add dev $h2 ingress pref $i proto ipv6 \
+				flower $tcflags dst_ip 2001:db8:1::1/128 \
+				action drop &> /dev/null
+		fi
+
+		ret=$?
+		[[ $ret -ne 0 ]] && max_size=$((i - 1)) && break
+	done
+
+	# We expect to exceed the maximum number of ACLs in a group, so that
+	# insertion eventually fails. Otherwise, the test should be adjusted to
+	# add more filters.
+	check_fail $ret "expected to exceed number of ACLs in a group"
+
+	for ((; i >= 1; i--)); do
+		if [[ $(( i % 2 )) == 1 ]]; then
+			tc filter del dev $h2 ingress pref $i proto ipv4 \
+				flower $tcflags dst_ip 198.51.100.1/32 \
+				ip_proto tcp tcp_flags 0x01/0x01 \
+				action drop &> /dev/null
+		else
+			tc filter del dev $h2 ingress pref $i proto ipv6 \
+				flower $tcflags dst_ip 2001:db8:1::1/128 \
+				action drop &> /dev/null
... (truncated)
```

### File: `drivers/net/ethernet/mellanox/mlxsw/spectrum_router.c`

**Changed lines:**
```diff
+	mlxsw_sp->router->netdevice_nb.notifier_call =
+		mlxsw_sp_router_netdevice_event;
+	err = register_netdevice_notifier_net(mlxsw_sp_net(mlxsw_sp),
+					      &mlxsw_sp->router->netdevice_nb);
+	if (err)
+		goto err_register_netdev_notifier;
+
-	mlxsw_sp->router->netdevice_nb.notifier_call =
-		mlxsw_sp_router_netdevice_event;
-	err = register_netdevice_notifier_net(mlxsw_sp_net(mlxsw_sp),
-					      &mlxsw_sp->router->netdevice_nb);
-	if (err)
-		goto err_register_netdev_notifier;
-
-err_register_netdev_notifier:
-	unregister_fib_notifier(mlxsw_sp_net(mlxsw_sp),
-				&mlxsw_sp->router->fib_nb);
+	unregister_netdevice_notifier_net(mlxsw_sp_net(mlxsw_sp),
+					  &router->netdevice_nb);
+err_register_netdev_notifier:
-	unregister_netdevice_notifier_net(mlxsw_sp_net(mlxsw_sp),
-					  &router->netdevice_nb);
+	unregister_netdevice_notifier_net(mlxsw_sp_net(mlxsw_sp),
+					  &router->netdevice_nb);
```

### File: `tools/testing/selftests/drivers/net/mlxsw/qos_pfc.sh`

**Changed lines:**
```diff
-# |   |                1Gbps |                    | 1Gbps                     |
```

### File: `tools/testing/selftests/drivers/net/mlxsw/qos_pfc.sh`

**Changed lines:**
```diff
+	local lanes_swp4
+	local pg1_size
+
-	dcb buffer set dev $swp4 buffer-size all:0 1:$_100KB
+	pg1_size=$_100KB
+
+	setup_wait_dev_with_timeout $swp4
+
+	lanes_swp4=$(ethtool $swp4 | grep 'Lanes:')
+	lanes_swp4=${lanes_swp4#*"Lanes: "}
+
+	# 8-lane ports use two buffers among which the configured buffer
+	# is split, so double the size to get twice (20K + 80K).
+	if [[ $lanes_swp4 -eq 8 ]]; then
+		pg1_size=$((pg1_size * 2))
+	fi
+
+	dcb buffer set dev $swp4 buffer-size all:0 1:$pg1_size
```

### File: `net/ipv6/mcast.c`

**Changed lines:**
```diff
+
+	mutex_lock(&idev->mc_lock);
+	mutex_unlock(&idev->mc_lock);
+
```

### File: `drivers/net/ethernet/intel/i40e/i40e_adminq_cmd.h`

**Changed lines:**
```diff
+#include <linux/types.h>
```

### File: `drivers/net/ethernet/intel/i40e/i40e_diag.h`

**Changed lines:**
```diff
+#include <linux/types.h>
```

## Section 5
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

## Section 6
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
