# Patch Context: MYSQL-GH-d2742f14acb5

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d2742f14acb582566942cef1b77f60ef7650ae56

### Commit Message
```
[PATCH] BUG#34380370 truncate table not free mutex in some case

release mutex on all return paths in truncate_t::truncate

Change-Id: I5aeee262503db191ced7773d2456bd32d7007c53
---
 storage/innobase/fil/fil0fil.cc | 1 +
 1 file changed, 1 insertion(+)
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
+			mutex_exit(&fil_system->mutex);
```
