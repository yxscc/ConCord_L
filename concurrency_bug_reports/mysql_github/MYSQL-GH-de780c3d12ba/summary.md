# MYSQL-GH-de780c3d12ba - MySQL GitHub Commit

## Title
WL#9185 MySQL Cluster support for new DD

- **SHA**: `de780c3d12ba945e0db1508c17ad29faaaa6e822`
- **Author**: Magnus Blåudd
- **Date**: 2018-01-24T16:35:49.000+01:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
WL#9185 MySQL Cluster support for new DD

Replace usage of ndbcluster_mutex for protecting concurrent access
to "thd_gsl_participant" with std::mutex, releaving the overloaded
ndbcluster_mutex from protecting too many different variables.

Cleanup include files, remove unused

Fix spelling errors in comments

Change-Id: I196cabafb0941264a83414de32ef943ffa10bf23
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/de780c3d12ba945e0db1508c17ad29faaaa6e822