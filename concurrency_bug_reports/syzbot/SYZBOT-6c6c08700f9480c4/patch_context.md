# Patch Context: SYZBOT-6c6c08700f9480c4

## Section 1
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

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0e735a4c6137262bcefe45bb52fde7b1f5fc6c4d

### Commit Message
```
[PATCH] wifi: rtw88: always wait for both firmware loading attempts

In 'rtw_wait_firmware_completion()', always wait for both (regular and
wowlan) firmware loading attempts. Otherwise if 'rtw_usb_intf_init()'
has failed in 'rtw_usb_probe()', 'rtw_usb_disconnect()' may issue
'ieee80211_free_hw()' when one of 'rtw_load_firmware_cb()' (usually
the wowlan one) is still in progress, causing UAF detected by KASAN.

Fixes: c8e5695eae99 ("rtw88: load wowlan firmware if wowlan is supported")
Reported-by: syzbot+6c6c08700f9480c41fe3@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=6c6c08700f9480c41fe3
Signed-off-by: Dmitry Antipov <dmantipov@yandex.ru>
Signed-off-by: Ping-Ke Shih <pkshih@realtek.com>
Link: https://patch.msgid.link/20240726114657.25396-1-dmantipov@yandex.ru
---
 drivers/net/wireless/realtek/rtw88/main.c | 7 ++++---
 1 file changed, 4 insertions(+), 3 deletions(-)
```

### File: `drivers/net/wireless/realtek/rtw88/main.c`

**Changed lines:**
```diff
+	int ret = 0;
-		return -EINVAL;
+		ret = -EINVAL;
-			return -EINVAL;
+			ret = -EINVAL;
-	return 0;
+	return ret;
```
