# Patch Context: SYZBOT-6745e272378d071c

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90e33d45940793def6f773b2d528e9f3c84ffdc7

### Commit Message
```
[PATCH] tun: enable napi_gro_frags() for TUN/TAP driver

Add a TUN/TAP receive mode that exercises the napi_gro_frags()
interface. This mode is available only in TAP mode, as the interface
expects packets with Ethernet headers.

Furthermore, packets follow the layout of the iovec_iter that was
received. The first iovec is the linear data, and every one after the
first is a fragment. If there are more fragments than the max number,
drop the packet. Additionally, invoke eth_get_headlen() to exercise flow
dissector code and to verify that the header resides in the linear data.

The napi_gro_frags() mode requires setting the IFF_NAPI_FRAGS option.
This is imposed because this mode is intended for testing via tools like
syzkaller and packetdrill, and the increased flexibility it provides can
introduce security vulnerabilities. This flag is accepted only if the
device is in TAP mode and has the IFF_NAPI flag set as well. This is
done because both of these are explicit requirements for correct
operation in this mode.

Signed-off-by: Petar Penkov <peterpenkov96@gmail.com>
Cc: Eric Dumazet <edumazet@google.com>
Cc: Mahesh Bandewar <maheshb@google.com>
Cc: Willem de Bruijn <willemb@google.com>
Cc: davem@davemloft.net
Cc: ppenkov@stanford.edu
Acked-by: Mahesh Bandewar <maheshb@google,com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/tun.c           | 134 ++++++++++++++++++++++++++++++++++--
 include/uapi/linux/if_tun.h |   1 +
 2 files changed, 129 insertions(+), 6 deletions(-)
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
+#include <linux/mutex.h>
-		      IFF_MULTI_QUEUE | IFF_NAPI)
+		      IFF_MULTI_QUEUE | IFF_NAPI | IFF_NAPI_FRAGS)
+
+	struct mutex napi_mutex;	/* Protects access to the above napi */
+		mutex_init(&tfile->napi_mutex);
+static bool tun_napi_frags_enabled(const struct tun_struct *tun)
+{
+	return READ_ONCE(tun->flags) & IFF_NAPI_FRAGS;
+}
+
-	 * queues.
+	 * queues unless we are using napi_gro_frags(), which we call in
+	 * process context and not in NAPI context.
+		if (tun_napi_frags_enabled(tun))
+			return;
+
+static struct sk_buff *tun_napi_alloc_frags(struct tun_file *tfile,
+					    size_t len,
+					    const struct iov_iter *it)
+{
+	struct sk_buff *skb;
+	size_t linear;
+	int err;
+	int i;
+
+	if (it->nr_segs > MAX_SKB_FRAGS + 1)
+		return ERR_PTR(-ENOMEM);
+
+	local_bh_disable();
+	skb = napi_get_frags(&tfile->napi);
+	local_bh_enable();
+	if (!skb)
+		return ERR_PTR(-ENOMEM);
+
+	linear = iov_iter_single_seg_count(it);
+	err = __skb_grow(skb, linear);
+	if (err)
+		goto free;
+
+	skb->len = len;
+	skb->data_len = len - linear;
+	skb->truesize += skb->data_len;
+
+	for (i = 1; i < it->nr_segs; i++) {
+		size_t fragsz = it->iov[i].iov_len;
+		unsigned long offset;
+		struct page *page;
+		void *data;
+
... (truncated)
```

### File: `include/uapi/linux/if_tun.h`

**Changed lines:**
```diff
+#define IFF_NAPI_FRAGS	0x0020
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=96aa1b22bd6bb9fccf62f6261f390ed6f3e7967f

### Commit Message
```
[PATCH] tun: correct header offsets in napi frags mode

Tun in IFF_NAPI_FRAGS mode calls napi_gro_frags. Unlike netif_rx and
netif_gro_receive, this expects skb->data to point to the mac layer.

But skb_probe_transport_header, __skb_get_hash_symmetric, and
xdp_do_generic in tun_get_user need skb->data to point to the network
header. Flow dissection also needs skb->protocol set, so
eth_type_trans has to be called.

Ensure the link layer header lies in linear as eth_type_trans pulls
ETH_HLEN. Then take the same code paths for frags as for not frags.
Push the link layer header back just before calling napi_gro_frags.

By pulling up to ETH_HLEN from frag0 into linear, this disables the
frag0 optimization in the special case when IFF_NAPI_FRAGS is used
with zero length iov[0] (and thus empty skb->linear).

