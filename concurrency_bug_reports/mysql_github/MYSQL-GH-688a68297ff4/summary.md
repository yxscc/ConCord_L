# MYSQL-GH-688a68297ff4 - MySQL GitHub Commit

## Title
Bug#35072139: InnoDB: Remove extra support for FusionIO

- **SHA**: `688a68297ff4327afd58fce692f8821663c2b23f`
- **Author**: Rahul Sisondia
- **Date**: 2024-03-04T14:30:28.000+01:00
- **Bug ID**: 35072139
- **Search Query**: atomicity

## Commit Message
```
Bug#35072139: InnoDB: Remove extra support for FusionIO

 The Fusion IO had products that were available in 2012-2014 had atomic
 write feature. As they no longer exist and no other disk devices
 support such feature, we just drop it.

Change-Id: Id7357fcb6f28baf6a24fa4c1a88e384bbbbbad4c
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/688a68297ff4327afd58fce692f8821663c2b23f
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35072139