# Patch Context: MYSQL-GH-3df548d50760

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3df548d50760ebe364b02cfe1d9506811640fbcc

### Commit Message
```
[PATCH] Bug#33944595 BUILD BREAK WHEN USING WITH_LOCK_ORDER

Additional fix, specific to mysql-trunk.

Approved by: Chris Powers <chris.powers@oracle.com>
---
 sql/sql_insert.cc | 1 +
 1 file changed, 1 insertion(+)
```

### File: `sql/sql_insert.cc`

**Changed lines:**
```diff
+#include "mysql/psi/mysql_table.h"  // IWYU pragma: keep
```