Fixes: 90e33d459407 ("tun: enable napi_gro_frags() for TUN/TAP driver")
Signed-off-by: Willem de Bruijn <willemb@google.com>
Acked-by: Petar Penkov <ppenkov@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/tun.c | 14 ++++++++++----
 1 file changed, 10 insertions(+), 4 deletions(-)
```

### File: `drivers/net/tun.c`

**Changed lines:**
```diff
-		if (!frags)
-			skb->protocol = eth_type_trans(skb, tun->dev);
+		if (frags && !pskb_may_pull(skb, ETH_HLEN)) {
+			err = -ENOMEM;
+			goto drop;
+		}
+		skb->protocol = eth_type_trans(skb, tun->dev);
+		u32 headlen;
+
-		u32 headlen = eth_get_headlen(tun->dev, skb->data,
-					      skb_headlen(skb));
+		skb_push(skb, ETH_HLEN);
+		headlen = eth_get_headlen(tun->dev, skb->data,
+					  skb_headlen(skb));
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a94c43323342f1522034d6566c5129a7386a0ab

### Commit Message
```
[PATCH 1/8] KEYS: remove CONFIG_KEYS_COMPAT

KEYS_COMPAT now always takes the value of COMPAT && KEYS.  But the
security/keys/ directory is only compiled if KEYS is enabled, so in
practice KEYS_COMPAT is the same as COMPAT.  Therefore, remove the
unnecessary KEYS_COMPAT and just use COMPAT directly.

(Also remove an outdated comment from compat.c.)

Reviewed-by: James Morris <jamorris@linux.microsoft.com>
Signed-off-by: Eric Biggers <ebiggers@google.com>
Reviewed-by: Jarkko Sakkinen <jarkko.sakkinen@linux.intel.com>
Tested-by: Jarkko Sakkinen <jarkko.sakkinen@linux.intel.com>
Signed-off-by: Jarkko Sakkinen <jarkko.sakkinen@linux.intel.com>
---
 security/keys/Kconfig    | 4 ----
 security/keys/Makefile   | 2 +-
 security/keys/compat.c   | 5 -----
 security/keys/internal.h | 4 ++--
 4 files changed, 3 insertions(+), 12 deletions(-)
```

### File: `security/keys/Kconfig`

**Changed lines:**
```diff
-config KEYS_COMPAT
-	def_bool y
-	depends on COMPAT && KEYS
-
```

### File: `security/keys/Makefile`

**Changed lines:**
```diff
-obj-$(CONFIG_KEYS_COMPAT) += compat.o $(compat-obj-y)
+obj-$(CONFIG_COMPAT) += compat.o $(compat-obj-y)
```

### File: `security/keys/compat.c`

**Changed lines:**
```diff
- *
- * This should only be called if the 64-bit arch uses weird pointers in 32-bit
- * mode or doesn't guarantee that the top 32-bits of the argument registers on
- * taking a 32-bit syscall are zero.  If you can, you should call sys_keyctl()
- * directly.
```

### File: `security/keys/internal.h`

**Changed lines:**
```diff
-#ifdef CONFIG_KEYS_COMPAT
+#ifdef CONFIG_COMPAT
-#ifdef CONFIG_KEYS_COMPAT
+#ifdef CONFIG_COMPAT
```

### File: `crypto/asymmetric_keys/asym_tpm.c`

**Changed lines:**
```diff
+	ret = -ENOMEM;
```

### File: `crypto/asymmetric_keys/public_key.c`

**Changed lines:**
```diff
+	ret = -ENOMEM;
```

### File: `drivers/char/tpm/tpm_tis_core.c`

**Changed lines:**
```diff
-		goto out_err;
+		goto err_start;
-		goto out_err;
+		goto err_start;
-		goto out_err;
+		goto err_start;
+
-	tpm_chip_stop(chip);
-		goto out_err;
+		goto err_probe;
-		goto out_err;
+		goto err_probe;
-		goto out_err;
+		goto err_probe;
-		goto out_err;
+		goto err_probe;
-		goto out_err;
+		goto err_probe;
-			goto out_err;
+			goto err_probe;
-		tpm_chip_start(chip);
-		tpm_chip_stop(chip);
+	tpm_chip_stop(chip);
+
-		goto out_err;
-
-	if (chip->ops->clk_enable != NULL)
-		chip->ops->clk_enable(chip, false);
+		goto err_start;
-out_err:
+
+err_probe:
+	tpm_chip_stop(chip);
+
+err_start:
```

