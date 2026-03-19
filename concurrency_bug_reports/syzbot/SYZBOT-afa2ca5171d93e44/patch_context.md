# Patch Context: SYZBOT-afa2ca5171d93e44

## Section 1
- **Source**: https://github.com/riteshharjani/linux/commit/948c2fed518ae739db6a8f7f83f1d58b504f87d0

### Commit Message
```
[PATCH] jbd2: Fix use-after-free of transaction_t race

jbd2_journal_wait_updates() is called with j_state_lock held. But if
there is a commit in progress, then this transaction might get committed
and freed via jbd2_journal_commit_transaction() ->
jbd2_journal_free_transaction(), when we release j_state_lock.
So check for journal->j_running_transaction everytime we release and
acquire j_state_lock to avoid use-after-free issue.

Fixes: 4f98186848707f53 ("jbd2: refactor wait logic for transaction updates into a common function")
Reported-and-tested-by: syzbot+afa2ca5171d93e44b348@syzkaller.appspotmail.com
Signed-off-by: Ritesh Harjani <riteshh@linux.ibm.com>
---
 fs/jbd2/transaction.c | 41 +++++++++++++++++++++++++----------------
 1 file changed, 25 insertions(+), 16 deletions(-)
```

### File: `fs/jbd2/transaction.c`

**Changed lines:**
```diff
-	transaction_t *commit_transaction = journal->j_running_transaction;
+	DEFINE_WAIT(wait);
-	if (!commit_transaction)
-		return;
+	while (1) {
+		/*
+		 * Note that the running transaction can get freed under us if
+		 * this transaction is getting committed in
+		 * jbd2_journal_commit_transaction() ->
+		 * jbd2_journal_free_transaction(). This can only happen when we
+		 * release j_state_lock -> schedule() -> acquire j_state_lock.
+		 * Hence we should everytime retrieve new j_running_transaction
+		 * value (after j_state_lock release acquire cycle), else it may
+		 * lead to use-after-free of old freed transaction.
+		 */
+		transaction_t *transaction = journal->j_running_transaction;
-	spin_lock(&commit_transaction->t_handle_lock);
-	while (atomic_read(&commit_transaction->t_updates)) {
-		DEFINE_WAIT(wait);
+		if (!transaction)
+			break;
+		spin_lock(&transaction->t_handle_lock);
-					TASK_UNINTERRUPTIBLE);
-		if (atomic_read(&commit_transaction->t_updates)) {
-			spin_unlock(&commit_transaction->t_handle_lock);
-			write_unlock(&journal->j_state_lock);
-			schedule();
-			write_lock(&journal->j_state_lock);
-			spin_lock(&commit_transaction->t_handle_lock);
+				TASK_UNINTERRUPTIBLE);
+		if (!atomic_read(&transaction->t_updates)) {
+			spin_unlock(&transaction->t_handle_lock);
+			finish_wait(&journal->j_wait_updates, &wait);
+			break;
+		spin_unlock(&transaction->t_handle_lock);
+		write_unlock(&journal->j_state_lock);
+		schedule();
+		write_lock(&journal->j_state_lock);
-	spin_unlock(&commit_transaction->t_handle_lock);
-	DEFINE_WAIT(wait);
-
```

## Section 2
- **Source**: https://github.com/riteshharjani/linux/commit/54ccc072c6da60d65d57c86b28376ca960afc4f6

### Commit Message
```
[PATCH] jbd2: Remove CONFIG_JBD2_DEBUG to update t_max_wait

CONFIG_JBD2_DEBUG and jbd2_journal_enable_debug knobs were added in
update_t_max_wait(), since earlier it used to take a spinlock for updating
t_max_wait, which could cause a bottleneck while starting a txn
(start_this_handle()).
Since in previous patch, we have killed t_handle_lock completely, we
could get rid of this debug config and knob to let t_max_wait be updated
by default again.

Signed-off-by: Ritesh Harjani <riteshh@linux.ibm.com>
Reviewed-by: Jan Kara <jack@suse.cz>
---
 fs/jbd2/transaction.c | 7 +++----
 1 file changed, 3 insertions(+), 4 deletions(-)
```

### File: `fs/jbd2/transaction.c`

