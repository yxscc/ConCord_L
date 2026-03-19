# Patch Context: SYZBOT-7bbcbe9c9ff0cd49

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2ca359f4f8b954b3a9d15a89f22a8b7283e7669f

### Commit Message
```
[PATCH] Revert "USB: rio500: simplify locking"

This reverts commit d710734b06770814de2bfa2819420fb5df7f3a81.
This simplification causes a deadlock.

Reported-by: syzbot+7bbcbe9c9ff0cd49592a@syzkaller.appspotmail.com
Fixes: d710734b0677 ("USB: rio500: simplify locking")
Cc: stable <stable@vger.kernel.org>
Signed-off-by: Oliver Neukum <oneukum@suse.com>
Link: https://lore.kernel.org/r/20190808092854.23519-1-oneukum@suse.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/misc/rio500.c | 43 ++++++++++++++++++++++++---------------
 1 file changed, 27 insertions(+), 16 deletions(-)
```

### File: `drivers/usb/misc/rio500.c`

**Changed lines:**
```diff
+	struct mutex lock;          /* general race avoidance */
+	mutex_lock(&(rio->lock));
+		mutex_unlock(&(rio->lock));
+	mutex_unlock(&(rio->lock));
+	mutex_lock(&(rio->lock));
+	mutex_unlock(&(rio->lock));
-	mutex_lock(&rio500_mutex);
+	mutex_lock(&(rio->lock));
-	mutex_unlock(&rio500_mutex);
+	mutex_unlock(&(rio->lock));
-	intr = mutex_lock_interruptible(&rio500_mutex);
+	intr = mutex_lock_interruptible(&(rio->lock));
-		mutex_unlock(&rio500_mutex);
+		mutex_unlock(&(rio->lock));
-				mutex_unlock(&rio500_mutex);
+				mutex_unlock(&(rio->lock));
-	mutex_unlock(&rio500_mutex);
+	mutex_unlock(&(rio->lock));
-	mutex_unlock(&rio500_mutex);
+	mutex_unlock(&(rio->lock));
-	intr = mutex_lock_interruptible(&rio500_mutex);
+	intr = mutex_lock_interruptible(&(rio->lock));
-		mutex_unlock(&rio500_mutex);
+		mutex_unlock(&(rio->lock));
-			mutex_unlock(&rio500_mutex);
+			mutex_unlock(&(rio->lock));
-			mutex_unlock(&rio500_mutex);
+			mutex_unlock(&(rio->lock));
-				mutex_unlock(&rio500_mutex);
+				mutex_unlock(&(rio->lock));
-			mutex_unlock(&rio500_mutex);
+			mutex_unlock(&(rio->lock));
-			mutex_unlock(&rio500_mutex);
+			mutex_unlock(&(rio->lock));
-				mutex_unlock(&rio500_mutex);
+				mutex_unlock(&(rio->lock));
-	mutex_unlock(&rio500_mutex);
+	mutex_unlock(&(rio->lock));
+	mutex_init(&(rio->lock));
+
+		mutex_lock(&(rio->lock));
+			mutex_unlock(&(rio->lock));
+		mutex_unlock(&(rio->lock));
```
