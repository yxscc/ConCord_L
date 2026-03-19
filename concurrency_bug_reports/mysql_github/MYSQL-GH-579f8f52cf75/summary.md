# MYSQL-GH-579f8f52cf75 - MySQL GitHub Commit

## Title
Bug#23280649 REPLACE BOOST::ATOMICS WITH STD::ATOMICS

- **SHA**: `579f8f52cf75306479aaf4e04462f9ad75988226`
- **Author**: Darshan M N
- **Date**: 2016-06-01T16:55:21.000+05:30
- **Bug ID**: 23280649
- **Search Query**: atomicity

## Commit Message
```
Bug#23280649 REPLACE BOOST::ATOMICS WITH STD::ATOMICS

Issue:
======
InnoDB is using boost::atomics in its code and this needs to be replaced
with std::atomics as std::atomics is the standard in C++11.

Fix:
====
Replaced boost::atomics with std::atomics.

RB: 12771
Reviewed-by: Sunny Bains <Sunny.Bains@oracle.com>
Reviewed-by: Satya Bodapati <satya.bodapati@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/579f8f52cf75306479aaf4e04462f9ad75988226
- MySQL Bug: https://bugs.mysql.com/bug.php?id=23280649