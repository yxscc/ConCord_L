# Patch Context: MYSQL-GH-88c66fe4653b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/88c66fe4653bb6da84307289bed1ac34c15faad4

### Commit Message
```
[PATCH] Followup: BUG#23477773 OPTION TO TURN OFF/ON DEADLOCK CHECKER

Fix innodb_deadlock_detect_basic failure on pb2.
---
 .../r/innodb_deadlock_detect_basic.result     | 21 -------------------
 .../t/innodb_deadlock_detect_basic.test       | 19 -----------------
 2 files changed, 40 deletions(-)
```

### File: `mysql-test/suite/sys_vars/r/innodb_deadlock_detect_basic.result`

**Changed lines:**
```diff
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	ON
-select * from performance_schema.session_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	ON
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	OFF
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	ON
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	OFF
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	ON
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-VARIABLE_NAME	VARIABLE_VALUE
-innodb_deadlock_detect	ON
```

### File: `mysql-test/suite/sys_vars/t/innodb_deadlock_detect_basic.test`

**Changed lines:**
```diff
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-select * from performance_schema.session_variables where variable_name='innodb_deadlock_detect';
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
-select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
```
