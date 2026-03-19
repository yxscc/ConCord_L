# Patch Context: MYSQL-GH-7258730a8f59

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7258730a8f59460bbb77bf6e624967bf7778c7ff

### Commit Message
```
[PATCH] Bug#30192373 MYSQLD CRASH IN BINLOG SETUP DUE TO LCTN IN MAC

Post push fix to handle a corner case where a table in a
database with an upper case name is created in NDB Dictionary
and picked up for automatic synchronization

Change-Id: Iefc70fda03c04a52aa5e54b422610941d28b2dc7
---
 storage/ndb/plugin/ndb_metadata_sync.cc | 6 ++++--
 1 file changed, 4 insertions(+), 2 deletions(-)
```

### File: `storage/ndb/plugin/ndb_metadata_sync.cc`

**Changed lines:**
```diff
+#include "storage/ndb/plugin/ndb_dd.h"                // ndb_dd_fs_name_case
+  const std::string dd_schema_name = ndb_dd_fs_name_case(schema_name.c_str());
-  if (!dd_client.mdl_lock_schema_exclusive(schema_name.c_str(), true)) {
+  if (!dd_client.mdl_lock_schema_exclusive(dd_schema_name.c_str(), true)) {
-  if (!dd_client.schema_exists(schema_name.c_str(), &exists_in_DD)) {
+  if (!dd_client.schema_exists(dd_schema_name.c_str(), &exists_in_DD)) {
```