**Changed lines:**
```diff
+ * With this t_max_wait can be updated w/o enabling jbd2_journal_enable_debug.
-#ifdef CONFIG_JBD2_DEBUG
-	if (jbd2_journal_enable_debug &&
-	    time_after(transaction->t_start, ts)) {
+
+	if (time_after(transaction->t_start, ts)) {
-#endif
```

## Section 3
- **Source**: https://github.com/riteshharjani/linux/commit/3ca14294b33a2191adf92e26b0154c4884eebb82

### Commit Message
```
[PATCH] jbd2: Remove CONFIG_JBD2_DEBUG to update t_max_wait

CONFIG_JBD2_DEBUG and jbd2_journal_enable_debug knobs were added in
update_t_max_wait(), since earlier it used to take a spinlock for updating
t_max_wait, which could cause a bottleneck while starting a txn
(start_this_handle()).
Since in previous patch, we have killed t_handle_lock completely, we
could get rid of this debug config and knob to let t_max_wait be updated
by default again.

Signed-off-by: Ritesh Harjani <riteshh@linux.ibm.com>
Reviewed-by: Jan Kara <jack@suse.cz>
---
 fs/jbd2/transaction.c | 7 +++----
 1 file changed, 3 insertions(+), 4 deletions(-)
```

### File: `fs/jbd2/transaction.c`

**Changed lines:**
```diff
+ * With this t_max_wait can be updated w/o enabling jbd2_journal_enable_debug.
-#ifdef CONFIG_JBD2_DEBUG
-	if (jbd2_journal_enable_debug &&
-	    time_after(transaction->t_start, ts)) {
+
+	if (time_after(transaction->t_start, ts)) {
-#endif
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/commit/?id=6690986da1e21f3bebe1aaa54a70c636f40343b5

### Commit Message
```
[PATCH] usb: clean up after dropping driver registration log spam

Drop another couple of pointless pr_info() calls, and drop a number of
instances of hcd_name variables that are no longer referenced now that
they are no longer printed to the log at driver registration time.

Fixes: 10174220f55a ("usb: reduce kernel log spam on driver registration")
Signed-off-by: Ard Biesheuvel <ardb@kernel.org>
Link: https://lore.kernel.org/r/20220905111740.352348-1-ardb@kernel.org
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/host/ehci-atmel.c    | 2 --
 drivers/usb/host/ehci-exynos.c   | 1 -
 drivers/usb/host/ehci-npcm7xx.c  | 1 -
 drivers/usb/host/ehci-orion.c    | 2 --
 drivers/usb/host/ehci-platform.c | 2 --
 drivers/usb/host/ehci-spear.c    | 2 --
 drivers/usb/host/ehci-st.c       | 2 --
 drivers/usb/host/ohci-at91.c     | 2 --
 drivers/usb/host/ohci-exynos.c   | 1 -
 drivers/usb/host/ohci-platform.c | 2 --
 drivers/usb/host/ohci-pxa27x.c   | 2 --
 drivers/usb/host/ohci-s3c2410.c  | 2 --
 drivers/usb/host/ohci-spear.c    | 1 -
 drivers/usb/host/ohci-st.c       | 2 --
 drivers/usb/host/u132-hcd.c      | 1 -
 drivers/usb/host/uhci-hcd.c      | 2 --
 16 files changed, 27 deletions(-)
