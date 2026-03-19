# MYSQL-GH-a6029500808b - MySQL GitHub Commit

## Title
BUG#53621: check_testcase fails for rpl_do_grant in mysql-5.1-bugteam

- **SHA**: `a6029500808b59598920caa5030224f73f7bc2df`
- **Author**: Luis Soares
- **Date**: 2010-05-13T16:40:31.000+01:00
- **Bug ID**: N/A
- **Search Query**: synchronization fix

## Commit Message
```
BUG#53621: check_testcase fails for rpl_do_grant in mysql-5.1-bugteam

MTR sporadically reported that rpl_do_grant does not
clean up after itself.

We fix this by backporting BUG 50984 fix. This deploys
missing synchronization between master and slave.

Additionally, it also fixes the check_testcase for
rpl_tmp_table_and_DDL.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a6029500808b59598920caa5030224f73f7bc2df