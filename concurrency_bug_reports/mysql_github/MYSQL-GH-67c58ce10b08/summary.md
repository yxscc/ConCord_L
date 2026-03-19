# MYSQL-GH-67c58ce10b08 - MySQL GitHub Commit

## Title
Bug#27493841 - Fix PB2 failures in ndb.clusterj

- **SHA**: `67c58ce10b087847bf6cec9387424710e5a19ea9`
- **Author**: Lakshmi Narayanan Sreethar
- **Date**: 2018-02-10T00:24:53.000+05:30
- **Bug ID**: 27493841
- **Search Query**: synchronization fix

## Commit Message
```
Bug#27493841 - Fix PB2 failures in ndb.clusterj

ndb.clusterj fails in PB2 due to failure in ReconnectTest(WL#9545).
Fix that by making the following changes

ReconnectTest.java
  - Added synchronization between threads
  - Little clean up in StuffToDo class to remove unused
    methods/variables
SessionFactoryImpl.java
  - Removed a redundant assignment
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/67c58ce10b087847bf6cec9387424710e5a19ea9
- MySQL Bug: https://bugs.mysql.com/bug.php?id=27493841