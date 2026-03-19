# Patch Context: SYZBOT-31ef9215c568bf85

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cb34b7cf17ecf33499c9298943f85af247abc1e9

### Commit Message
```
[PATCH] ipv6/sit: use DEV_STATS_INC() to avoid data-races

syzbot/KCSAN reported that multiple cpus are updating dev->stats.tx_error
concurrently.

This is because sit tunnels are NETIF_F_LLTX, meaning their ndo_start_xmit()
is not protected by a spinlock.

While original KCSAN report was about tx path, rx path has the same issue.

Reported-by: syzbot <syzkaller@googlegroups.com>
Signed-off-by: Eric Dumazet <edumazet@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/ipv6/sit.c | 22 +++++++++++-----------
 1 file changed, 11 insertions(+), 11 deletions(-)
```

### File: `net/ipv6/sit.c`

**Changed lines:**
```diff
-			tunnel->dev->stats.rx_errors++;
+			DEV_STATS_INC(tunnel->dev, rx_errors);
-				++tunnel->dev->stats.rx_frame_errors;
-				++tunnel->dev->stats.rx_errors;
+				DEV_STATS_INC(tunnel->dev, rx_frame_errors);
+				DEV_STATS_INC(tunnel->dev, rx_errors);
-			dev->stats.tx_carrier_errors++;
+			DEV_STATS_INC(dev, tx_carrier_errors);
-		dev->stats.tx_carrier_errors++;
+		DEV_STATS_INC(dev, tx_carrier_errors);
-		dev->stats.collisions++;
+		DEV_STATS_INC(dev, collisions);
-			dev->stats.collisions++;
+			DEV_STATS_INC(dev, collisions);
-			dev->stats.tx_dropped++;
+			DEV_STATS_INC(dev, tx_dropped);
-	dev->stats.tx_errors++;
+	DEV_STATS_INC(dev, tx_errors);
-	dev->stats.tx_errors++;
+	DEV_STATS_INC(dev, tx_errors);
-	dev->stats.tx_errors++;
+	DEV_STATS_INC(dev, tx_errors);
```
