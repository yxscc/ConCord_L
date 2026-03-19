# MYSQL-GH-10cd53bd8a0c - MySQL GitHub Commit

## Title
BUG#28911989: LOCK_ORDER: GROUP_REPLICATION PLUGIN MISSING INSTRUMENTATION

- **SHA**: `10cd53bd8a0cd6cd8198fa68cea4c6d0c90d7c12`
- **Author**: Anibal Pinto
- **Date**: 2018-11-22T12:18:36.000+01:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
BUG#28911989: LOCK_ORDER: GROUP_REPLICATION PLUGIN MISSING INSTRUMENTATION

Register instrumentation of hold transactions keys and
Group_member_info_manager::update_lock.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/10cd53bd8a0cd6cd8198fa68cea4c6d0c90d7c12