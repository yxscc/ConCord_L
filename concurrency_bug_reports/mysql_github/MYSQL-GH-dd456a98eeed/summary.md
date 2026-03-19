# MYSQL-GH-dd456a98eeed - MySQL GitHub Commit

## Title
Bug#21522888: DATA RACE ON SAFE MUTEX MP->FILE

- **SHA**: `dd456a98eeed8f32b8cce4ae4572c9f0cc30436f`
- **Author**: Jon Olav Hauglid
- **Date**: 2015-08-11T14:03:51.000+01:00
- **Bug ID**: 21522888
- **Search Query**: data race

## Commit Message
```
Bug#21522888: DATA RACE ON SAFE MUTEX MP->FILE

Fix potential race condition in safe mutex implementation by
making sure mp->global_mutex is locked when accessing mp->file.

Note that this affects debug builds only (or to be more exact,
it only affects safe mutex implementation which is only turned
on by default for debug builds).
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/dd456a98eeed8f32b8cce4ae4572c9f0cc30436f
- MySQL Bug: https://bugs.mysql.com/bug.php?id=21522888