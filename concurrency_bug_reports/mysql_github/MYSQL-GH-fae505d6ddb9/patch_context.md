# Patch Context: MYSQL-GH-fae505d6ddb9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/fae505d6ddb9e99376255bee04fd06b83381b475

### Commit Message
```
[PATCH] Bug#38381207 Data race in log_line_submit

ThreadSanitizer shows that there is a data race when multiple threads
read/write 'previous_microtime'. Convert it from a unsigned long long,
to atomic<unsigned long long>.

Change-Id: I01c0ec18308a296fda934da0dcba26144832c67a
---
 sql/server_component/log_builtins.cc | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
```

### File: `sql/server_component/log_builtins.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-  static ulonglong previous_microtime = 0;
+  static std::atomic_uint64_t previous_microtime = 0;
```
