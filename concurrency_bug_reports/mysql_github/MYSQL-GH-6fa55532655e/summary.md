# MYSQL-GH-6fa55532655e - MySQL GitHub Commit

## Title
Bug#36778475 Issues with I_S.processlist due to missing synchronization

- **SHA**: `6fa55532655e7e2ceda76aac298ea62899340846`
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
- GitHub: https://github.com/mysql/mysql-server/commit/6fa55532655e7e2ceda76aac298ea62899340846
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36778475