# MYSQL-GH-89b1e3ed90ac - MySQL GitHub Commit

## Title
WL#9185 MySQL Cluster support for new DD

- **SHA**: `89b1e3ed90ac9221d6ed9fad1e78a675693a14c8`
- **Author**: Magnus Blåudd
- **Date**: 2018-01-24T17:26:28.000+01:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
WL#9185 MySQL Cluster support for new DD

Replace usage of ndbcluster_mutex with std::mutex for protecting
concurrent access to the unordered map in ndb_schema_objects

Change-Id: I9eb2e5c449524deb996c9c979a488f7f3476a174
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/89b1e3ed90ac9221d6ed9fad1e78a675693a14c8