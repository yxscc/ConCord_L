# Patch Context: MYSQL-GH-b6663c64ce16

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b6663c64ce16479925783abe0a34c3e8e8c673d2

### Commit Message
```
[PATCH] Fix typo
 HAVE_IBGCC_ATOMIC_BUILTINS=>HAVE_IB_GCC_ATOMIC_BUILTINS. Due to the typo,
 detection of atomics was broken. It also lead to valgrind error during
 shutdown (access to freed memory),which is likely present in all builds where
 atomics are not used.

---
 storage/innobase/CMakeLists.txt | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `storage/innobase/CMakeLists.txt`

**Changed lines:**
```diff
-IF(HAVE_IBGCC_ATOMIC_BUILTINS)
- ADD_DEFINITIONS(-DHAVE_IBGCCC_ATOMIC_BUILTINS=1)
+IF(HAVE_IB_GCC_ATOMIC_BUILTINS)
+ ADD_DEFINITIONS(-DHAVE_IB_GCC_ATOMIC_BUILTINS=1)
```
