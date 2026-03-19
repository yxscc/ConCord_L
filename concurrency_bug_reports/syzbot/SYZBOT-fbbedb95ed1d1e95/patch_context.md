# Patch Context: SYZBOT-fbbedb95ed1d1e95

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4cd879515d686849eec5f718aeac62a70b067d82

### Commit Message
```
[PATCH] vhost_net: stop device during reset owner

We don't stop device before reset owner, this means we could try to
serve any virtqueue kick before reset dev->worker. This will result a
warn since the work was pending at llist during owner resetting. Fix
this by stopping device during owner reset.

Reported-by: syzbot+eb17c6162478cc50632c@syzkaller.appspotmail.com
Fixes: 3a4d5c94e9593 ("vhost_net: a kernel-level virtio server")
Signed-off-by: Jason Wang <jasowang@redhat.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/vhost/net.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `drivers/vhost/net.c`

**Changed lines:**
```diff
+	vhost_dev_stop(&n->dev);
```
