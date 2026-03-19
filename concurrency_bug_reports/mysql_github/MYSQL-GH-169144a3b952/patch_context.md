# Patch Context: MYSQL-GH-169144a3b952

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/169144a3b952dbd03344b5ff4f2270575e8ac0d2

### Commit Message
```
[PATCH] - WL#6915:   - improved trx rseg assignment logic ensuring
 atomicity.

---
 storage/innobase/trx/trx0trx.cc | 72 ++++++++++++++++++++++++---------
 1 file changed, 52 insertions(+), 20 deletions(-)
```

### File: `storage/innobase/trx/trx0trx.cc`

**Changed lines:**
```diff
+	ulint		curr_redo_rseg_slot = 0;
+
+	curr_redo_rseg_slot = redo_rseg_slot++;
+	curr_redo_rseg_slot = curr_redo_rseg_slot % max_undo_logs;
+
+	/* Skip slots alloted to non-redo also ensure even distribution
+	in selecting next redo slots.
+	For example: If we don't do even distribution then for
+	any value of curr_redo_rseg_slot between 1 - 32 ... 33rd slots
+	will be alloted creating skewed distribution. */
+	if (trx_sys_is_noredo_rseg_slot(curr_redo_rseg_slot)) {
+		if (max_undo_logs > srv_tmp_undo_logs) {
+			curr_redo_rseg_slot %=
+					(max_undo_logs - srv_tmp_undo_logs);
+
+			if (trx_sys_is_noredo_rseg_slot(curr_redo_rseg_slot)) {
+				curr_redo_rseg_slot += srv_tmp_undo_logs;
+			}
+		} else {
+			curr_redo_rseg_slot = 0;
+		}
+	}
-		rseg = trx_sys->rseg_array[redo_rseg_slot];
+		rseg = trx_sys->rseg_array[curr_redo_rseg_slot];
-		redo_rseg_slot = (redo_rseg_slot + 1) % max_undo_logs;
+		curr_redo_rseg_slot = (curr_redo_rseg_slot + 1) % max_undo_logs;
-		while (trx_sys_is_noredo_rseg_slot(redo_rseg_slot)) {
-			redo_rseg_slot =
-				(redo_rseg_slot + 1) % max_undo_logs;
+		while (trx_sys_is_noredo_rseg_slot(curr_redo_rseg_slot)) {
+			curr_redo_rseg_slot =
+				(curr_redo_rseg_slot + 1) % max_undo_logs;
-			   && trx_sys->rseg_array[redo_rseg_slot]
+			   && trx_sys->rseg_array[curr_redo_rseg_slot]
-			   && trx_sys->rseg_array[redo_rseg_slot]->space
+			   && trx_sys->rseg_array[curr_redo_rseg_slot]->space
+	ut_ad(!trx_sys_is_noredo_rseg_slot(rseg->id));
+	ulint		curr_noredo_rseg_slot = 0;
+
+	curr_noredo_rseg_slot = noredo_rseg_slot++;
+	curr_noredo_rseg_slot = curr_noredo_rseg_slot % max_undo_logs;
+	while (!trx_sys_is_noredo_rseg_slot(curr_noredo_rseg_slot)) {
+		curr_noredo_rseg_slot =
+			(curr_noredo_rseg_slot + 1) % max_undo_logs;
+	}
-		rseg = trx_sys->rseg_array[noredo_rseg_slot];
+		rseg = trx_sys->rseg_array[curr_noredo_rseg_slot];
-		noredo_rseg_slot = (noredo_rseg_slot + 1) % max_undo_logs;
+		curr_noredo_rseg_slot =
+			(curr_noredo_rseg_slot + 1) % max_undo_logs;
... (truncated)
```