```

### File: `drivers/usb/host/ehci-atmel.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ehci-atmel";
-
```

### File: `drivers/usb/host/ehci-exynos.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ehci-exynos";
```

### File: `drivers/usb/host/ehci-npcm7xx.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "npcm7xx-ehci";
```

### File: `drivers/usb/host/ehci-orion.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ehci-orion";
-
```

### File: `drivers/usb/host/ehci-platform.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ehci-platform";
-
```

### File: `drivers/usb/host/ehci-spear.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "SPEAr-ehci";
-
```

### File: `drivers/usb/host/ehci-st.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ehci-st";
-
```

### File: `drivers/usb/host/ohci-at91.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ohci-atmel";
-
```

### File: `drivers/usb/host/ohci-exynos.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ohci-exynos";
```

### File: `drivers/usb/host/ohci-platform.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ohci-platform";
-
```

### File: `drivers/usb/host/ohci-pxa27x.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ohci-pxa27x";
-
```

### File: `drivers/usb/host/ohci-s3c2410.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ohci-s3c2410";
-
```

### File: `drivers/usb/host/ohci-spear.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "SPEAr-ohci";
```

### File: `drivers/usb/host/ohci-st.c`

**Changed lines:**
```diff
-static const char hcd_name[] = "ohci-st";
-
```

### File: `drivers/usb/host/u132-hcd.c`

**Changed lines:**
```diff
-	printk(KERN_INFO "driver %s\n", hcd_name);
```

### File: `drivers/usb/host/uhci-hcd.c`

**Changed lines:**
```diff
-	printk(KERN_INFO "uhci_hcd: " DRIVER_DESC "%s\n",
-			ignore_oc ? ", overcurrent ignored" : "");
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cc16eecae687912238ee6efbff71ad31e2bc414e

### Commit Message
```
[PATCH] jbd2: fix use-after-free of transaction_t race

jbd2_journal_wait_updates() is called with j_state_lock held. But if
there is a commit in progress, then this transaction might get committed
and freed via jbd2_journal_commit_transaction() ->
jbd2_journal_free_transaction(), when we release j_state_lock.
So check for journal->j_running_transaction everytime we release and
acquire j_state_lock to avoid use-after-free issue.

Link: https://lore.kernel.org/r/948c2fed518ae739db6a8f7f83f1d58b504f87d0.1644497105.git.ritesh.list@gmail.com
Fixes: 4f98186848707f53 ("jbd2: refactor wait logic for transaction updates into a common function")
Cc: stable@kernel.org
Reported-and-tested-by: syzbot+afa2ca5171d93e44b348@syzkaller.appspotmail.com
Reviewed-by: Jan Kara <jack@suse.cz>
Signed-off-by: Ritesh Harjani <riteshh@linux.ibm.com>
Signed-off-by: Theodore Ts'o <tytso@mit.edu>
---
 fs/jbd2/transaction.c | 41 +++++++++++++++++++++++++----------------
 1 file changed, 25 insertions(+), 16 deletions(-)
```

### File: `fs/jbd2/transaction.c`

**Changed lines:**
```diff
-	transaction_t *commit_transaction = journal->j_running_transaction;
+	DEFINE_WAIT(wait);
-	if (!commit_transaction)
-		return;
+	while (1) {
+		/*
+		 * Note that the running transaction can get freed under us if
+		 * this transaction is getting committed in
+		 * jbd2_journal_commit_transaction() ->
+		 * jbd2_journal_free_transaction(). This can only happen when we
+		 * release j_state_lock -> schedule() -> acquire j_state_lock.
+		 * Hence we should everytime retrieve new j_running_transaction
+		 * value (after j_state_lock release acquire cycle), else it may
+		 * lead to use-after-free of old freed transaction.
+		 */
+		transaction_t *transaction = journal->j_running_transaction;
-	spin_lock(&commit_transaction->t_handle_lock);
-	while (atomic_read(&commit_transaction->t_updates)) {
-		DEFINE_WAIT(wait);
+		if (!transaction)
+			break;
+		spin_lock(&transaction->t_handle_lock);
-					TASK_UNINTERRUPTIBLE);
-		if (atomic_read(&commit_transaction->t_updates)) {
-			spin_unlock(&commit_transaction->t_handle_lock);
-			write_unlock(&journal->j_state_lock);
-			schedule();
-			write_lock(&journal->j_state_lock);
-			spin_lock(&commit_transaction->t_handle_lock);
+				TASK_UNINTERRUPTIBLE);
+		if (!atomic_read(&transaction->t_updates)) {
+			spin_unlock(&transaction->t_handle_lock);
+			finish_wait(&journal->j_wait_updates, &wait);
+			break;
+		spin_unlock(&transaction->t_handle_lock);
+		write_unlock(&journal->j_state_lock);
+		schedule();
+		write_lock(&journal->j_state_lock);
-	spin_unlock(&commit_transaction->t_handle_lock);
-	DEFINE_WAIT(wait);
-
```
