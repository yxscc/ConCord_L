# Patch Context: SYZBOT-0540b60313a5559f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=993675a3100b16a4c80dfd70cbcde8ea7127b31d

### Commit Message
```
[PATCH] packet: reset network header if packet shorter than ll
 reserved space

If variable length link layer headers result in a packet shorter
than dev->hard_header_len, reset the network header offset. Else
skb->mac_len may exceed skb->len after skb_mac_reset_len.

packet_sendmsg_spkt already has similar logic.

Fixes: b84bbaf7a6c8 ("packet: in packet_snd start writing at link layer allocation")
Signed-off-by: Willem de Bruijn <willemb@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/packet/af_packet.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `net/packet/af_packet.c`

**Changed lines:**
```diff
+		if (len < reserve)
+			skb_reset_network_header(skb);
```
