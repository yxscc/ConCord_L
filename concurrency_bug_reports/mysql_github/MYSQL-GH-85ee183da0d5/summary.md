# MYSQL-GH-85ee183da0d5 - MySQL GitHub Commit

## Title
BUG#28922713: LOCAL_MEMBER_INFO UPDATE PROCEDURE MAY CAUSE HEAP-USE-AFTER-FREE

- **SHA**: `85ee183da0d54d888ffa8fc85d4d201ebc1006ab`
- **Author**: Nuno Carvalho
- **Date**: 2018-11-20T15:50:06.000+01:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
BUG#28922713: LOCAL_MEMBER_INFO UPDATE PROCEDURE MAY CAUSE HEAP-USE-AFTER-FREE

After code inspection it was detected that the current update
procedure of local_member_info, a global variable in Group
Replication plugin, may cause heap-use-after-free on concurrent
accesses to the variable.

To avoid the above issue the local_member_info global variable, once
instantiated is never deleted, instead it is updated, being all its
accesses controlled by a mutex.
Also Mutex_autolock class was replaced by Mutex_lock class.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/85ee183da0d54d888ffa8fc85d4d201ebc1006ab