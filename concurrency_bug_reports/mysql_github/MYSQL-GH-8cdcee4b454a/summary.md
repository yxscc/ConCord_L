# MYSQL-GH-8cdcee4b454a - MySQL GitHub Commit

## Title
Bug #26334475 ROLLBACK OF UPDATE STMT TRIES TO ACCESS FREED INDEX ONLINE LOG

- **SHA**: `8cdcee4b454ab7e7f5063d030c16360ed7e497da`
- **Author**: Thirunarayanan Balathandayuthapani
- **Date**: 2017-10-05T10:35:53.000+05:30
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Bug #26334475 ROLLBACK OF UPDATE STMT TRIES TO ACCESS FREED INDEX ONLINE LOG

Problem:
========
   Rollback of concurrent update statement during online ddl leads to access
the freed index online log.

Solution:
========
   Before accessing online log, check whether the index is being created online.

Reviewed-by: Satya Bodapati <satya.bodapati@oracle.com>
RB: 17534
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8cdcee4b454ab7e7f5063d030c16360ed7e497da