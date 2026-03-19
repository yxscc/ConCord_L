# Patch Context: MYSQL-GH-e56eb6d21d6f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e56eb6d21d6f02a2654f76ac000c53e6f794b3b0

### Commit Message
```
[PATCH] WL#16232 Make CREATE/DROP DATABASE DDL atomic

Post-push fix for broken build with clang on Windows.
-Wunused-parameter
bool send_intermediate_errors,

Change-Id: Ib03ef7407eeca58c51b4f2f58c68cddcd2a733cc
---
 mysys/my_rm_dir_w_symlink.cc | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `mysys/my_rm_dir_w_symlink.cc`

**Changed lines:**
```diff
-                         bool send_intermediate_errors,
+                         bool send_intermediate_errors [[maybe_unused]],
-}
+}
```
