# Patch Context: MYSQL-GH-eb6c9064e7e4

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/eb6c9064e7e4137f24c79d06e3cae86b0e843cb1

### Commit Message
```
[PATCH] Bug#36568964 Test concurrent_grants fails

The destructor for NDB_SCHEMA_OBJECT makes several assertions about
the state of the schema object. However, the state is protected by
a mutex, and the destructor does not acquire this mutex before testing
the state. This could explain the rare intermittent failure seen in
this bug report.

Acquire the mutex in the destructor.

Change-Id: I4b8568f491244854b2295535308d680cd931a98c
---
 storage/ndb/plugin/ndb_schema_object.cc | 2 ++
 storage/ndb/plugin/ndb_schema_object.h  | 2 ++
 2 files changed, 4 insertions(+)
```

### File: `storage/ndb/plugin/ndb_schema_object.cc`

**Changed lines:**
```diff
+  assert(state.dbug_lock());
+  assert(state.dbug_unlock());
```

### File: `storage/ndb/plugin/ndb_schema_object.h`

**Changed lines:**
```diff
+    bool dbug_lock() { return m_lock.try_lock(); }
+    bool dbug_unlock() { return m_lock.unlock(), true; }
```
