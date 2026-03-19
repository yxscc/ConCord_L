# Patch Context: MYSQL-GH-4404fae248f4

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/4404fae248f434d14483cf62eae7aa3c5625b81f

### Commit Message
```
[PATCH] BUG#29719701 LOCK_ORDER INITIALIZATION PROBLEMS

This fix is a general cleanup on server startup,
which improves error handling and error messages
when the LOCK_ORDER tool fails to start properly.

In general:

Errors related to initialization now use the expected error format,
(2019-05-03T13:27:11.912986Z 0 [ERROR] [MY-013453] [Server] ...),
as opposed to just the raw text.

In particular:

1)

The --lock-order-output-directory is optional.
When no directory is provided, the tool should
look for files in the current directory.

Previously, the tool looked for a broken "(null)/" directory.

2)

When the tool fails to write to the log file,
it now fails with a clean error in the server log:

2019-05-03T13:14:25.544798Z 0 [ERROR] [MY-013450]
  [Server] LOCK_ORDER: Failed to write to file </abc/lock_order-1556889265-22749.log>.
2019-05-03T13:14:25.544842Z 0 [Warning] [MY-013427]
  [Server] Lock order disabled (reason: init failed).

Previously, initialization would continue.

3)

When the tool fails to open a dependency file,
given with --lock-order-dependencies or --lock-order-extra-dependencies,
it now fails with a clean error in the server log:

2019-05-03T13:22:00.376503Z 0 [ERROR] [MY-013451]
  [Server] LOCK_ORDER: Failed to read from file </no/such/file.txt>.
2019-05-03T13:22:00.376542Z 0 [Warning] [MY-013427]
  [Server] Lock order disabled (reason: init failed).

Previously, the tool would ignore the file and continue.

Note that using no dependencies at all is legal,
an empty dependency graph is used in this case.

4)

When parsing the content of a lock order dependency file
leads to a syntax error,
an error message is now printed in the logs.

For example with the following input:
  cat /tmp/broken.txt
  ARC FROM "here" TO "there"
  # Syntax error
  NODE "This" is garbage.
  ARC FROM "earth" TO "moon"

The server log contains:
2019-05-03T14:24:58.370568Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:13) - (3:14) : Unrecognized character: i
20
```

### File: `share/errmsg-utf8.txt`

**Changed lines:**
```diff
+ER_LOCK_ORDER_FAILED_WRITE_FILE
+  eng "LOCK_ORDER: Failed to write to file <%s>."
+
+ER_LOCK_ORDER_FAILED_READ_FILE
+  eng "LOCK_ORDER: Failed to read from file <%s>."
+
+ER_LOCK_ORDER_MESSAGE
+  eng "LOCK_ORDER message: %s"
+
+ER_LOCK_ORDER_DEPENDENCIES_SYNTAX
+  eng "Lock order dependencies file <%s> (%d:%d) - (%d:%d) : %s"
+
+ER_LOCK_ORDER_SCANNER_SYNTAX
+  eng "Lock order scanner: (%d:%d) - (%d:%d) : %s"
+
```

### File: `sql/debug_lo_parser.yy`

**Changed lines:**
```diff
+#include "mysql/components/services/log_builtins.h"
+#include "mysqld_error.h"
-  fprintf(stderr,
-    "Lock order dependencies file <%s> (%d:%d) - (%d:%d) : %s\n",
+  /* message format = "Lock order dependencies file <%s> (%d:%d) - (%d:%d) : %s" */
+  LogErr(ERROR_LEVEL, ER_LOCK_ORDER_DEPENDENCIES_SYNTAX,
```

### File: `sql/debug_lo_scanner.ll`

**Changed lines:**
```diff
+#include "mysql/components/services/log_builtins.h"
+#include "mysqld_error.h"
-. { printf( "Lock Order scanner: Unrecognized character: %s\n", yytext );
+. {
+  char msg[256];
+  snprintf(msg, sizeof(msg), "Unrecognized character: %s", yytext);
+  /* message format = "Lock order scanner: (%d:%d) - (%d:%d) : %s" */
+  LogErr(ERROR_LEVEL, ER_LOCK_ORDER_SCANNER_SYNTAX,
+    yylloc_param->first_line,
+    yylloc_param->first_column,
+    yylloc_param->last_line,
+    yylloc_param->last_column,
+    msg);
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
+#include "mysqld_error.h"
+#include "mysql/components/services/log_builtins.h"
+
-  print_file(stderr, "LOCK ORDER message: %s\n", why);
+  LogErr(ERROR_LEVEL, ER_LOCK_ORDER_MESSAGE, why);
-void LO_load_graph(LO_graph *g);
+int LO_load_graph(LO_graph *g);
+  int rc;
-  safe_snprintf(filename, sizeof(filename), "%s/lock_order-%ju-%d.log",
-                param->m_out_dir, (uintmax_t)now, getpid());
+  if (param->m_out_dir != nullptr) {
+    safe_snprintf(filename, sizeof(filename), "%s/lock_order-%ju-%d.log",
+                  param->m_out_dir, (uintmax_t)now, getpid());
+  } else {
+    safe_snprintf(filename, sizeof(filename), "lock_order-%ju-%d.log",
+                  (uintmax_t)now, getpid());
+  }
-    fprintf(stderr, "Failed to write to file <%s>\n", filename);
+    LogErr(ERROR_LEVEL, ER_LOCK_ORDER_FAILED_WRITE_FILE, filename);
-    safe_snprintf(filename, sizeof(filename), "%s/lock_order.txt",
-                  param->m_out_dir);
+    if (param->m_out_dir != nullptr) {
+      safe_snprintf(filename, sizeof(filename), "%s/lock_order.txt",
+                    param->m_out_dir);
+    } else {
+      strncpy(filename, "lock_order.txt", sizeof(filename));
+    }
+
-      fprintf(stderr, "Failed to write to file <%s>\n", filename);
+      LogErr(ERROR_LEVEL, ER_LOCK_ORDER_FAILED_WRITE_FILE, filename);
-  LO_load_graph(global_graph);
+  rc = LO_load_graph(global_graph);
-  return 0;
+  return rc;
-void LO_load_dependencies(LO_graph *g, const char *filename) {
+int LO_load_dependencies(LO_graph *g, const char *filename) {
+  int rc;
-      LOCK_ORDER_parse(&param);
+      rc = LOCK_ORDER_parse(&param);
-      print_file(stderr, "LOCK ORDER message: failed to open file <%s>\n",
-                 filename);
+      LogErr(ERROR_LEVEL, ER_LOCK_ORDER_FAILED_READ_FILE, filename);
+      perror(filename);
+      rc = 1;
+  } else {
+    /* Dependency file is optional. */
+    rc = 0;
+  return rc;
-void LO_load_graph(LO_graph *g) {
-  LO_load_dependencies(g, lo_param.m_dependencies_1);
... (truncated)
```
