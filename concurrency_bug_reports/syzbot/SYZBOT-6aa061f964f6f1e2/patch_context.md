# Patch Context: SYZBOT-6aa061f964f6f1e2

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=e84fb4b3666dabd3917952fb33588daa891a6ad3

### Commit Message
```
[PATCH] netfilter: conntrack: use shared sysctl constants

Use shared sysctl variables for zero and one constants, as in commit
eec4844fae7c ("proc/sysctl: add shared variables for range check")

Fixes: 8f14c99c7eda ("netfilter: conntrack: limit sysctl setting for boolean options")
Signed-off-by: Matteo Croce <mcroce@redhat.com>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/nf_conntrack_standalone.c | 34 ++++++++++++-------------
 1 file changed, 16 insertions(+), 18 deletions(-)
```

### File: `net/netfilter/nf_conntrack_standalone.c`

**Changed lines:**
```diff
-static int zero;
-static int one = 1;
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=47e640af2e492cc28778dd6f894d50313f7fba75

### Commit Message
```
[PATCH] netfilter: add missing IS_ENABLED(CONFIG_NF_TABLES) check to
 header-file.

nf_tables.h defines an API comprising several inline functions and
macros that depend on the nft member of struct net.  However, this is
only defined is CONFIG_NF_TABLES is enabled.  Added preprocessor checks
to ensure that nf_tables.h will compile if CONFIG_NF_TABLES is disabled.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/net/netfilter/nf_tables.h | 4 ++++
 1 file changed, 4 insertions(+)
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_TABLES)
+
+#endif /* IS_ENABLED(CONFIG_NF_TABLES) */
+
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=c162610c7db2e9611a7b3ec806f9c97fcfec0b0b

### Commit Message
```
[PATCH 01/17] netfilter: synproxy: rename mss synproxy_options field

After introduce "mss_encode" field in the synproxy_options struct the field
"mss" is a little confusing. It has been renamed to "mss_option".

Signed-off-by: Fernando Fernandez Mancera <ffmancera@riseup.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/net/netfilter/nf_conntrack_synproxy.h | 2 +-
 net/ipv4/netfilter/ipt_SYNPROXY.c             | 4 ++--
 net/ipv6/netfilter/ip6t_SYNPROXY.c            | 4 ++--
 net/netfilter/nf_synproxy_core.c              | 8 ++++----
 net/netfilter/nft_synproxy.c                  | 4 ++--
 5 files changed, 11 insertions(+), 11 deletions(-)
```

### File: `include/net/netfilter/nf_conntrack_synproxy.h`

**Changed lines:**
```diff
-	u16				mss;
+	u16				mss_option;
```

### File: `net/ipv4/netfilter/ipt_SYNPROXY.c`

**Changed lines:**
```diff
-		opts.mss_encode = opts.mss;
-		opts.mss = info->mss;
+		opts.mss_encode = opts.mss_option;
+		opts.mss_option = info->mss;
```

### File: `net/ipv6/netfilter/ip6t_SYNPROXY.c`

**Changed lines:**
```diff
-		opts.mss_encode = opts.mss;
-		opts.mss = info->mss;
+		opts.mss_encode = opts.mss_option;
+		opts.mss_option = info->mss;
```

### File: `net/netfilter/nf_synproxy_core.c`

**Changed lines:**
```diff
-					opts->mss = get_unaligned_be16(ptr);
+					opts->mss_option = get_unaligned_be16(ptr);
-			       opts->mss);
+			       opts->mss_option);
-	opts->mss = mss;
+	opts->mss_option = mss;
-	opts->mss = mss;
+	opts->mss_option = mss;
```

### File: `net/netfilter/nft_synproxy.c`

**Changed lines:**
```diff
-	opts->mss_encode = opts->mss;
-	opts->mss = info->mss;
+	opts->mss_encode = opts->mss_option;
+	opts->mss_option = info->mss;
```

### File: `net/netfilter/nf_conntrack_standalone.c`

**Changed lines:**
```diff
-static int zero;
-static int one = 1;
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
-		.extra1 	= &zero,
-		.extra2 	= &one,
+		.extra1 	= SYSCTL_ZERO,
+		.extra2 	= SYSCTL_ONE,
```

### File: `net/netfilter/ipvs/ip_vs_ctl.c`

**Changed lines:**
```diff
-	rc = proc_dointvec(table, write, buffer, lenp, ppos);
+	struct ctl_table tmp = {
+		.data = &val,
+		.maxlen = sizeof(int),
+		.mode = table->mode,
+	};
+
+	rc = proc_dointvec(&tmp, write, buffer, lenp, ppos);
-		if ((*valp < 0) || (*valp > 3)) {
-			/* Restore the correct value */
-			*valp = val;
+		if (val < 0 || val > 3) {
+			rc = -EINVAL;
+			*valp = val;
+	struct ctl_table tmp = {
+		.data = &val,
+		.maxlen = table->maxlen,
+		.mode = table->mode,
+	};
-	/* backup the value first */
-
-	rc = proc_dointvec(table, write, buffer, lenp, ppos);
-	if (write && (valp[0] < 0 || valp[1] < 0 ||
-	    (valp[0] >= valp[1] && valp[1]))) {
-		/* Restore the correct value */
-		memcpy(valp, val, sizeof(val));
-	}
-	return rc;
-}
-
-static int
-proc_do_sync_mode(struct ctl_table *table, int write,
-		     void __user *buffer, size_t *lenp, loff_t *ppos)
-{
-	int *valp = table->data;
-	int val = *valp;
-	int rc;
-
-	rc = proc_dointvec(table, write, buffer, lenp, ppos);
-	if (write && (*valp != val)) {
-		if ((*valp < 0) || (*valp > 1)) {
-			/* Restore the correct value */
-			*valp = val;
-		}
+	rc = proc_dointvec(&tmp, write, buffer, lenp, ppos);
+	if (write) {
+		if (val[0] < 0 || val[1] < 0 ||
+		    (val[0] >= val[1] && val[1]))
+			rc = -EINVAL;
+		else
... (truncated)
```

### File: `net/netfilter/ipset/ip_set_hash_gen.h`

**Changed lines:**
```diff
-		n =  rcu_dereference_bh(hbucket(t, key));
+		n = rcu_dereference_bh(hbucket(t, key));
```

### File: `net/netfilter/ipset/ip_set_list_set.c`

**Changed lines:**
```diff
-		n =  NULL;
+		n = NULL;
```

### File: `net/netfilter/ipvs/ip_vs_core.c`

**Changed lines:**
```diff
-		union nf_inet_addr daddr =  { .all = { 0, 0, 0, 0 } };
+		union nf_inet_addr daddr = { .all = { 0, 0, 0, 0 } };
```

### File: `net/netfilter/ipvs/ip_vs_mh.c`

**Changed lines:**
```diff
-	table =  kcalloc(BITS_TO_LONGS(IP_VS_MH_TAB_SIZE),
-			 sizeof(unsigned long), GFP_KERNEL);
+	table = kcalloc(BITS_TO_LONGS(IP_VS_MH_TAB_SIZE),
+			sizeof(unsigned long), GFP_KERNEL);
```

### File: `net/netfilter/ipvs/ip_vs_proto_tcp.c`

**Changed lines:**
```diff
-	pd->tcp_state_table =  tcp_states;
+	pd->tcp_state_table = tcp_states;
```

### File: `net/netfilter/nf_conntrack_ftp.c`

**Changed lines:**
```diff
-	cmd->u3.ip =  htonl((array[0] << 24) | (array[1] << 16) |
+	cmd->u3.ip = htonl((array[0] << 24) | (array[1] << 16) |
```

### File: `net/netfilter/nf_conntrack_proto_tcp.c`

**Changed lines:**
```diff
-	[CTA_PROTOINFO_TCP_FLAGS_REPLY]	    = { .len =  sizeof(struct nf_ct_tcp_flags) },
+	[CTA_PROTOINFO_TCP_FLAGS_REPLY]	    = { .len = sizeof(struct nf_ct_tcp_flags) },
```

### File: `net/netfilter/nfnetlink_log.c`

**Changed lines:**
```diff
-	size =    nlmsg_total_size(sizeof(struct nfgenmsg))
+	size = nlmsg_total_size(sizeof(struct nfgenmsg))
-		size +=   nla_total_size(skb->dev->hard_header_len)
+		size += nla_total_size(skb->dev->hard_header_len)
```

### File: `net/netfilter/nfnetlink_queue.c`

**Changed lines:**
```diff
-	size =    nlmsg_total_size(sizeof(struct nfgenmsg))
+	size = nlmsg_total_size(sizeof(struct nfgenmsg))
-		size +=  (nla_total_size(sizeof(u_int32_t))	/* uid */
+		size += (nla_total_size(sizeof(u_int32_t))	/* uid */
```

### File: `net/netfilter/xt_IDLETIMER.c`

**Changed lines:**
```diff
-	err =  xt_register_target(&idletimer_tg);
+	err = xt_register_target(&idletimer_tg);
```

