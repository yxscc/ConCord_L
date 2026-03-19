# Patch Context: MYSQL-GH-b87011a00da4

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b87011a00da4401d923dac9d1c0c6af6a4056af7

### Commit Message
```
[PATCH] Bug#35793818 SEGFAULT in NDB_SCHEMA_OBJECT::release

Problem

Seems like there are some rare double-frees of
ndb_schema_object instances.

Suspect concurrent calls to release() and get()
where :
 - release() decrements object's use count to zero
   ...
 - get() finds object
   ...
 - release() deletes the object
 ...
 - crash on second release / later access

Solution

Design invariant seems to be that use count
for an object in the collection should always
be >= 1.  This is its value on construction.

Problem is that concurrent users can get() an
object in the process of being removed.

This part of the lifecycle should be protected
by the collection lock so that only stable states
are visible externally.

Changes
 - Add increment_use_count() precondition that
   use_count > 0
 - Collection lock extended to cover all of
   release() call
   - (decrement use count to 0, remove from collection, delete)
   - Should be safe as
     - get() already has this lock ordering (collection, object)
 - Fix type decremement -> decrement

Change-Id: I4165474b8eced1e55f4da3f46742ef7ecd25c756
---
 storage/ndb/plugin/ndb_schema_object.cc | 11 +++++------
 storage/ndb/plugin/ndb_schema_object.h  |  2 +-
 2 files changed, 6 insertions(+), 7 deletions(-)
```

### File: `storage/ndb/plugin/ndb_schema_object.cc`

**Changed lines:**
```diff
-uint NDB_SCHEMA_OBJECT::decremement_use_count() const {
+uint NDB_SCHEMA_OBJECT::decrement_use_count() const {
+  ndbcluster::ndbrequire(state.m_use_count > 0);
-  const uint use_count = schema_object->increment_use_count();
-  // Should already have been used before calling this function
-  ndbcluster::ndbrequire(use_count > 1);
+  (void)schema_object->increment_use_count();
-  const uint use_count = ndb_schema_object->decremement_use_count();
+  std::lock_guard<std::mutex> lock_hash(active_schema_clients.m_lock);
+  const uint use_count = ndb_schema_object->decrement_use_count();
-  std::lock_guard<std::mutex> lock_hash(active_schema_clients.m_lock);
```

### File: `storage/ndb/plugin/ndb_schema_object.h`

**Changed lines:**
```diff
-  uint decremement_use_count() const;
+  uint decrement_use_count() const;
```
