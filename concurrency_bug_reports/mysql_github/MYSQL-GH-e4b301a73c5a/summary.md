# MYSQL-GH-e4b301a73c5a - MySQL GitHub Commit

## Title
Bug#35200385 The parallel tablespace scan in 8.0 doesn't work as expected

- **SHA**: `e4b301a73c5a477fbea9a3a72a987d768a1e9ca5`
- **Author**: Gabor Buella
- **Date**: 2024-06-05T16:40:36.000+02:00
- **Bug ID**: 35200385
- **Search Query**: mutex

## Commit Message
```
Bug#35200385 The parallel tablespace scan in 8.0 doesn't work as expected

Problem:
Validate_files::validate opens ibd files in multiple threads, but
this file operation is protected using a mutex, which is originally
used for protecting access to in-memory data structures during
validation. This is unnecessary, as each thread can freely open a
separate ibd file.

Solution:
Narrow down the scope protected with said mutex, making sure that
the ibd files are checked outside that scope
The mutex now only used when accessing the vector of moved
tablespaces.

Change-Id: I094ec539b230efa07c7c2757407160e698e38c0c
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e4b301a73c5a477fbea9a3a72a987d768a1e9ca5
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35200385