### File: `net/netfilter/nft_bitwise.c`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables_offload.h>
+static struct nft_data zero;
+
+static int nft_bitwise_offload(struct nft_offload_ctx *ctx,
+                               struct nft_flow_rule *flow,
+                               const struct nft_expr *expr)
+{
+	const struct nft_bitwise *priv = nft_expr_priv(expr);
+
+	if (memcmp(&priv->xor, &zero, sizeof(priv->xor) ||
+	    priv->sreg != priv->dreg))
+		return -EOPNOTSUPP;
+
+	memcpy(&ctx->regs[priv->dreg].mask, &priv->mask, sizeof(priv->mask));
+
+	return 0;
+}
+
+	.offload	= nft_bitwise_offload,
```

### File: `include/net/netfilter/nf_tables_offload.h`

**Changed lines:**
```diff
+	struct nft_data data;
```

### File: `net/netfilter/nft_immediate.c`

**Changed lines:**
```diff
-static int nft_immediate_offload(struct nft_offload_ctx *ctx,
-				 struct nft_flow_rule *flow,
-				 const struct nft_expr *expr)
+static int nft_immediate_offload_verdict(struct nft_offload_ctx *ctx,
+					 struct nft_flow_rule *flow,
+					 const struct nft_immediate_expr *priv)
-	const struct nft_immediate_expr *priv = nft_expr_priv(expr);
-	if (priv->dreg != NFT_REG_VERDICT)
-		return -EOPNOTSUPP;
-
+static int nft_immediate_offload(struct nft_offload_ctx *ctx,
+				 struct nft_flow_rule *flow,
+				 const struct nft_expr *expr)
+{
+	const struct nft_immediate_expr *priv = nft_expr_priv(expr);
+
+	if (priv->dreg == NFT_REG_VERDICT)
+		return nft_immediate_offload_verdict(ctx, flow, priv);
+
+	memcpy(&ctx->regs[priv->dreg].data, &priv->data, sizeof(priv->data));
+
+	return 0;
+}
+
```

### File: `include/linux/netfilter/ipset/ip_set.h`

**Changed lines:**
```diff
-#include <linux/netfilter/ipset/ip_set_timeout.h>
-#include <linux/netfilter/ipset/ip_set_comment.h>
-#include <linux/netfilter/ipset/ip_set_counter.h>
-#include <linux/netfilter/ipset/ip_set_skbinfo.h>
+/* How often should the gc be run by default */
+#define IPSET_GC_TIME			(3 * 60)
+
+/* Timeout period depending on the timeout value of the given set */
+#define IPSET_GC_PERIOD(timeout) \
+	((timeout/3) ? min_t(u32, (timeout)/3, IPSET_GC_TIME) : 1)
+
+/* Entry is set with no timeout value */
+#define IPSET_ELEM_PERMANENT	0
+
+/* Set is defined with timeout support: timeout value may be 0 */
+#define IPSET_NO_TIMEOUT	UINT_MAX
+
+/* Max timeout value, see msecs_to_jiffies() in jiffies.h */
+#define IPSET_MAX_TIMEOUT	(UINT_MAX >> 1)/MSEC_PER_SEC
+
+#define ip_set_adt_opt_timeout(opt, set)	\
+((opt)->ext.timeout != IPSET_NO_TIMEOUT ? (opt)->ext.timeout : (set)->timeout)
+
+static inline unsigned int
+ip_set_timeout_uget(struct nlattr *tb)
+{
+	unsigned int timeout = ip_set_get_h32(tb);
+
+	/* Normalize to fit into jiffies */
+	if (timeout > IPSET_MAX_TIMEOUT)
+		timeout = IPSET_MAX_TIMEOUT;
+
+	return timeout;
+}
+
+static inline bool
+ip_set_timeout_expired(const unsigned long *t)
+{
+	return *t != IPSET_ELEM_PERMANENT && time_is_before_jiffies(*t);
+}
+
+static inline void
+ip_set_timeout_set(unsigned long *timeout, u32 value)
+{
+	unsigned long t;
+
+	if (!value) {
+		*timeout = IPSET_ELEM_PERMANENT;
+		return;
+	}
... (truncated)
```

### File: `include/linux/netfilter/ipset/ip_set_comment.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_COMMENT_H
-#define _IP_SET_COMMENT_H
-
-/* Copyright (C) 2013 Oliver Smith <oliver@8.c.9.b.0.7.4.0.1.0.0.2.ip6.arpa>
- */
-
-#ifdef __KERNEL__
-
-static inline char*
-ip_set_comment_uget(struct nlattr *tb)
-{
-	return nla_data(tb);
-}
-
-/* Called from uadd only, protected by the set spinlock.
- * The kadt functions don't use the comment extensions in any way.
- */
-static inline void
-ip_set_init_comment(struct ip_set *set, struct ip_set_comment *comment,
-		    const struct ip_set_ext *ext)
-{
-	struct ip_set_comment_rcu *c = rcu_dereference_protected(comment->c, 1);
-	size_t len = ext->comment ? strlen(ext->comment) : 0;
-
-	if (unlikely(c)) {
-		set->ext_size -= sizeof(*c) + strlen(c->str) + 1;
-		kfree_rcu(c, rcu);
-		rcu_assign_pointer(comment->c, NULL);
-	}
-	if (!len)
-		return;
-	if (unlikely(len > IPSET_MAX_COMMENT_SIZE))
-		len = IPSET_MAX_COMMENT_SIZE;
-	c = kmalloc(sizeof(*c) + len + 1, GFP_ATOMIC);
-	if (unlikely(!c))
-		return;
-	strlcpy(c->str, ext->comment, len + 1);
-	set->ext_size += sizeof(*c) + strlen(c->str) + 1;
-	rcu_assign_pointer(comment->c, c);
-}
-
-/* Used only when dumping a set, protected by rcu_read_lock() */
-static inline int
-ip_set_put_comment(struct sk_buff *skb, const struct ip_set_comment *comment)
-{
-	struct ip_set_comment_rcu *c = rcu_dereference(comment->c);
-
-	if (!c)
-		return 0;
... (truncated)
```

### File: `include/linux/netfilter/ipset/ip_set_counter.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_COUNTER_H
-#define _IP_SET_COUNTER_H
-
-/* Copyright (C) 2015 Jozsef Kadlecsik <kadlec@netfilter.org> */
-
-#ifdef __KERNEL__
-
-static inline void
-ip_set_add_bytes(u64 bytes, struct ip_set_counter *counter)
-{
-	atomic64_add((long long)bytes, &(counter)->bytes);
-}
-
-static inline void
-ip_set_add_packets(u64 packets, struct ip_set_counter *counter)
-{
-	atomic64_add((long long)packets, &(counter)->packets);
-}
-
-static inline u64
-ip_set_get_bytes(const struct ip_set_counter *counter)
-{
-	return (u64)atomic64_read(&(counter)->bytes);
-}
-
-static inline u64
-ip_set_get_packets(const struct ip_set_counter *counter)
-{
-	return (u64)atomic64_read(&(counter)->packets);
-}
-
-static inline bool
-ip_set_match_counter(u64 counter, u64 match, u8 op)
-{
-	switch (op) {
-	case IPSET_COUNTER_NONE:
-		return true;
-	case IPSET_COUNTER_EQ:
-		return counter == match;
-	case IPSET_COUNTER_NE:
-		return counter != match;
-	case IPSET_COUNTER_LT:
-		return counter < match;
-	case IPSET_COUNTER_GT:
-		return counter > match;
-	}
-	return false;
-}
-
... (truncated)
```

### File: `include/linux/netfilter/ipset/ip_set_skbinfo.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_SKBINFO_H
-#define _IP_SET_SKBINFO_H
-
-/* Copyright (C) 2015 Jozsef Kadlecsik <kadlec@netfilter.org> */
-
-#ifdef __KERNEL__
-
-static inline void
-ip_set_get_skbinfo(struct ip_set_skbinfo *skbinfo,
-		   const struct ip_set_ext *ext,
-		   struct ip_set_ext *mext, u32 flags)
-{
-	mext->skbinfo = *skbinfo;
-}
-
-static inline bool
-ip_set_put_skbinfo(struct sk_buff *skb, const struct ip_set_skbinfo *skbinfo)
-{
-	/* Send nonzero parameters only */
-	return ((skbinfo->skbmark || skbinfo->skbmarkmask) &&
-		nla_put_net64(skb, IPSET_ATTR_SKBMARK,
-			      cpu_to_be64((u64)skbinfo->skbmark << 32 |
-					  skbinfo->skbmarkmask),
-			      IPSET_ATTR_PAD)) ||
-	       (skbinfo->skbprio &&
-		nla_put_net32(skb, IPSET_ATTR_SKBPRIO,
-			      cpu_to_be32(skbinfo->skbprio))) ||
-	       (skbinfo->skbqueue &&
-		nla_put_net16(skb, IPSET_ATTR_SKBQUEUE,
-			      cpu_to_be16(skbinfo->skbqueue)));
-}
-
-static inline void
-ip_set_init_skbinfo(struct ip_set_skbinfo *skbinfo,
-		    const struct ip_set_ext *ext)
-{
-	*skbinfo = ext->skbinfo;
-}
-
-#endif /* __KERNEL__ */
-#endif /* _IP_SET_SKBINFO_H */
```

### File: `include/linux/netfilter/ipset/ip_set_timeout.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_TIMEOUT_H
-#define _IP_SET_TIMEOUT_H
-
-/* Copyright (C) 2003-2013 Jozsef Kadlecsik <kadlec@netfilter.org> */
-
-#ifdef __KERNEL__
-
-/* How often should the gc be run by default */
-#define IPSET_GC_TIME			(3 * 60)
-
-/* Timeout period depending on the timeout value of the given set */
-#define IPSET_GC_PERIOD(timeout) \
-	((timeout/3) ? min_t(u32, (timeout)/3, IPSET_GC_TIME) : 1)
-
-/* Entry is set with no timeout value */
-#define IPSET_ELEM_PERMANENT	0
-
-/* Set is defined with timeout support: timeout value may be 0 */
-#define IPSET_NO_TIMEOUT	UINT_MAX
-
-/* Max timeout value, see msecs_to_jiffies() in jiffies.h */
-#define IPSET_MAX_TIMEOUT	(UINT_MAX >> 1)/MSEC_PER_SEC
-
-#define ip_set_adt_opt_timeout(opt, set)	\
-((opt)->ext.timeout != IPSET_NO_TIMEOUT ? (opt)->ext.timeout : (set)->timeout)
-
-static inline unsigned int
-ip_set_timeout_uget(struct nlattr *tb)
-{
-	unsigned int timeout = ip_set_get_h32(tb);
-
-	/* Normalize to fit into jiffies */
-	if (timeout > IPSET_MAX_TIMEOUT)
-		timeout = IPSET_MAX_TIMEOUT;
-
-	return timeout;
-}
-
-static inline bool
-ip_set_timeout_expired(const unsigned long *t)
-{
-	return *t != IPSET_ELEM_PERMANENT && time_is_before_jiffies(*t);
-}
-
-static inline void
-ip_set_timeout_set(unsigned long *timeout, u32 value)
-{
-	unsigned long t;
-
... (truncated)
```

### File: `net/netfilter/ipset/ip_set_hash_gen.h`

**Changed lines:**
```diff
-#include <linux/netfilter/ipset/ip_set_timeout.h>
+#include <linux/netfilter/ipset/ip_set.h>
```

### File: `net/netfilter/xt_set.c`

**Changed lines:**
```diff
-#include <linux/netfilter/ipset/ip_set_timeout.h>
```

### File: `include/linux/netfilter/ipset/ip_set_getport.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <uapi/linux/in.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_amanda.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_ftp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
-
+#include <uapi/linux/netfilter/nf_conntrack_tuple_common.h>
-struct nf_conntrack_expect;
-
```

### File: `include/linux/netfilter/nf_conntrack_h323.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+#include <uapi/linux/netfilter/nf_conntrack_tuple_common.h>
-struct nf_conn;
-
```

### File: `include/linux/netfilter/nf_conntrack_h323_asn1.h`

**Changed lines:**
```diff
+
+#include <linux/types.h>
```

### File: `include/linux/netfilter/nf_conntrack_irc.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_pptp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+#include <uapi/linux/netfilter/nf_conntrack_tuple_common.h>
-/* crap needed for nf_conntrack_compat.h */
-struct nf_conn;
-struct nf_conntrack_expect;
-
```

### File: `include/linux/netfilter/nf_conntrack_sip.h`

**Changed lines:**
```diff
-#include <net/netfilter/nf_conntrack_expect.h>
-
+#include <linux/skbuff.h>
+#include <net/netfilter/nf_conntrack_expect.h>
```

### File: `include/linux/netfilter/nf_conntrack_snmp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_tftp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+
```

### File: `include/net/netfilter/br_netfilter.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+
```

### File: `include/net/netfilter/ipv4/nf_dup_ipv4.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+#include <uapi/linux/in.h>
+
```

### File: `include/net/netfilter/ipv6/nf_defrag_ipv6.h`

**Changed lines:**
```diff
-struct net;
+#include <linux/skbuff.h>
+#include <linux/types.h>
+
```

### File: `include/net/netfilter/ipv6/nf_dup_ipv6.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+
```

### File: `include/net/netfilter/nf_conntrack_bridge.h`

**Changed lines:**
```diff
+#include <linux/module.h>
+#include <linux/types.h>
+#include <uapi/linux/if_ether.h>
+
```

### File: `include/net/netfilter/nf_conntrack_count.h`

**Changed lines:**
```diff
+#include <linux/spinlock.h>
+#include <net/netfilter/nf_conntrack_tuple.h>
+#include <net/netfilter/nf_conntrack_zones.h>
```

### File: `include/net/netfilter/nf_dup_netdev.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
+
```

### File: `include/net/netfilter/nf_flow_table.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
```

### File: `include/net/netfilter/nf_nat_helper.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
-
-struct sk_buff;
+#include <net/netfilter/nf_conntrack_expect.h>
```

### File: `include/net/netfilter/nf_nat_redirect.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+#include <uapi/linux/netfilter/nf_nat.h>
+
```

### File: `include/net/netfilter/nf_queue.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
```

### File: `include/net/netfilter/nf_reject.h`

**Changed lines:**
```diff
+#include <linux/types.h>
+#include <uapi/linux/in.h>
+
```

### File: `include/net/netfilter/nf_tables_ipv6.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
```

### File: `include/net/netfilter/nft_fib.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
+
```

### File: `include/net/netfilter/nft_meta.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
+
```

### File: `include/net/netfilter/nft_reject.h`

**Changed lines:**
```diff
+#include <linux/types.h>
+#include <net/netlink.h>
+#include <net/netfilter/nf_tables.h>
+#include <uapi/linux/netfilter/nf_tables.h>
+
```

### File: `include/uapi/linux/netfilter/xt_policy.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
```

### File: `include/net/netfilter/br_netfilter.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_BRIDGE_NETFILTER)
+#else
+	return NULL;
+#endif
+#if IS_ENABLED(CONFIG_BRIDGE_NETFILTER)
+#else
+	return NULL;
+#endif
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_TABLES)
+
+#endif /* IS_ENABLED(CONFIG_NF_TABLES) */
+
```

### File: `include/net/netfilter/nf_conntrack.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+
+#endif
+
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+
+#endif
+
```

### File: `include/net/netfilter/nf_conntrack_acct.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#else
+	return NULL;
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#else
+	return false;
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif /* IS_ENABLED(CONFIG_NF_CONNTRACK) */
+
```

### File: `include/net/netfilter/nf_conntrack_l4proto.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_timestamp.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#else
+	return false;
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
```

### File: `include/linux/netfilter/x_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_arp/arp_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_bridge/ebtables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_ipv4/ip_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_ipv6/ip6_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/br_netfilter.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_bridge.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_core.h`

**Changed lines:**
```diff
+
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_l4proto.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_tuple.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_flow_table.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_nat.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_queue.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+
```

### File: `include/net/netfilter/nf_synproxy.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter/nf_conntrack_dccp.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-#endif /* __KERNEL__ */
-
```

### File: `include/linux/netfilter/nf_conntrack_h323.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-
-#endif
```

### File: `include/linux/netfilter/nf_conntrack_irc.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-#endif /* __KERNEL__ */
```

### File: `include/linux/netfilter/nf_conntrack_pptp.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-#endif /* __KERNEL__ */
```

### File: `include/linux/netfilter/nf_conntrack_proto_gre.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-#endif /* __KERNEL__ */
```

### File: `include/linux/netfilter/nf_conntrack_sane.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-#endif /* __KERNEL__ */
-
```

### File: `include/linux/netfilter/nf_conntrack_sip.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-#endif /* __KERNEL__ */
```

### File: `include/Kbuild`

**Changed lines:**
```diff
-header-test-			+= linux/netfilter/ipset/ip_set.h
-header-test-			+= linux/netfilter/ipset/ip_set_bitmap.h
-header-test-			+= linux/netfilter/ipset/ip_set_comment.h
-header-test-			+= linux/netfilter/ipset/ip_set_counter.h
-header-test-			+= linux/netfilter/ipset/ip_set_getport.h
-header-test-			+= linux/netfilter/ipset/ip_set_hash.h
-header-test-			+= linux/netfilter/ipset/ip_set_list.h
-header-test-			+= linux/netfilter/ipset/ip_set_skbinfo.h
-header-test-			+= linux/netfilter/ipset/ip_set_timeout.h
-header-test-			+= linux/netfilter/nf_conntrack_amanda.h
-header-test-			+= linux/netfilter/nf_conntrack_ftp.h
-header-test-			+= linux/netfilter/nf_conntrack_h323.h
-header-test-			+= linux/netfilter/nf_conntrack_h323_asn1.h
-header-test-			+= linux/netfilter/nf_conntrack_irc.h
-header-test-			+= linux/netfilter/nf_conntrack_pptp.h
-header-test-			+= linux/netfilter/nf_conntrack_proto_gre.h
-header-test-			+= linux/netfilter/nf_conntrack_sip.h
-header-test-			+= linux/netfilter/nf_conntrack_snmp.h
-header-test-			+= linux/netfilter/nf_conntrack_tftp.h
-header-test-			+= linux/netfilter/x_tables.h
-header-test-			+= linux/netfilter_arp/arp_tables.h
-header-test-			+= linux/netfilter_bridge/ebtables.h
-header-test-			+= linux/netfilter_ipv4/ip4_tables.h
-header-test-			+= linux/netfilter_ipv4/ip_tables.h
-header-test-			+= linux/netfilter_ipv6/ip6_tables.h
-header-test-			+= net/netfilter/br_netfilter.h
-header-test-			+= net/netfilter/ipv4/nf_dup_ipv4.h
-header-test-			+= net/netfilter/ipv6/nf_defrag_ipv6.h
-header-test-			+= net/netfilter/ipv6/nf_dup_ipv6.h
-header-test-			+= net/netfilter/nf_conntrack.h
-header-test-			+= net/netfilter/nf_conntrack_acct.h
-header-test-			+= net/netfilter/nf_conntrack_bridge.h
-header-test-			+= net/netfilter/nf_conntrack_core.h
-header-test-			+= net/netfilter/nf_conntrack_count.h
-header-test-			+= net/netfilter/nf_conntrack_ecache.h
-header-test-			+= net/netfilter/nf_conntrack_expect.h
-header-test-			+= net/netfilter/nf_conntrack_extend.h
-header-test-			+= net/netfilter/nf_conntrack_helper.h
-header-test-			+= net/netfilter/nf_conntrack_l4proto.h
-header-test-			+= net/netfilter/nf_conntrack_labels.h
-header-test-			+= net/netfilter/nf_conntrack_seqadj.h
-header-test-			+= net/netfilter/nf_conntrack_synproxy.h
-header-test-			+= net/netfilter/nf_conntrack_timeout.h
-header-test-			+= net/netfilter/nf_conntrack_timestamp.h
-header-test-			+= net/netfilter/nf_conntrack_tuple.h
-header-test-			+= net/netfilter/nf_dup_netdev.h
-header-test-			+= net/netfilter/nf_flow_table.h
-header-test-			+= net/netfilter/nf_nat.h
-header-test-			+= net/netfilter/nf_nat_helper.h
-header-test-			+= net/netfilter/nf_nat_masquerade.h
... (truncated)
```

### File: `net/netfilter/nft_set_bitmap.c`

**Changed lines:**
```diff
-#include <net/netfilter/nf_tables.h>
+#include <net/netfilter/nf_tables_core.h>
```

### File: `net/netfilter/nft_set_hash.c`

**Changed lines:**
```diff
-#include <net/netfilter/nf_tables.h>
+#include <net/netfilter/nf_tables_core.h>
```

### File: `net/netfilter/nft_set_rbtree.c`

**Changed lines:**
```diff
-#include <net/netfilter/nf_tables.h>
+#include <net/netfilter/nf_tables_core.h>
```

### File: `net/netfilter/nf_nat_proto.c`

**Changed lines:**
```diff
-const struct nf_hook_ops nf_nat_ipv4_ops[] = {
+static const struct nf_hook_ops nf_nat_ipv4_ops[] = {
-const struct nf_hook_ops nf_nat_ipv6_ops[] = {
+static const struct nf_hook_ops nf_nat_ipv6_ops[] = {
```

### File: `net/netfilter/nf_conntrack_labels.c`

**Changed lines:**
```diff
-static spinlock_t nf_connlabels_lock;
+static __read_mostly DEFINE_SPINLOCK(nf_connlabels_lock);
-	spin_lock_init(&nf_connlabels_lock);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=0abc8bf4f2842e409926096f0fa009b468cbd855

### Commit Message
```
[PATCH] netfilter: add missing IS_ENABLED(CONFIG_NF_CONNTRACK) checks
 to some header-files.

struct nf_conn contains a "struct nf_conntrack ct_general" member and
struct net contains a "struct netns_ct ct" member which are both only
defined in CONFIG_NF_CONNTRACK is enabled.  These members are used in a
number of inline functions defined in other header-files.  Added
preprocessor checks to make sure the headers will compile if
CONFIG_NF_CONNTRACK is disabled.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/net/netfilter/nf_conntrack.h           | 10 ++++++++++
 include/net/netfilter/nf_conntrack_acct.h      | 13 +++++++++++++
 include/net/netfilter/nf_conntrack_l4proto.h   |  2 ++
 include/net/netfilter/nf_conntrack_timestamp.h |  6 ++++++
 4 files changed, 31 insertions(+)
```

### File: `include/net/netfilter/nf_conntrack.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+
+#endif
+
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+
+#endif
+
```

### File: `include/net/netfilter/nf_conntrack_acct.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#else
+	return NULL;
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#else
+	return false;
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif /* IS_ENABLED(CONFIG_NF_CONNTRACK) */
+
```

### File: `include/net/netfilter/nf_conntrack_l4proto.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_timestamp.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#else
+	return false;
+#endif
+#if IS_ENABLED(CONFIG_NF_CONNTRACK)
+#endif
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b3e80d44f5b1b470dd9e2dbc6816e63a5c519709

### Commit Message
```
[PATCH] bonding: fix lockdep warning in bond_get_stats()

In the "struct bonding", there is stats_lock.
This lock protects "bond_stats" in the "struct bonding".
bond_stats is updated in the bond_get_stats() and this function would be
executed concurrently. So, the lock is needed.

Bonding interfaces would be nested.
So, either stats_lock should use dynamic lockdep class key or stats_lock
should be used by spin_lock_nested(). In the current code, stats_lock is
using a dynamic lockdep class key.
But there is no updating stats_lock_key routine So, lockdep warning
will occur.

Test commands:
    ip link add bond0 type bond
    ip link add bond1 type bond
    ip link set bond0 master bond1
    ip link set bond0 nomaster
    ip link set bond1 master bond0

Splat looks like:
[   38.420603][  T957] 5.5.0+ #394 Not tainted
[   38.421074][  T957] ------------------------------------------------------
[   38.421837][  T957] ip/957 is trying to acquire lock:
[   38.422399][  T957] ffff888063262cd8 (&bond->stats_lock_key#2){+.+.}, at: bond_get_stats+0x90/0x4d0 [bonding]
[   38.423528][  T957]
[   38.423528][  T957] but task is already holding lock:
[   38.424526][  T957] ffff888065fd2cd8 (&bond->stats_lock_key){+.+.}, at: bond_get_stats+0x90/0x4d0 [bonding]
[   38.426075][  T957]
[   38.426075][  T957] which lock already depends on the new lock.
[   38.426075][  T957]
[   38.428536][  T957]
[   38.428536][  T957] the existing dependency chain (in reverse order) is:
[   38.429475][  T957]
[   38.429475][  T957] -> #1 (&bond->stats_lock_key){+.+.}:
[   38.430273][  T957]        _raw_spin_lock+0x30/0x70
[   38.430812][  T957]        bond_get_stats+0x90/0x4d0 [bonding]
[   38.431451][  T957]        dev_get_stats+0x1ec/0x270
[   38.432088][  T957]        bond_get_stats+0x1a5/0x4d0 [bonding]
[   38.432767][  T957]        dev_get_stats+0x1ec/0x270
[   38.433322][  T957]        rtnl_fill_stats+0x44/0xbe0
[   38.433866][  T957]        rtnl_fill_ifinfo+0xeb2/0x3720
[   38.434474][  T957] 
```

### File: `drivers/net/bonding/bond_main.c`

**Changed lines:**
```diff
+#ifdef CONFIG_LOCKDEP
+static int bond_get_lowest_level_rcu(struct net_device *dev)
+{
+	struct net_device *ldev, *next, *now, *dev_stack[MAX_NEST_DEV + 1];
+	struct list_head *niter, *iter, *iter_stack[MAX_NEST_DEV + 1];
+	int cur = 0, max = 0;
+
+	now = dev;
+	iter = &dev->adj_list.lower;
+
+	while (1) {
+		next = NULL;
+		while (1) {
+			ldev = netdev_next_lower_dev_rcu(now, &iter);
+			if (!ldev)
+				break;
+
+			next = ldev;
+			niter = &ldev->adj_list.lower;
+			dev_stack[cur] = now;
+			iter_stack[cur++] = iter;
+			if (max <= cur)
+				max = cur;
+			break;
+		}
+
+		if (!next) {
+			if (!cur)
+				return max;
+			next = dev_stack[--cur];
+			niter = iter_stack[cur];
+		}
+
+		now = next;
+		iter = niter;
+	}
+
+	return max;
+}
+#endif
+
+	int nest_level = 0;
-	spin_lock(&bond->stats_lock);
-	memcpy(stats, &bond->bond_stats, sizeof(*stats));
+#ifdef CONFIG_LOCKDEP
+	nest_level = bond_get_lowest_level_rcu(bond_dev);
+#endif
+
+	spin_lock_nested(&bond->stats_lock, nest_level);
+	memcpy(stats, &bond->bond_stats, sizeof(*stats));
... (truncated)
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=105333435b4f3b21ffc325f32fae17719310db64

### Commit Message
```
[PATCH] netfilter: connlabels: prefer static lock initialiser

seen during boot:
BUG: spinlock bad magic on CPU#2, swapper/0/1
 lock: nf_connlabels_lock+0x0/0x60, .magic: 00000000, .owner: <none>/-1, .owner_cpu: 0
Call Trace:
 do_raw_spin_lock+0x14e/0x1b0
 nf_connlabels_get+0x15/0x40
 ct_init_net+0xc4/0x270
 ops_init+0x56/0x1c0
 register_pernet_operations+0x1c8/0x350
 register_pernet_subsys+0x1f/0x40
 tcf_register_action+0x7c/0x1a0
 do_one_initcall+0x13d/0x2d9

Problem is that ct action init function can run before
connlabels_init().  Lock has not been initialised yet.

Fix it by using a static initialiser.

Fixes: b57dc7c13ea9 ("net/sched: Introduce action ct")
Signed-off-by: Florian Westphal <fw@strlen.de>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/nf_conntrack_labels.c | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

### File: `net/netfilter/nf_conntrack_labels.c`

**Changed lines:**
```diff
-static spinlock_t nf_connlabels_lock;
+static __read_mostly DEFINE_SPINLOCK(nf_connlabels_lock);
-	spin_lock_init(&nf_connlabels_lock);
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=a1b2f04ea527397fcacacd09e0d690927feef429

### Commit Message
```
[PATCH] netfilter: add missing includes to a number of header-files.

A number of netfilter header-files used declarations and definitions
from other headers without including them.  Added include directives to
make those declarations and definitions available.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/linux/netfilter/ipset/ip_set_getport.h   | 4 ++++
 include/linux/netfilter/nf_conntrack_amanda.h    | 4 ++++
 include/linux/netfilter/nf_conntrack_ftp.h       | 8 +++++---
 include/linux/netfilter/nf_conntrack_h323.h      | 7 +++++--
 include/linux/netfilter/nf_conntrack_h323_asn1.h | 2 ++
 include/linux/netfilter/nf_conntrack_irc.h       | 4 ++++
 include/linux/netfilter/nf_conntrack_pptp.h      | 9 +++++----
 include/linux/netfilter/nf_conntrack_sip.h       | 4 ++--
 include/linux/netfilter/nf_conntrack_snmp.h      | 3 +++
 include/linux/netfilter/nf_conntrack_tftp.h      | 5 +++++
 include/net/netfilter/br_netfilter.h             | 2 ++
 include/net/netfilter/ipv4/nf_dup_ipv4.h         | 3 +++
 include/net/netfilter/ipv6/nf_defrag_ipv6.h      | 4 +++-
 include/net/netfilter/ipv6/nf_dup_ipv6.h         | 2 ++
 include/net/netfilter/nf_conntrack_bridge.h      | 4 ++++
 include/net/netfilter/nf_conntrack_count.h       | 3 +++
 include/net/netfilter/nf_dup_netdev.h            | 2 ++
 include/net/netfilter/nf_flow_table.h            | 1 +
 include/net/netfilter/nf_nat_helper.h            | 4 ++--
 include/net/netfilter/nf_nat_redirect.h          | 3 +++
 include/net/netfilter/nf_queue.h                 | 2 ++
 include/net/netfilter/nf_reject.h                | 3 +++
 include/net/netfilter/nf_tables_ipv6.h           | 1 +
 include/net/netfilter/nft_fib.h                  | 2 ++
 include/net/netfilter/nft_meta.h                 | 2 ++
 include/net/netfilter/nft_reject.h               | 5 +++++
 include/uapi/linux/netfilter/xt_policy.h         | 1 +
 27 files changed, 80 insertions(+), 14 deletions(
```

### File: `include/linux/netfilter/ipset/ip_set_getport.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <uapi/linux/in.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_amanda.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_ftp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
-
+#include <uapi/linux/netfilter/nf_conntrack_tuple_common.h>
-struct nf_conntrack_expect;
-
```

### File: `include/linux/netfilter/nf_conntrack_h323.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+#include <uapi/linux/netfilter/nf_conntrack_tuple_common.h>
-struct nf_conn;
-
```

### File: `include/linux/netfilter/nf_conntrack_h323_asn1.h`

**Changed lines:**
```diff
+
+#include <linux/types.h>
```

### File: `include/linux/netfilter/nf_conntrack_irc.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_pptp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+#include <uapi/linux/netfilter/nf_conntrack_tuple_common.h>
-/* crap needed for nf_conntrack_compat.h */
-struct nf_conn;
-struct nf_conntrack_expect;
-
```

### File: `include/linux/netfilter/nf_conntrack_sip.h`

**Changed lines:**
```diff
-#include <net/netfilter/nf_conntrack_expect.h>
-
+#include <linux/skbuff.h>
+#include <net/netfilter/nf_conntrack_expect.h>
```

### File: `include/linux/netfilter/nf_conntrack_snmp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+
```

### File: `include/linux/netfilter/nf_conntrack_tftp.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
+#include <linux/types.h>
+#include <net/netfilter/nf_conntrack_expect.h>
+
```

### File: `include/net/netfilter/br_netfilter.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+
```

### File: `include/net/netfilter/ipv4/nf_dup_ipv4.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+#include <uapi/linux/in.h>
+
```

### File: `include/net/netfilter/ipv6/nf_defrag_ipv6.h`

**Changed lines:**
```diff
-struct net;
+#include <linux/skbuff.h>
+#include <linux/types.h>
+
```

### File: `include/net/netfilter/ipv6/nf_dup_ipv6.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+
```

### File: `include/net/netfilter/nf_conntrack_bridge.h`

**Changed lines:**
```diff
+#include <linux/module.h>
+#include <linux/types.h>
+#include <uapi/linux/if_ether.h>
+
```

### File: `include/net/netfilter/nf_conntrack_count.h`

**Changed lines:**
```diff
+#include <linux/spinlock.h>
+#include <net/netfilter/nf_conntrack_tuple.h>
+#include <net/netfilter/nf_conntrack_zones.h>
```

### File: `include/net/netfilter/nf_dup_netdev.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
+
```

### File: `include/net/netfilter/nf_flow_table.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
```

### File: `include/net/netfilter/nf_nat_helper.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
-
-struct sk_buff;
+#include <net/netfilter/nf_conntrack_expect.h>
```

### File: `include/net/netfilter/nf_nat_redirect.h`

**Changed lines:**
```diff
+#include <linux/skbuff.h>
+#include <uapi/linux/netfilter/nf_nat.h>
+
```

### File: `include/net/netfilter/nf_queue.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
+#include <linux/skbuff.h>
```

### File: `include/net/netfilter/nf_reject.h`

**Changed lines:**
```diff
+#include <linux/types.h>
+#include <uapi/linux/in.h>
+
```

### File: `include/net/netfilter/nf_tables_ipv6.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
```

### File: `include/net/netfilter/nft_fib.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
+
```

### File: `include/net/netfilter/nft_meta.h`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables.h>
+
```

### File: `include/net/netfilter/nft_reject.h`

**Changed lines:**
```diff
+#include <linux/types.h>
+#include <net/netlink.h>
+#include <net/netfilter/nf_tables.h>
+#include <uapi/linux/netfilter/nf_tables.h>
+
```

### File: `include/uapi/linux/netfilter/xt_policy.h`

**Changed lines:**
```diff
+#include <linux/netfilter.h>
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=43dd16efc7f235f153804500a4363769bd2276fc

### Commit Message
```
[PATCH] netfilter: nf_tables: store data in offload context registers

Store immediate data into offload context register. This allows follow
up instructions to take it from the corresponding source register.

This patch is required to support for payload mangling, although other
instructions that take data from source register will benefit from this
too.

Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/net/netfilter/nf_tables_offload.h |  1 +
 net/netfilter/nft_immediate.c             | 24 ++++++++++++++++-------
 2 files changed, 18 insertions(+), 7 deletions(-)
```

### File: `include/net/netfilter/nf_tables_offload.h`

**Changed lines:**
```diff
+	struct nft_data data;
```

### File: `net/netfilter/nft_immediate.c`

**Changed lines:**
```diff
-static int nft_immediate_offload(struct nft_offload_ctx *ctx,
-				 struct nft_flow_rule *flow,
-				 const struct nft_expr *expr)
+static int nft_immediate_offload_verdict(struct nft_offload_ctx *ctx,
+					 struct nft_flow_rule *flow,
+					 const struct nft_immediate_expr *priv)
-	const struct nft_immediate_expr *priv = nft_expr_priv(expr);
-	if (priv->dreg != NFT_REG_VERDICT)
-		return -EOPNOTSUPP;
-
+static int nft_immediate_offload(struct nft_offload_ctx *ctx,
+				 struct nft_flow_rule *flow,
+				 const struct nft_expr *expr)
+{
+	const struct nft_immediate_expr *priv = nft_expr_priv(expr);
+
+	if (priv->dreg == NFT_REG_VERDICT)
+		return nft_immediate_offload_verdict(ctx, flow, priv);
+
+	memcpy(&ctx->regs[priv->dreg].data, &priv->data, sizeof(priv->data));
+
+	return 0;
+}
+
```

## Section 9
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=bd96b4c75675e616eefef6d85d163530eef9c5e5

### Commit Message
```
[PATCH] netfilter: inline four headers files into another one.

linux/netfilter/ipset/ip_set.h included four other header files:

  include/linux/netfilter/ipset/ip_set_comment.h
  include/linux/netfilter/ipset/ip_set_counter.h
  include/linux/netfilter/ipset/ip_set_skbinfo.h
  include/linux/netfilter/ipset/ip_set_timeout.h

Of these the first three were not included anywhere else.  The last,
ip_set_timeout.h, was included in a couple of other places, but defined
inline functions which call other inline functions defined in ip_set.h,
so ip_set.h had to be included before it.

Inlined all four into ip_set.h, and updated the other files that
included ip_set_timeout.h.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Acked-by: Jozsef Kadlecsik <kadlec@netfilter.org>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/linux/netfilter/ipset/ip_set.h        | 238 +++++++++++++++++-
 .../linux/netfilter/ipset/ip_set_comment.h    |  73 ------
 .../linux/netfilter/ipset/ip_set_counter.h    |  84 -------
 .../linux/netfilter/ipset/ip_set_skbinfo.h    |  42 ----
 .../linux/netfilter/ipset/ip_set_timeout.h    |  77 ------
 net/netfilter/ipset/ip_set_hash_gen.h         |   2 +-
 net/netfilter/xt_set.c                        |   1 -
 7 files changed, 235 insertions(+), 282 deletions(-)
 delete mode 100644 include/linux/netfilter/ipset/ip_set_comment.h
 delete mode 100644 include/linux/netfilter/ipset/ip_set_counter.h
 delete mode 100644 include/linux/netfilter/ipset/ip_set_skbinfo.h
 delete mode 100644 include/linux/netfilter/ipset/ip_set_timeout.h
```

### File: `include/linux/netfilter/ipset/ip_set.h`

**Changed lines:**
```diff
-#include <linux/netfilter/ipset/ip_set_timeout.h>
-#include <linux/netfilter/ipset/ip_set_comment.h>
-#include <linux/netfilter/ipset/ip_set_counter.h>
-#include <linux/netfilter/ipset/ip_set_skbinfo.h>
+/* How often should the gc be run by default */
+#define IPSET_GC_TIME			(3 * 60)
+
+/* Timeout period depending on the timeout value of the given set */
+#define IPSET_GC_PERIOD(timeout) \
+	((timeout/3) ? min_t(u32, (timeout)/3, IPSET_GC_TIME) : 1)
+
+/* Entry is set with no timeout value */
+#define IPSET_ELEM_PERMANENT	0
+
+/* Set is defined with timeout support: timeout value may be 0 */
+#define IPSET_NO_TIMEOUT	UINT_MAX
+
+/* Max timeout value, see msecs_to_jiffies() in jiffies.h */
+#define IPSET_MAX_TIMEOUT	(UINT_MAX >> 1)/MSEC_PER_SEC
+
+#define ip_set_adt_opt_timeout(opt, set)	\
+((opt)->ext.timeout != IPSET_NO_TIMEOUT ? (opt)->ext.timeout : (set)->timeout)
+
+static inline unsigned int
+ip_set_timeout_uget(struct nlattr *tb)
+{
+	unsigned int timeout = ip_set_get_h32(tb);
+
+	/* Normalize to fit into jiffies */
+	if (timeout > IPSET_MAX_TIMEOUT)
+		timeout = IPSET_MAX_TIMEOUT;
+
+	return timeout;
+}
+
+static inline bool
+ip_set_timeout_expired(const unsigned long *t)
+{
+	return *t != IPSET_ELEM_PERMANENT && time_is_before_jiffies(*t);
+}
+
+static inline void
+ip_set_timeout_set(unsigned long *timeout, u32 value)
+{
+	unsigned long t;
+
+	if (!value) {
+		*timeout = IPSET_ELEM_PERMANENT;
+		return;
+	}
... (truncated)
```

### File: `include/linux/netfilter/ipset/ip_set_comment.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_COMMENT_H
-#define _IP_SET_COMMENT_H
-
-/* Copyright (C) 2013 Oliver Smith <oliver@8.c.9.b.0.7.4.0.1.0.0.2.ip6.arpa>
- */
-
-#ifdef __KERNEL__
-
-static inline char*
-ip_set_comment_uget(struct nlattr *tb)
-{
-	return nla_data(tb);
-}
-
-/* Called from uadd only, protected by the set spinlock.
- * The kadt functions don't use the comment extensions in any way.
- */
-static inline void
-ip_set_init_comment(struct ip_set *set, struct ip_set_comment *comment,
-		    const struct ip_set_ext *ext)
-{
-	struct ip_set_comment_rcu *c = rcu_dereference_protected(comment->c, 1);
-	size_t len = ext->comment ? strlen(ext->comment) : 0;
-
-	if (unlikely(c)) {
-		set->ext_size -= sizeof(*c) + strlen(c->str) + 1;
-		kfree_rcu(c, rcu);
-		rcu_assign_pointer(comment->c, NULL);
-	}
-	if (!len)
-		return;
-	if (unlikely(len > IPSET_MAX_COMMENT_SIZE))
-		len = IPSET_MAX_COMMENT_SIZE;
-	c = kmalloc(sizeof(*c) + len + 1, GFP_ATOMIC);
-	if (unlikely(!c))
-		return;
-	strlcpy(c->str, ext->comment, len + 1);
-	set->ext_size += sizeof(*c) + strlen(c->str) + 1;
-	rcu_assign_pointer(comment->c, c);
-}
-
-/* Used only when dumping a set, protected by rcu_read_lock() */
-static inline int
-ip_set_put_comment(struct sk_buff *skb, const struct ip_set_comment *comment)
-{
-	struct ip_set_comment_rcu *c = rcu_dereference(comment->c);
-
-	if (!c)
-		return 0;
... (truncated)
```

### File: `include/linux/netfilter/ipset/ip_set_counter.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_COUNTER_H
-#define _IP_SET_COUNTER_H
-
-/* Copyright (C) 2015 Jozsef Kadlecsik <kadlec@netfilter.org> */
-
-#ifdef __KERNEL__
-
-static inline void
-ip_set_add_bytes(u64 bytes, struct ip_set_counter *counter)
-{
-	atomic64_add((long long)bytes, &(counter)->bytes);
-}
-
-static inline void
-ip_set_add_packets(u64 packets, struct ip_set_counter *counter)
-{
-	atomic64_add((long long)packets, &(counter)->packets);
-}
-
-static inline u64
-ip_set_get_bytes(const struct ip_set_counter *counter)
-{
-	return (u64)atomic64_read(&(counter)->bytes);
-}
-
-static inline u64
-ip_set_get_packets(const struct ip_set_counter *counter)
-{
-	return (u64)atomic64_read(&(counter)->packets);
-}
-
-static inline bool
-ip_set_match_counter(u64 counter, u64 match, u8 op)
-{
-	switch (op) {
-	case IPSET_COUNTER_NONE:
-		return true;
-	case IPSET_COUNTER_EQ:
-		return counter == match;
-	case IPSET_COUNTER_NE:
-		return counter != match;
-	case IPSET_COUNTER_LT:
-		return counter < match;
-	case IPSET_COUNTER_GT:
-		return counter > match;
-	}
-	return false;
-}
-
... (truncated)
```

### File: `include/linux/netfilter/ipset/ip_set_skbinfo.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_SKBINFO_H
-#define _IP_SET_SKBINFO_H
-
-/* Copyright (C) 2015 Jozsef Kadlecsik <kadlec@netfilter.org> */
-
-#ifdef __KERNEL__
-
-static inline void
-ip_set_get_skbinfo(struct ip_set_skbinfo *skbinfo,
-		   const struct ip_set_ext *ext,
-		   struct ip_set_ext *mext, u32 flags)
-{
-	mext->skbinfo = *skbinfo;
-}
-
-static inline bool
-ip_set_put_skbinfo(struct sk_buff *skb, const struct ip_set_skbinfo *skbinfo)
-{
-	/* Send nonzero parameters only */
-	return ((skbinfo->skbmark || skbinfo->skbmarkmask) &&
-		nla_put_net64(skb, IPSET_ATTR_SKBMARK,
-			      cpu_to_be64((u64)skbinfo->skbmark << 32 |
-					  skbinfo->skbmarkmask),
-			      IPSET_ATTR_PAD)) ||
-	       (skbinfo->skbprio &&
-		nla_put_net32(skb, IPSET_ATTR_SKBPRIO,
-			      cpu_to_be32(skbinfo->skbprio))) ||
-	       (skbinfo->skbqueue &&
-		nla_put_net16(skb, IPSET_ATTR_SKBQUEUE,
-			      cpu_to_be16(skbinfo->skbqueue)));
-}
-
-static inline void
-ip_set_init_skbinfo(struct ip_set_skbinfo *skbinfo,
-		    const struct ip_set_ext *ext)
-{
-	*skbinfo = ext->skbinfo;
-}
-
-#endif /* __KERNEL__ */
-#endif /* _IP_SET_SKBINFO_H */
```

### File: `include/linux/netfilter/ipset/ip_set_timeout.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-#ifndef _IP_SET_TIMEOUT_H
-#define _IP_SET_TIMEOUT_H
-
-/* Copyright (C) 2003-2013 Jozsef Kadlecsik <kadlec@netfilter.org> */
-
-#ifdef __KERNEL__
-
-/* How often should the gc be run by default */
-#define IPSET_GC_TIME			(3 * 60)
-
-/* Timeout period depending on the timeout value of the given set */
-#define IPSET_GC_PERIOD(timeout) \
-	((timeout/3) ? min_t(u32, (timeout)/3, IPSET_GC_TIME) : 1)
-
-/* Entry is set with no timeout value */
-#define IPSET_ELEM_PERMANENT	0
-
-/* Set is defined with timeout support: timeout value may be 0 */
-#define IPSET_NO_TIMEOUT	UINT_MAX
-
-/* Max timeout value, see msecs_to_jiffies() in jiffies.h */
-#define IPSET_MAX_TIMEOUT	(UINT_MAX >> 1)/MSEC_PER_SEC
-
-#define ip_set_adt_opt_timeout(opt, set)	\
-((opt)->ext.timeout != IPSET_NO_TIMEOUT ? (opt)->ext.timeout : (set)->timeout)
-
-static inline unsigned int
-ip_set_timeout_uget(struct nlattr *tb)
-{
-	unsigned int timeout = ip_set_get_h32(tb);
-
-	/* Normalize to fit into jiffies */
-	if (timeout > IPSET_MAX_TIMEOUT)
-		timeout = IPSET_MAX_TIMEOUT;
-
-	return timeout;
-}
-
-static inline bool
-ip_set_timeout_expired(const unsigned long *t)
-{
-	return *t != IPSET_ELEM_PERMANENT && time_is_before_jiffies(*t);
-}
-
-static inline void
-ip_set_timeout_set(unsigned long *timeout, u32 value)
-{
-	unsigned long t;
-
... (truncated)
```

### File: `net/netfilter/ipset/ip_set_hash_gen.h`

**Changed lines:**
```diff
-#include <linux/netfilter/ipset/ip_set_timeout.h>
+#include <linux/netfilter/ipset/ip_set.h>
```

### File: `net/netfilter/xt_set.c`

**Changed lines:**
```diff
-#include <linux/netfilter/ipset/ip_set_timeout.h>
```

## Section 10
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=5785cf15fd74ec3b1a076fd39bc67382a8455fe7

### Commit Message
```
[PATCH] netfilter: nf_tables: add missing prototypes.

Sparse rightly complains about undeclared symbols.

  CHECK   net/netfilter/nft_set_hash.c
net/netfilter/nft_set_hash.c:647:21: warning: symbol 'nft_set_rhash_type' was not declared. Should it be static?
net/netfilter/nft_set_hash.c:670:21: warning: symbol 'nft_set_hash_type' was not declared. Should it be static?
net/netfilter/nft_set_hash.c:690:21: warning: symbol 'nft_set_hash_fast_type' was not declared. Should it be static?
  CHECK   net/netfilter/nft_set_bitmap.c
net/netfilter/nft_set_bitmap.c:296:21: warning: symbol 'nft_set_bitmap_type' was not declared. Should it be static?
  CHECK   net/netfilter/nft_set_rbtree.c
net/netfilter/nft_set_rbtree.c:470:21: warning: symbol 'nft_set_rbtree_type' was not declared. Should it be static?

Include nf_tables_core.h rather than nf_tables.h to pick up the additional definitions.

Signed-off-by: Valdis Kletnieks <valdis.kletnieks@vt.edu>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/nft_set_bitmap.c | 2 +-
 net/netfilter/nft_set_hash.c   | 2 +-
 net/netfilter/nft_set_rbtree.c | 2 +-
 3 files changed, 3 insertions(+), 3 deletions(-)
```

### File: `net/netfilter/nft_set_bitmap.c`

**Changed lines:**
```diff
-#include <net/netfilter/nf_tables.h>
+#include <net/netfilter/nf_tables_core.h>
```

### File: `net/netfilter/nft_set_hash.c`

**Changed lines:**
```diff
-#include <net/netfilter/nf_tables.h>
+#include <net/netfilter/nf_tables_core.h>
```

### File: `net/netfilter/nft_set_rbtree.c`

**Changed lines:**
```diff
-#include <net/netfilter/nf_tables.h>
+#include <net/netfilter/nf_tables_core.h>
```

## Section 11
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=7e59b3fea2a2510b52761c20ccc71d3e9f6b7db8

### Commit Message
```
[PATCH] netfilter: remove unnecessary spaces

This patch removes extra spaces.

Signed-off-by: yangxingwu <xingwu.yang@gmail.com>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/ipset/ip_set_hash_gen.h  | 2 +-
 net/netfilter/ipset/ip_set_list_set.c  | 2 +-
 net/netfilter/ipvs/ip_vs_core.c        | 2 +-
 net/netfilter/ipvs/ip_vs_mh.c          | 4 ++--
 net/netfilter/ipvs/ip_vs_proto_tcp.c   | 2 +-
 net/netfilter/nf_conntrack_ftp.c       | 2 +-
 net/netfilter/nf_conntrack_proto_tcp.c | 2 +-
 net/netfilter/nfnetlink_log.c          | 4 ++--
 net/netfilter/nfnetlink_queue.c        | 4 ++--
 net/netfilter/xt_IDLETIMER.c           | 2 +-
 10 files changed, 13 insertions(+), 13 deletions(-)
```

### File: `net/netfilter/ipset/ip_set_hash_gen.h`

**Changed lines:**
```diff
-		n =  rcu_dereference_bh(hbucket(t, key));
+		n = rcu_dereference_bh(hbucket(t, key));
```

### File: `net/netfilter/ipset/ip_set_list_set.c`

**Changed lines:**
```diff
-		n =  NULL;
+		n = NULL;
```

### File: `net/netfilter/ipvs/ip_vs_core.c`

**Changed lines:**
```diff
-		union nf_inet_addr daddr =  { .all = { 0, 0, 0, 0 } };
+		union nf_inet_addr daddr = { .all = { 0, 0, 0, 0 } };
```

### File: `net/netfilter/ipvs/ip_vs_mh.c`

**Changed lines:**
```diff
-	table =  kcalloc(BITS_TO_LONGS(IP_VS_MH_TAB_SIZE),
-			 sizeof(unsigned long), GFP_KERNEL);
+	table = kcalloc(BITS_TO_LONGS(IP_VS_MH_TAB_SIZE),
+			sizeof(unsigned long), GFP_KERNEL);
```

### File: `net/netfilter/ipvs/ip_vs_proto_tcp.c`

**Changed lines:**
```diff
-	pd->tcp_state_table =  tcp_states;
+	pd->tcp_state_table = tcp_states;
```

### File: `net/netfilter/nf_conntrack_ftp.c`

**Changed lines:**
```diff
-	cmd->u3.ip =  htonl((array[0] << 24) | (array[1] << 16) |
+	cmd->u3.ip = htonl((array[0] << 24) | (array[1] << 16) |
```

### File: `net/netfilter/nf_conntrack_proto_tcp.c`

**Changed lines:**
```diff
-	[CTA_PROTOINFO_TCP_FLAGS_REPLY]	    = { .len =  sizeof(struct nf_ct_tcp_flags) },
+	[CTA_PROTOINFO_TCP_FLAGS_REPLY]	    = { .len = sizeof(struct nf_ct_tcp_flags) },
```

### File: `net/netfilter/nfnetlink_log.c`

**Changed lines:**
```diff
-	size =    nlmsg_total_size(sizeof(struct nfgenmsg))
+	size = nlmsg_total_size(sizeof(struct nfgenmsg))
-		size +=   nla_total_size(skb->dev->hard_header_len)
+		size += nla_total_size(skb->dev->hard_header_len)
```

### File: `net/netfilter/nfnetlink_queue.c`

**Changed lines:**
```diff
-	size =    nlmsg_total_size(sizeof(struct nfgenmsg))
+	size = nlmsg_total_size(sizeof(struct nfgenmsg))
-		size +=  (nla_total_size(sizeof(u_int32_t))	/* uid */
+		size += (nla_total_size(sizeof(u_int32_t))	/* uid */
```

### File: `net/netfilter/xt_IDLETIMER.c`

**Changed lines:**
```diff
-	err =  xt_register_target(&idletimer_tg);
+	err = xt_register_target(&idletimer_tg);
```

## Section 12
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=78458e3e08cda2aacaec9fde8c295dfc2f88618a

### Commit Message
```
[PATCH] netfilter: add missing IS_ENABLED(CONFIG_NETFILTER) checks to
 some header-files.

linux/netfilter.h defines a number of struct and inline function
definitions which are only available is CONFIG_NETFILTER is enabled.
These structs and functions are used in declarations and definitions in
other header-files.  Added preprocessor checks to make sure these
headers will compile if CONFIG_NETFILTER is disabled.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/linux/netfilter/x_tables.h           | 6 ++++++
 include/linux/netfilter_arp/arp_tables.h     | 2 ++
 include/linux/netfilter_bridge/ebtables.h    | 2 ++
 include/linux/netfilter_ipv4/ip_tables.h     | 4 ++++
 include/linux/netfilter_ipv6/ip6_tables.h    | 2 ++
 include/net/netfilter/br_netfilter.h         | 2 ++
 include/net/netfilter/nf_conntrack_bridge.h  | 2 ++
 include/net/netfilter/nf_conntrack_core.h    | 3 +++
 include/net/netfilter/nf_conntrack_l4proto.h | 2 ++
 include/net/netfilter/nf_conntrack_tuple.h   | 2 ++
 include/net/netfilter/nf_flow_table.h        | 4 ++++
 include/net/netfilter/nf_nat.h               | 4 ++++
 include/net/netfilter/nf_queue.h             | 5 +++++
 include/net/netfilter/nf_synproxy.h          | 4 ++++
 include/net/netfilter/nf_tables.h            | 8 ++++++++
 15 files changed, 52 insertions(+)
```

### File: `include/linux/netfilter/x_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_arp/arp_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_bridge/ebtables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_ipv4/ip_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/linux/netfilter_ipv6/ip6_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/br_netfilter.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_bridge.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_core.h`

**Changed lines:**
```diff
+
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_l4proto.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_conntrack_tuple.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_flow_table.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_nat.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_queue.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+
```

### File: `include/net/netfilter/nf_synproxy.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
+#if IS_ENABLED(CONFIG_NETFILTER)
+#endif
```

## Section 13
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=20a9379d9a03ee0712d225035308973ecc5f6783

### Commit Message
```
[PATCH] netfilter: remove "#ifdef __KERNEL__" guards from some
 headers.

A number of non-UAPI Netfilter header-files contained superfluous
"#ifdef __KERNEL__" guards.  Removed them.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/linux/netfilter/nf_conntrack_dccp.h      | 3 ---
 include/linux/netfilter/nf_conntrack_h323.h      | 4 ----
 include/linux/netfilter/nf_conntrack_irc.h       | 3 ---
 include/linux/netfilter/nf_conntrack_pptp.h      | 3 ---
 include/linux/netfilter/nf_conntrack_proto_gre.h | 2 --
 include/linux/netfilter/nf_conntrack_sane.h      | 4 ----
 include/linux/netfilter/nf_conntrack_sip.h       | 2 --
 7 files changed, 21 deletions(-)
```

### File: `include/linux/netfilter/nf_conntrack_dccp.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-#endif /* __KERNEL__ */
-
```

### File: `include/linux/netfilter/nf_conntrack_h323.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-
-#endif
```

### File: `include/linux/netfilter/nf_conntrack_irc.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-#endif /* __KERNEL__ */
```

### File: `include/linux/netfilter/nf_conntrack_pptp.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-#endif /* __KERNEL__ */
```

### File: `include/linux/netfilter/nf_conntrack_proto_gre.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-#endif /* __KERNEL__ */
```

### File: `include/linux/netfilter/nf_conntrack_sane.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-
-#endif /* __KERNEL__ */
-
```

### File: `include/linux/netfilter/nf_conntrack_sip.h`

**Changed lines:**
```diff
-#ifdef __KERNEL__
-#endif /* __KERNEL__ */
```

## Section 14
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=1b90af292e71b20d03b837d39406acfbdc5d4b2a

### Commit Message
```
[PATCH] ipvs: Improve robustness to the ipvs sysctl

The ipvs module parse the user buffer and save it to sysctl,
then check if the value is valid. invalid value occurs
over a period of time.
Here, I add a variable, struct ctl_table tmp, used to read
the value from the user buffer, and save only when it is valid.
I delete proc_do_sync_mode and use extra1/2 in table for the
proc_dointvec_minmax call.

Fixes: f73181c8288f ("ipvs: add support for sync threads")
Signed-off-by: Junwei Hu <hujunwei4@huawei.com>
Acked-by: Julian Anastasov <ja@ssi.bg>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/ipvs/ip_vs_ctl.c | 69 +++++++++++++++++-----------------
 1 file changed, 35 insertions(+), 34 deletions(-)
```

### File: `net/netfilter/ipvs/ip_vs_ctl.c`

**Changed lines:**
```diff
-	rc = proc_dointvec(table, write, buffer, lenp, ppos);
+	struct ctl_table tmp = {
+		.data = &val,
+		.maxlen = sizeof(int),
+		.mode = table->mode,
+	};
+
+	rc = proc_dointvec(&tmp, write, buffer, lenp, ppos);
-		if ((*valp < 0) || (*valp > 3)) {
-			/* Restore the correct value */
-			*valp = val;
+		if (val < 0 || val > 3) {
+			rc = -EINVAL;
+			*valp = val;
+	struct ctl_table tmp = {
+		.data = &val,
+		.maxlen = table->maxlen,
+		.mode = table->mode,
+	};
-	/* backup the value first */
-
-	rc = proc_dointvec(table, write, buffer, lenp, ppos);
-	if (write && (valp[0] < 0 || valp[1] < 0 ||
-	    (valp[0] >= valp[1] && valp[1]))) {
-		/* Restore the correct value */
-		memcpy(valp, val, sizeof(val));
-	}
-	return rc;
-}
-
-static int
-proc_do_sync_mode(struct ctl_table *table, int write,
-		     void __user *buffer, size_t *lenp, loff_t *ppos)
-{
-	int *valp = table->data;
-	int val = *valp;
-	int rc;
-
-	rc = proc_dointvec(table, write, buffer, lenp, ppos);
-	if (write && (*valp != val)) {
-		if ((*valp < 0) || (*valp > 1)) {
-			/* Restore the correct value */
-			*valp = val;
-		}
+	rc = proc_dointvec(&tmp, write, buffer, lenp, ppos);
+	if (write) {
+		if (val[0] < 0 || val[1] < 0 ||
+		    (val[0] >= val[1] && val[1]))
+			rc = -EINVAL;
+		else
... (truncated)
```

## Section 15
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=9211bfbff80a7604273086fec5685efcdc10be2b

### Commit Message
```
[PATCH] netfilter: add missing IS_ENABLED(CONFIG_BRIDGE_NETFILTER)
 checks to header-file.

br_netfilter.h defines inline functions that use an enum constant and
struct member that are only defined if CONFIG_BRIDGE_NETFILTER is
enabled.  Added preprocessor checks to ensure br_netfilter.h will
compile if CONFIG_BRIDGE_NETFILTER is disabled.

Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/net/netfilter/br_netfilter.h | 8 ++++++++
 1 file changed, 8 insertions(+)
```

### File: `include/net/netfilter/br_netfilter.h`

**Changed lines:**
```diff
+#if IS_ENABLED(CONFIG_BRIDGE_NETFILTER)
+#else
+	return NULL;
+#endif
+#if IS_ENABLED(CONFIG_BRIDGE_NETFILTER)
+#else
+	return NULL;
+#endif
```

## Section 16
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=8c0bb7873815bf8c3c4dfb24e8ebf4fefb4c35d2

### Commit Message
```
[PATCH] netfilter: synproxy: rename mss synproxy_options field

After introduce "mss_encode" field in the synproxy_options struct the field
"mss" is a little confusing. It has been renamed to "mss_option".

Signed-off-by: Fernando Fernandez Mancera <ffmancera@riseup.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/net/netfilter/nf_conntrack_synproxy.h | 2 +-
 net/ipv4/netfilter/ipt_SYNPROXY.c             | 4 ++--
 net/ipv6/netfilter/ip6t_SYNPROXY.c            | 4 ++--
 net/netfilter/nf_synproxy_core.c              | 8 ++++----
 net/netfilter/nft_synproxy.c                  | 4 ++--
 5 files changed, 11 insertions(+), 11 deletions(-)
```

### File: `include/net/netfilter/nf_conntrack_synproxy.h`

**Changed lines:**
```diff
-	u16				mss;
+	u16				mss_option;
```

### File: `net/ipv4/netfilter/ipt_SYNPROXY.c`

**Changed lines:**
```diff
-		opts.mss_encode = opts.mss;
-		opts.mss = info->mss;
+		opts.mss_encode = opts.mss_option;
+		opts.mss_option = info->mss;
```

### File: `net/ipv6/netfilter/ip6t_SYNPROXY.c`

**Changed lines:**
```diff
-		opts.mss_encode = opts.mss;
-		opts.mss = info->mss;
+		opts.mss_encode = opts.mss_option;
+		opts.mss_option = info->mss;
```

### File: `net/netfilter/nf_synproxy_core.c`

**Changed lines:**
```diff
-					opts->mss = get_unaligned_be16(ptr);
+					opts->mss_option = get_unaligned_be16(ptr);
-			       opts->mss);
+			       opts->mss_option);
-	opts->mss = mss;
+	opts->mss_option = mss;
-	opts->mss = mss;
+	opts->mss_option = mss;
```

### File: `net/netfilter/nft_synproxy.c`

**Changed lines:**
```diff
-	opts->mss_encode = opts->mss;
-	opts->mss = info->mss;
+	opts->mss_encode = opts->mss_option;
+	opts->mss_option = info->mss;
```

## Section 17
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=2a475c409fe81a76fb26a6b023509d648237bbe6

### Commit Message
```
[PATCH] kbuild: remove all netfilter headers from header-test
 blacklist.

All the blacklisted NF headers can now be compiled stand-alone, so
removed them from the blacklist.

Cc: Masahiro Yamada <yamada.masahiro@socionext.com>
Signed-off-by: Jeremy Sowden <jeremy@azazel.net>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 include/Kbuild | 74 --------------------------------------------------
 1 file changed, 74 deletions(-)
```

### File: `include/Kbuild`

**Changed lines:**
```diff
-header-test-			+= linux/netfilter/ipset/ip_set.h
-header-test-			+= linux/netfilter/ipset/ip_set_bitmap.h
-header-test-			+= linux/netfilter/ipset/ip_set_comment.h
-header-test-			+= linux/netfilter/ipset/ip_set_counter.h
-header-test-			+= linux/netfilter/ipset/ip_set_getport.h
-header-test-			+= linux/netfilter/ipset/ip_set_hash.h
-header-test-			+= linux/netfilter/ipset/ip_set_list.h
-header-test-			+= linux/netfilter/ipset/ip_set_skbinfo.h
-header-test-			+= linux/netfilter/ipset/ip_set_timeout.h
-header-test-			+= linux/netfilter/nf_conntrack_amanda.h
-header-test-			+= linux/netfilter/nf_conntrack_ftp.h
-header-test-			+= linux/netfilter/nf_conntrack_h323.h
-header-test-			+= linux/netfilter/nf_conntrack_h323_asn1.h
-header-test-			+= linux/netfilter/nf_conntrack_irc.h
-header-test-			+= linux/netfilter/nf_conntrack_pptp.h
-header-test-			+= linux/netfilter/nf_conntrack_proto_gre.h
-header-test-			+= linux/netfilter/nf_conntrack_sip.h
-header-test-			+= linux/netfilter/nf_conntrack_snmp.h
-header-test-			+= linux/netfilter/nf_conntrack_tftp.h
-header-test-			+= linux/netfilter/x_tables.h
-header-test-			+= linux/netfilter_arp/arp_tables.h
-header-test-			+= linux/netfilter_bridge/ebtables.h
-header-test-			+= linux/netfilter_ipv4/ip4_tables.h
-header-test-			+= linux/netfilter_ipv4/ip_tables.h
-header-test-			+= linux/netfilter_ipv6/ip6_tables.h
-header-test-			+= net/netfilter/br_netfilter.h
-header-test-			+= net/netfilter/ipv4/nf_dup_ipv4.h
-header-test-			+= net/netfilter/ipv6/nf_defrag_ipv6.h
-header-test-			+= net/netfilter/ipv6/nf_dup_ipv6.h
-header-test-			+= net/netfilter/nf_conntrack.h
-header-test-			+= net/netfilter/nf_conntrack_acct.h
-header-test-			+= net/netfilter/nf_conntrack_bridge.h
-header-test-			+= net/netfilter/nf_conntrack_core.h
-header-test-			+= net/netfilter/nf_conntrack_count.h
-header-test-			+= net/netfilter/nf_conntrack_ecache.h
-header-test-			+= net/netfilter/nf_conntrack_expect.h
-header-test-			+= net/netfilter/nf_conntrack_extend.h
-header-test-			+= net/netfilter/nf_conntrack_helper.h
-header-test-			+= net/netfilter/nf_conntrack_l4proto.h
-header-test-			+= net/netfilter/nf_conntrack_labels.h
-header-test-			+= net/netfilter/nf_conntrack_seqadj.h
-header-test-			+= net/netfilter/nf_conntrack_synproxy.h
-header-test-			+= net/netfilter/nf_conntrack_timeout.h
-header-test-			+= net/netfilter/nf_conntrack_timestamp.h
-header-test-			+= net/netfilter/nf_conntrack_tuple.h
-header-test-			+= net/netfilter/nf_dup_netdev.h
-header-test-			+= net/netfilter/nf_flow_table.h
-header-test-			+= net/netfilter/nf_nat.h
-header-test-			+= net/netfilter/nf_nat_helper.h
-header-test-			+= net/netfilter/nf_nat_masquerade.h
... (truncated)
```

## Section 18
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=bd8699e9e29287b5571b32b68c3dcd05985fa9b1

### Commit Message
```
[PATCH] netfilter: nft_bitwise: add offload support

Extract mask from bitwise operation and store it into the corresponding
context register so the cmp instruction can set the mask accordingly.

Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/nft_bitwise.c | 19 +++++++++++++++++++
 1 file changed, 19 insertions(+)
```

### File: `net/netfilter/nft_bitwise.c`

**Changed lines:**
```diff
+#include <net/netfilter/nf_tables_offload.h>
+static struct nft_data zero;
+
+static int nft_bitwise_offload(struct nft_offload_ctx *ctx,
+                               struct nft_flow_rule *flow,
+                               const struct nft_expr *expr)
+{
+	const struct nft_bitwise *priv = nft_expr_priv(expr);
+
+	if (memcmp(&priv->xor, &zero, sizeof(priv->xor) ||
+	    priv->sreg != priv->dreg))
+		return -EOPNOTSUPP;
+
+	memcpy(&ctx->regs[priv->dreg].mask, &priv->mask, sizeof(priv->mask));
+
+	return 0;
+}
+
+	.offload	= nft_bitwise_offload,
```

## Section 19
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=0a30ba509fdeea740bedb81ce3bee4f74a759654

### Commit Message
```
[PATCH] netfilter: nf_nat_proto: make tables static

Sparse warns about two tables not being declared.

  CHECK   net/netfilter/nf_nat_proto.c
net/netfilter/nf_nat_proto.c:725:26: warning: symbol 'nf_nat_ipv4_ops' was not declared. Should it be static?
net/netfilter/nf_nat_proto.c:964:26: warning: symbol 'nf_nat_ipv6_ops' was not declared. Should it be static?

And in fact they can indeed be static.

Signed-off-by: Valdis Kletnieks <valdis.kletnieks@vt.edu>
Acked-by: Florian Westphal <fw@strlen.de>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/nf_nat_proto.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `net/netfilter/nf_nat_proto.c`

**Changed lines:**
```diff
-const struct nf_hook_ops nf_nat_ipv4_ops[] = {
+static const struct nf_hook_ops nf_nat_ipv4_ops[] = {
-const struct nf_hook_ops nf_nat_ipv6_ops[] = {
+static const struct nf_hook_ops nf_nat_ipv6_ops[] = {
```
