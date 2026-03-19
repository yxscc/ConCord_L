# Patch Context: MYSQL-GH-d1c7f7aa8ac0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d1c7f7aa8ac0aa4a045686966b803c95d920740a

### Commit Message
```
[PATCH] Bug#29719713 LOCK_ORDER SYSTEM VARIABLES INVISIBLE TO SHOW
 VARIABLES

When building WITH_LOCK_ORDER,
the output of SHOW VARIABLES did not show the following variables:
- lock-order-dependencies
- lock-order-extra-dependencies
- lock-order-output-directory

The root cause is the use of flag NOT_VISIBLE when defining
the variables, which is not justified.

The fix is to remove the NOT_VISIBLE flag in
the system variables definition.

Approved by: Chris Powers <chris.powers@oracle.com>
---
 .../sys_vars/r/lo_dependencies_basic.result   | 23 +++++++++++++
 .../r/lo_extra_dependencies_basic.result      | 23 +++++++++++++
 .../r/lo_output_directory_basic.result        | 23 +++++++++++++
 .../t/lo_dependencies_basic-master.opt        |  2 ++
 .../sys_vars/t/lo_dependencies_basic.test     | 32 +++++++++++++++++++
 .../t/lo_extra_dependencies_basic-master.opt  |  2 ++
 .../t/lo_extra_dependencies_basic.test        | 32 +++++++++++++++++++
 .../t/lo_output_directory_basic-master.opt    |  2 ++
 .../sys_vars/t/lo_output_directory_basic.test | 32 +++++++++++++++++++
 sql/sys_vars.cc                               | 18 +++++------
 10 files changed, 180 insertions(+), 9 deletions(-)
 create mode 100644 mysql-test/suite/sys_vars/r/lo_dependencies_basic.result
 create mode 100644 mysql-test/suite/sys_vars/r/lo_extra_dependencies_basic.result
 create mode 100644 mysql-test/suite/sys_vars/r/lo_output_directory_basic.result
 create mode 100644 mysql-test/suite/sys_vars/t/lo_dependencies_basic-master.opt
 create mode 100644 mysql-test/suite/sys_vars/t/lo_dependencies_basic.test
 create mode 100644 mysql-test/suite/sys_vars/t/lo_extra_dependencies_basic-master.opt
 create mode 100644 mysql-test/suite/sys_vars/t/lo_extra_dependencies_basic.test
 create mode 100644 mysql-test/suite/sys_vars/t/lo_output_directory_basic-master.opt
 create mode 100644 mysql-test/suite/sys_vars/t/lo_output_directory_basic.test
```

### File: `mysql-test/suite/sys_vars/r/lo_dependencies_basic.result`

**Changed lines:**
```diff
+select @@global.lock_order_dependencies;
+@@global.lock_order_dependencies
+/some/path/to/lock_order_dependencies.txt
+select @@session.lock_order_dependencies;
+ERROR HY000: Variable 'lock_order_dependencies' is a GLOBAL variable
+show global variables like 'lock_order_dependencies';
+Variable_name	Value
+lock_order_dependencies	/some/path/to/lock_order_dependencies.txt
+show session variables like 'lock_order_dependencies';
+Variable_name	Value
+lock_order_dependencies	/some/path/to/lock_order_dependencies.txt
+select * from performance_schema.global_variables
+where variable_name='lock_order_dependencies';
+VARIABLE_NAME	VARIABLE_VALUE
+lock_order_dependencies	/some/path/to/lock_order_dependencies.txt
+select * from performance_schema.session_variables
+where variable_name='lock_order_dependencies';
+VARIABLE_NAME	VARIABLE_VALUE
+lock_order_dependencies	/some/path/to/lock_order_dependencies.txt
+set global lock_order_dependencies="foo";
+ERROR HY000: Variable 'lock_order_dependencies' is a read only variable
+set session lock_order_dependencies="foo";
+ERROR HY000: Variable 'lock_order_dependencies' is a read only variable
```

