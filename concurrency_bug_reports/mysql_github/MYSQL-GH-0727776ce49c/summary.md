# MYSQL-GH-0727776ce49c - MySQL GitHub Commit

## Title
Bug #103354 RENAME MUTEX_ENTER/EXIT CALLS RELATED TO DICT_SYS_MUTEX WITH

- **SHA**: `0727776ce49c2ee8d1c776c08b639b61e3a1280a`
- **Author**: Darshan M N
- **Date**: 2021-05-20T20:45:01.000+05:30
- **Bug ID**: N/A
- **Search Query**: mutex

## Commit Message
```
Bug #103354 RENAME MUTEX_ENTER/EXIT CALLS RELATED TO DICT_SYS_MUTEX WITH
SOMETHING VERBOSE

Issue
=====
The contention for dict_sys_mutex is climbing up in trunk and we need to reduce
the contention. The first step towards this is to rename all the
mutex_enter(&dict_sys_mutex) and mutex_exit(&dict_sys_mutex) calls with
dict_sys_mutex_enter() and dict_sys_mutex_exit() calls so that it's easier
to find out the actual callers.

Fix
===
Rename mutex_enter/exit calls to dict_sys_mutex_enter/exit.

Reviewed-by: Rahul Agarkar <rahul.agarkar@oracle.com>
RB: 26238
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/0727776ce49c2ee8d1c776c08b639b61e3a1280a