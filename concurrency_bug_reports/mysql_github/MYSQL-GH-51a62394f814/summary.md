# MYSQL-GH-51a62394f814 - MySQL GitHub Commit

## Title
BUG#21922532 SERVER CRASH WITH FTS QUERY IN HIGH CONCURRENCY

- **SHA**: `51a62394f8142a9cb16a5116ab0b18fd96eddff0`
- **Author**: Shaohua Wang
- **Date**: 2015-12-02T10:16:40.000+08:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
BUG#21922532 SERVER CRASH WITH FTS QUERY IN HIGH CONCURRENCY

The root cause is that we access memory 'in_fts_query' of a MYSQL TABLE
after it's closed.

The solution is removing 'in_fts_query' reset in innobase_fts_close_ranking().
because we have already reset the flag when closing TABLE before cleanup.

Reviewed-by: Jimmy Yang <jimmy.yang@oracle.com>
RB: 11183
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/51a62394f8142a9cb16a5116ab0b18fd96eddff0