### File: `drivers/char/tpm/tpm.h`

**Changed lines:**
```diff
-void tpm2_flush_context(struct tpm_chip *chip, u32 handle);
```

### File: `drivers/char/tpm/tpm2-cmd.c`

**Changed lines:**
```diff
+EXPORT_SYMBOL_GPL(tpm2_flush_context);
```

### File: `include/linux/tpm.h`

**Changed lines:**
```diff
+void tpm2_flush_context(struct tpm_chip *chip, u32 handle);
```

### File: `security/keys/trusted-keys/trusted_tpm2.c`

**Changed lines:**
```diff
+	tpm2_flush_context(chip, blob_handle);
```

### File: `drivers/char/tpm/tpm-dev-common.c`

**Changed lines:**
```diff
+	ret = tpm_try_get_ops(priv->chip);
+	if (ret) {
+		priv->response_length = ret;
+		goto out;
+	}
+
+out:
+		tpm_put_ops(priv->chip);
```

### File: `tools/testing/selftests/tpm2/test_smoke.sh`

**Changed lines:**
```diff
+python -m unittest -v tpm2_tests.AsyncTest
```

### File: `tools/testing/selftests/tpm2/tpm2.py`

**Changed lines:**
```diff
-from fcntl import ioctl
-
+import fcntl
+import select
+    FLAG_NONBLOCK = 0x04
+        if (self.flags & Client.FLAG_NONBLOCK):
+            flags = fcntl.fcntl(self.tpm, fcntl.F_GETFL)
+            flags |= os.O_NONBLOCK
+            fcntl.fcntl(self.tpm, fcntl.F_SETFL, flags)
+            self.tpm_poll = select.poll()
+
+
+        if (self.flags & Client.FLAG_NONBLOCK):
+            self.tpm_poll.register(self.tpm, select.POLLIN)
+            self.tpm_poll.poll(10000)
+
+        if (self.flags & Client.FLAG_NONBLOCK):
+            self.tpm_poll.unregister(self.tpm)
+
```

### File: `tools/testing/selftests/tpm2/tpm2_tests.py`

**Changed lines:**
```diff
+
+class AsyncTest(unittest.TestCase):
+    def setUp(self):
+        logging.basicConfig(filename='AsyncTest.log', level=logging.DEBUG)
+
+    def test_async(self):
+        log = logging.getLogger(__name__)
+        log.debug(sys._getframe().f_code.co_name)
+
+        async_client = tpm2.Client(tpm2.Client.FLAG_NONBLOCK)
+        log.debug("Calling get_cap in a NON_BLOCKING mode")
+        async_client.get_cap(tpm2.TPM2_CAP_HANDLES, tpm2.HR_LOADED_SESSION)
+        async_client.close()
```

### File: `tools/testing/selftests/tpm2/test_smoke.sh`

**Changed lines:**
```diff
+
+CLEAR_CMD=$(which tpm2_clear)
+if [ -n $CLEAR_CMD ]; then
+	tpm2_clear -T device
+fi
```

### File: `drivers/char/tpm/tpm_ftpm_tee.c`

**Changed lines:**
```diff
- * ftpm_tee_tpm_op_recv - retrieve fTPM response.
+ * ftpm_tee_tpm_op_recv() - retrieve fTPM response.
- * ftpm_tee_tpm_op_send - send TPM commands through the TEE shared memory.
+ * ftpm_tee_tpm_op_send() - send TPM commands through the TEE shared memory.
- * ftpm_tee_probe - initialize the fTPM
+ * ftpm_tee_probe() - initialize the fTPM
- * ftpm_tee_remove - remove the TPM device
+ * ftpm_tee_remove() - remove the TPM device
+/**
+ * ftpm_tee_shutdown() - shutdown the TPM device
+ * @pdev: the platform_device description.
+ */
+static void ftpm_tee_shutdown(struct platform_device *pdev)
+{
+	struct ftpm_tee_private *pvt_data = dev_get_drvdata(&pdev->dev);
+
+	tee_shm_free(pvt_data->shm);
+	tee_client_close_session(pvt_data->ctx, pvt_data->session);
+	tee_client_close_context(pvt_data->ctx);
+}
+
+	.shutdown = ftpm_tee_shutdown,
```
