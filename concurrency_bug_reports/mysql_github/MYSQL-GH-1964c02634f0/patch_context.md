# Patch Context: MYSQL-GH-1964c02634f0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/1964c02634f01a91bc33487d7a7093bd66d55160

### Commit Message
```
[PATCH] Bug#37465936 data-race in harness::DomainLogger

If the DomainLogger is used in multiple threads, the initialization of
the `logger_` leads to a data-race.

init_logger() initializes `logger_` if it isn't initialized yet.

If two threads call init_logger() for the some DomainLogger at the same
time, it leads to a data-race or crash.

Change
======

- serialize the init_logger() with a lock_guard

Change-Id: I729582d711df352744ca6019ee8d69659fe8069e
---
 router/src/harness/include/mysql/harness/logging/logger.h | 3 ++-
 router/src/harness/src/logging/logger.cc                  | 7 ++++++-
 2 files changed, 8 insertions(+), 2 deletions(-)
```

### File: `router/src/harness/include/mysql/harness/logging/logger.h`

**Changed lines:**
```diff
-  Copyright (c) 2017, 2024, Oracle and/or its affiliates.
+  Copyright (c) 2017, 2025, Oracle and/or its affiliates.
+  mutable std::mutex logger_mtx_;
```

### File: `router/src/harness/src/logging/logger.cc`

**Changed lines:**
```diff
-  Copyright (c) 2017, 2024, Oracle and/or its affiliates.
+  Copyright (c) 2017, 2025, Oracle and/or its affiliates.
+
+#include <mutex>
+
+  std::lock_guard lck(logger_mtx_);
+
```
