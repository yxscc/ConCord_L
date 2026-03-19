# Patch Context: SYZBOT-7e69ae83c99fe6c8

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de7d5084d82794a8e83afb994fcb07f82da3cd7b

### Commit Message
```
[PATCH] net: provide dev_lstats_read() helper

Many network drivers use hand-coded implementation of the same thing,
let's factorize things so that u64_stats_t adoption is done once.

Signed-off-by: Eric Dumazet <edumazet@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/loopback.c    | 24 +++++++++++++++++-------
 include/linux/netdevice.h |  2 ++
 2 files changed, 19 insertions(+), 7 deletions(-)
```

### File: `drivers/net/loopback.c`

**Changed lines:**
```diff
-static void loopback_get_stats64(struct net_device *dev,
-				 struct rtnl_link_stats64 *stats)
+void dev_lstats_read(struct net_device *dev, u64 *packets, u64 *bytes)
-	u64 bytes = 0;
-	u64 packets = 0;
+	*packets = 0;
+	*bytes = 0;
+
-			tbytes = lb_stats->bytes;
+			tbytes = lb_stats->bytes;
-		bytes   += tbytes;
-		packets += tpackets;
+		*bytes   += tbytes;
+		*packets += tpackets;
+}
+EXPORT_SYMBOL(dev_lstats_read);
+
+static void loopback_get_stats64(struct net_device *dev,
+				 struct rtnl_link_stats64 *stats)
+{
+	u64 packets, bytes;
+
+	dev_lstats_read(dev, &packets, &bytes);
+
```

### File: `include/linux/netdevice.h`

**Changed lines:**
```diff
+void dev_lstats_read(struct net_device *dev, u64 *packets, u64 *bytes);
+
```
