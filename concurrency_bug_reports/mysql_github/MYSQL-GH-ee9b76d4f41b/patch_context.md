# Patch Context: MYSQL-GH-ee9b76d4f41b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/ee9b76d4f41b54b7a3c71afef6150597a3f84c6f

### Commit Message
```
[PATCH] - WL#6915: fixed a problem of atomicity in assigning rseg

---
 storage/innobase/trx/trx0trx.cc | 14 ++++++++------
 1 file changed, 8 insertions(+), 6 deletions(-)
```

### File: `storage/innobase/trx/trx0trx.cc`

**Changed lines:**
```diff
+	ut_ad(mutex_own(&trx_sys->mutex));
+
+	mutex_enter(&trx_sys->mutex);
+
-		mutex_enter(&trx_sys->mutex);
-
-
-		mutex_exit(&trx_sys->mutex);
+
+	mutex_exit(&trx_sys->mutex);
+		mutex_enter(&trx_sys->mutex);
+
-		mutex_enter(&trx_sys->mutex);
-
```
