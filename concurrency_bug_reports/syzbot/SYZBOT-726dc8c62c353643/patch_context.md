# Patch Context: SYZBOT-726dc8c62c353643

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ac52578d6e8d300dd50f790f29a24169b1edd26c

### Commit Message
```
[PATCH] hwrng: virtio - Fix race on data_avail and actual data

The virtio rng device kicks off a new entropy request whenever the
data available reaches zero.  When a new request occurs at the end
of a read operation, that is, when the result of that request is
only needed by the next reader, then there is a race between the
writing of the new data and the next reader.

This is because there is no synchronisation whatsoever between the
writer and the reader.

Fix this by writing data_avail with smp_store_release and reading
it with smp_load_acquire when we first enter read.  The subsequent
reads are safe because they're either protected by the first load
acquire, or by the completion mechanism.

Also remove the redundant zeroing of data_idx in random_recv_done
(data_idx must already be zero at this point) and data_avail in
request_entropy (ditto).

Reported-by: syzbot+726dc8c62c3536431ceb@syzkaller.appspotmail.com
Fixes: f7f510ec1957 ("virtio: An entropy device, as suggested by hpa.")
Signed-off-by: Herbert Xu <herbert@gondor.apana.org.au>
Acked-by: Michael S. Tsirkin <mst@redhat.com>
Signed-off-by: Herbert Xu <herbert@gondor.apana.org.au>
---
 drivers/char/hw_random/virtio-rng.c | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
```

### File: `drivers/char/hw_random/virtio-rng.c`

**Changed lines:**
```diff
+#include <asm/barrier.h>
+	unsigned int len;
-	if (!virtqueue_get_buf(vi->vq, &vi->data_avail))
+	if (!virtqueue_get_buf(vi->vq, &len))
-	vi->data_idx = 0;
-
+	smp_store_release(&vi->data_avail, len);
-	vi->data_avail = 0;
-	if (vi->data_avail) {
+	if (smp_load_acquire(&vi->data_avail)) {
```
