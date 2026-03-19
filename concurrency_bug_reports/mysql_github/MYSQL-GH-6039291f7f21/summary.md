# MYSQL-GH-6039291f7f21 - MySQL GitHub Commit

## Title
Bug #32901419: PROBABLE RACE IN PERSISTED_VARIABLES_CACHE::GET_VARIABLE_VALUE

- **SHA**: `6039291f7f2158075a74afa8d8012dd0b9ebbec5`
- **Author**: Georgi Kodinov
- **Date**: 2021-06-24T14:37:59.000+02:00
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
Bug #32901419: PROBABLE RACE IN PERSISTED_VARIABLES_CACHE::GET_VARIABLE_VALUE
RB#26614

Do copying of volatile data while holding the lock.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6039291f7f2158075a74afa8d8012dd0b9ebbec5