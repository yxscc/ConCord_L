# Patch Context: SYZBOT-7f073540b1384a61

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aaa3149bbee9ba9b4e6f0bd6e3e7d191edeae942

### Commit Message
```
[PATCH] vhost_net: add missing lock nesting notation

We try to hold TX virtqueue mutex in vhost_net_rx_peek_head_len()
after RX virtqueue mutex is held in handle_rx(). This requires an
appropriate lock nesting notation to calm down deadlock detector.

Fixes: 0308813724606 ("vhost_net: basic polling support")
Reported-by: syzbot+7f073540b1384a614e09@syzkaller.appspotmail.com
Signed-off-by: Jason Wang <jasowang@redhat.com>
Acked-by: Michael S. Tsirkin <mst@redhat.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/vhost/net.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `drivers/vhost/net.c`

**Changed lines:**
```diff
-		mutex_lock(&vq->mutex);
+		mutex_lock_nested(&vq->mutex, 1);
-	mutex_lock(&vq->mutex);
+	mutex_lock_nested(&vq->mutex, 0);
```
