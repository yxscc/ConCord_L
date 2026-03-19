# MYSQL-GH-bc012aef9e99 - MySQL GitHub Commit

## Title
WL#12172 Schema distribution synchronization of tablespaces and logfile groups

- **SHA**: `bc012aef9e996b780c3b08a0b036dee7fc5c3bec`
- **Author**: Arnab Ray
- **Date**: 2018-09-14T11:33:28.000+05:30
- **Bug ID**: N/A
- **Search Query**: synchronization fix

## Commit Message
```
WL#12172 Schema distribution synchronization of tablespaces and logfile groups

- Post push fix: Re-write the test to stop using the mysql.tablespaces
  and mysql.tablespace_files DD tables to check if the synchronization
  was successful. Instead, use normal DDL queries which are expected
  to fail in case the synchronization has succeeded

Change-Id: I3017784fcce0113828bac9561f26b3aac5630cb2
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/bc012aef9e996b780c3b08a0b036dee7fc5c3bec