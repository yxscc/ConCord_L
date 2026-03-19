# MYSQL-GH-b4cdff7253ea - MySQL GitHub Commit

## Title
BUG#25833228 - DEADLOCK WITH DICT_PERSIST->LOCK

- **SHA**: `b4cdff7253eaa634ad35ae0e08410e5aa716bd49`
- **Author**: Bin Su
- **Date**: 2017-04-26T18:39:19.000+08:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
BUG#25833228 - DEADLOCK WITH DICT_PERSIST->LOCK

The deadlock is between dict_persist->lock and index->lock.
The incorrect order is that dict_persist->lock is held before index->lock
acquisition. So the solution is to make sure dict_persist->lock is
acquired right after index->lock during insertion.

Reviewed by: Jimmy Yang <jimmy.yang@oracle.com>
RB: 16088
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b4cdff7253eaa634ad35ae0e08410e5aa716bd49