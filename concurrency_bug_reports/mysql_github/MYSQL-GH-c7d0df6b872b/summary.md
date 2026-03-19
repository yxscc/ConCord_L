# MYSQL-GH-c7d0df6b872b - MySQL GitHub Commit

## Title
Bug#32912868: dict_table_x_lock_indexes() can cause deadlock with concurrent purge operations

- **SHA**: `c7d0df6b872b60b7f0a67f69ecdc85c188792f7a`
- **Author**: Yasufumi Kinoshita
- **Date**: 2022-06-30T19:22:15.000+09:00
- **Bug ID**: 32912868
- **Search Query**: concurrent access

## Commit Message
```
Bug#32912868: dict_table_x_lock_indexes() can cause deadlock with concurrent purge operations

Confirmed carefully also other possibility with index latch order and implicit latch order.
This bug has the both 2 aspects.

[A] Indexes latch order in same table is [secondary --> primary]
 We should be along with description in sync0type.h.
 The current dict_table_x_lock_indexes() violates the order.
 Better to be fixed.

[B] Even if dict_table_x_lock_indexes() is atomic operation,
 still might cause deadlock with
 "[secondary index page]-->[primary index latch]-->[primary index page]"
 operation. (if dict_table_x_lock_indexes() caller will access to [secondary index page].)
 That seems to be allowed order, and included to purge and rollback paths.
 So, dict_table_x_lock_indexes() should exclude other threads' concurrent accesses.
 - User threads: already excluded by mysqld MDL
 - Purge: ## needs to stop during getting latch ##
 - Rollback after recovery: ## needed to be ended already ##

Fixing [B] is enough to fix this bug.
But also [A] is better to be fixed for future fail-tolerance.

(for 5.7 only)
"TRUNCATE TABLE" path also calls dict_table_x_lock_indexes(), and fixed.

Change-Id: I0673af125aef2f4cc14d8b86a3816c71c5becc8a
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c7d0df6b872b60b7f0a67f69ecdc85c188792f7a
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32912868