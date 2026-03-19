# MYSQL-GH-b6663c64ce16 - MySQL GitHub Commit

## Title
Fix typo 

- **SHA**: `b6663c64ce16479925783abe0a34c3e8e8c673d2`
- **Author**: Vladislav Vaintroub
- **Date**: 2010-02-24T02:06:08.000+01:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Fix typo 
HAVE_IBGCC_ATOMIC_BUILTINS=>HAVE_IB_GCC_ATOMIC_BUILTINS.
Due to the typo, detection of atomics was broken. 
It also lead to valgrind error during shutdown 
(access to freed memory),which is likely present 
in all builds where atomics are not used.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b6663c64ce16479925783abe0a34c3e8e8c673d2