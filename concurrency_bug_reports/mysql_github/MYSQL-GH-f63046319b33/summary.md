# MYSQL-GH-f63046319b33 - MySQL GitHub Commit

## Title
Bug#34236: Various possibly related SSL crashes

- **SHA**: `f63046319b333daf85330765c398e5ab52aebf20`
- **Author**: Davi Arnaut
- **Date**: 2010-06-08T10:36:47.000-03:00
- **Bug ID**: 34236
- **Search Query**: thread safety

## Commit Message
```
Bug#34236: Various possibly related SSL crashes

The problem was that the bundled yaSSL library was being built
without thread safety support regardless of the thread safeness
of the compoments linked with it.

The solution is to enable yaSSL thread safety support if any
component (server or client) is to be built with thread support.

Also, generate new certificates for yaSSL's test suite.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/f63046319b333daf85330765c398e5ab52aebf20
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34236