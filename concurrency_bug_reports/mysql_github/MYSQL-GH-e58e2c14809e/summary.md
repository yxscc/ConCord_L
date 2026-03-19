# MYSQL-GH-e58e2c14809e - MySQL GitHub Commit

## Title
Bug#32252395 data race in instance_name()

- **SHA**: `e58e2c14809ebb7ed380037b7cab352a9b0338c3`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:44:35.000+01:00
- **Bug ID**: 32252395
- **Search Query**: data race

## Commit Message
```
Bug#32252395 data race in instance_name()

Problem
=======

ThreadSanitizier reported a data race on "MetadataCacheAPI::inst_name_"

Change
======

- protect access to inst_name with a Monitor

RB: 25622
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e58e2c14809ebb7ed380037b7cab352a9b0338c3
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252395