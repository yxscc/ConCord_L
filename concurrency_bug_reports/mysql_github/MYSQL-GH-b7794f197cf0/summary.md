# MYSQL-GH-b7794f197cf0 - MySQL GitHub Commit

## Title
Fixed the unit tests for the scheduler to not release the temp lock

- **SHA**: `b7794f197cf0fa0566fda50d03731d23f67f4651`
- **Author**: Georgi Kodinov
- **Date**: 2023-09-28T10:39:35.000+03:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
Fixed the unit tests for the scheduler to not release the temp lock
it needs to take in order to addapt the mysql APIs to the STL apis
for conditional variables.

Approved by Miroslav Rajcic <miroslav.rajcic@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b7794f197cf0fa0566fda50d03731d23f67f4651