# MYSQL-GH-ad16eb88fbb8 - MySQL GitHub Commit

## Title
Bug#36778475 Issues with I_S.processlist due to missing synchronization

- **SHA**: `ad16eb88fbb84dd4d4e878d294b0176656d77c3c`
- **Author**: Sivert Sørumgård
- **Date**: 2024-11-18T23:56:05.000+01:00
- **Bug ID**: 36778475
- **Search Query**: race condition

## Commit Message
```
Bug#36778475 Issues with I_S.processlist due to missing synchronization

The protocol of a non-current THD was accessed fron the code path of
I_S processlist. This caused a race condition to occur which resulted
in invalid memory being accessed. The fix is to cache information being
accessed and to make sure protocol objects of non-current THDs are not
referenced from within the I_S processlist implementation.

Change-Id: I0ce332854f0bc63879da68702846c0ca52787ca3
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/ad16eb88fbb84dd4d4e878d294b0176656d77c3c
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36778475