### File: `mysql-test/suite/sys_vars/r/lo_extra_dependencies_basic.result`

**Changed lines:**
```diff
+select @@global.lock_order_extra_dependencies;
+@@global.lock_order_extra_dependencies
+/some/path/to/lock_order_extra_dependencies.txt
+select @@session.lock_order_extra_dependencies;
+ERROR HY000: Variable 'lock_order_extra_dependencies' is a GLOBAL variable
+show global variables like 'lock_order_extra_dependencies';
+Variable_name	Value
+lock_order_extra_dependencies	/some/path/to/lock_order_extra_dependencies.txt
+show session variables like 'lock_order_extra_dependencies';
+Variable_name	Value
+lock_order_extra_dependencies	/some/path/to/lock_order_extra_dependencies.txt
+select * from performance_schema.global_variables
+where variable_name='lock_order_extra_dependencies';
+VARIABLE_NAME	VARIABLE_VALUE
+lock_order_extra_dependencies	/some/path/to/lock_order_extra_dependencies.txt
+select * from performance_schema.session_variables
+where variable_name='lock_order_extra_dependencies';
+VARIABLE_NAME	VARIABLE_VALUE
+lock_order_extra_dependencies	/some/path/to/lock_order_extra_dependencies.txt
+set global lock_order_extra_dependencies="foo";
+ERROR HY000: Variable 'lock_order_extra_dependencies' is a read only variable
+set session lock_order_extra_dependencies="foo";
+ERROR HY000: Variable 'lock_order_extra_dependencies' is a read only variable
```

### File: `mysql-test/suite/sys_vars/r/lo_output_directory_basic.result`

**Changed lines:**
```diff
+select @@global.lock_order_output_directory;
+@@global.lock_order_output_directory
+/some/path/to/lock_order_output_directory
+select @@session.lock_order_output_directory;
+ERROR HY000: Variable 'lock_order_output_directory' is a GLOBAL variable
+show global variables like 'lock_order_output_directory';
+Variable_name	Value
+lock_order_output_directory	/some/path/to/lock_order_output_directory
+show session variables like 'lock_order_output_directory';
+Variable_name	Value
+lock_order_output_directory	/some/path/to/lock_order_output_directory
+select * from performance_schema.global_variables
+where variable_name='lock_order_output_directory';
+VARIABLE_NAME	VARIABLE_VALUE
+lock_order_output_directory	/some/path/to/lock_order_output_directory
+select * from performance_schema.session_variables
+where variable_name='lock_order_output_directory';
+VARIABLE_NAME	VARIABLE_VALUE
+lock_order_output_directory	/some/path/to/lock_order_output_directory
+set global lock_order_output_directory="foo";
+ERROR HY000: Variable 'lock_order_output_directory' is a read only variable
+set session lock_order_output_directory="foo";
+ERROR HY000: Variable 'lock_order_output_directory' is a read only variable
```

### File: `mysql-test/suite/sys_vars/t/lo_dependencies_basic-master.opt`

**Changed lines:**
```diff
+--loose-disable-lock-order
+--loose-lock-order-dependencies="/some/path/to/lock_order_dependencies.txt"
```

### File: `mysql-test/suite/sys_vars/t/lo_dependencies_basic.test`

**Changed lines:**
```diff
+
+--source include/have_lock_order.inc
+
+#
+# Only global
+#
+
+select @@global.lock_order_dependencies;
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+select @@session.lock_order_dependencies;
+
+show global variables like 'lock_order_dependencies';
+
+show session variables like 'lock_order_dependencies';
+
+select * from performance_schema.global_variables
+  where variable_name='lock_order_dependencies';
+
+select * from performance_schema.session_variables
+  where variable_name='lock_order_dependencies';
+
+#
+# Read-only
+#
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+set global lock_order_dependencies="foo";
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+set session lock_order_dependencies="foo";
+
```

### File: `mysql-test/suite/sys_vars/t/lo_extra_dependencies_basic-master.opt`

**Changed lines:**
```diff
+--loose-disable-lock-order
+--loose-lock-order-extra-dependencies="/some/path/to/lock_order_extra_dependencies.txt"
```

### File: `mysql-test/suite/sys_vars/t/lo_extra_dependencies_basic.test`

**Changed lines:**
```diff
+
+--source include/have_lock_order.inc
+
+#
+# Only global
+#
+
+select @@global.lock_order_extra_dependencies;
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+select @@session.lock_order_extra_dependencies;
+
+show global variables like 'lock_order_extra_dependencies';
+
+show session variables like 'lock_order_extra_dependencies';
+
+select * from performance_schema.global_variables
+  where variable_name='lock_order_extra_dependencies';
+
+select * from performance_schema.session_variables
+  where variable_name='lock_order_extra_dependencies';
+
+#
+# Read-only
+#
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+set global lock_order_extra_dependencies="foo";
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+set session lock_order_extra_dependencies="foo";
+
```

### File: `mysql-test/suite/sys_vars/t/lo_output_directory_basic-master.opt`

**Changed lines:**
```diff
+--loose-disable-lock-order
+--loose-lock-order-output-directory="/some/path/to/lock_order_output_directory"
```

### File: `mysql-test/suite/sys_vars/t/lo_output_directory_basic.test`

**Changed lines:**
```diff
+
+--source include/have_lock_order.inc
+
+#
+# Only global
+#
+
+select @@global.lock_order_output_directory;
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+select @@session.lock_order_output_directory;
+
+show global variables like 'lock_order_output_directory';
+
+show session variables like 'lock_order_output_directory';
+
+select * from performance_schema.global_variables
+  where variable_name='lock_order_output_directory';
+
+select * from performance_schema.session_variables
+  where variable_name='lock_order_output_directory';
+
+#
+# Read-only
+#
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+set global lock_order_output_directory="foo";
+
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+set session lock_order_output_directory="foo";
+
```

### File: `sql/sys_vars.cc`

**Changed lines:**
```diff
-static Sys_var_charptr Sys_lo_out_dir(
-    "lock_order_output_directory", "Lock order output directory.",
-    READ_ONLY NOT_VISIBLE GLOBAL_VAR(lo_param.m_out_dir), CMD_LINE(OPT_ARG),
-    IN_FS_CHARSET, DEFAULT(nullptr), LO_TRAILING_PROPERTIES);
+static Sys_var_charptr Sys_lo_out_dir("lock_order_output_directory",
+                                      "Lock order output directory.",
+                                      READ_ONLY GLOBAL_VAR(lo_param.m_out_dir),
+                                      CMD_LINE(OPT_ARG), IN_FS_CHARSET,
+                                      DEFAULT(nullptr), LO_TRAILING_PROPERTIES);
-    READ_ONLY NOT_VISIBLE GLOBAL_VAR(lo_param.m_dependencies_1),
-    CMD_LINE(OPT_ARG), IN_FS_CHARSET, DEFAULT("lock_order_dependencies.txt"),
-    LO_TRAILING_PROPERTIES);
+    READ_ONLY GLOBAL_VAR(lo_param.m_dependencies_1), CMD_LINE(OPT_ARG),
+    IN_FS_CHARSET, DEFAULT(nullptr), LO_TRAILING_PROPERTIES);
-    READ_ONLY NOT_VISIBLE GLOBAL_VAR(lo_param.m_dependencies_2),
-    CMD_LINE(OPT_ARG), IN_FS_CHARSET, DEFAULT(nullptr), LO_TRAILING_PROPERTIES);
+    READ_ONLY GLOBAL_VAR(lo_param.m_dependencies_2), CMD_LINE(OPT_ARG),
+    IN_FS_CHARSET, DEFAULT(nullptr), LO_TRAILING_PROPERTIES);
```
