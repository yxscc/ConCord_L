# MYSQL-GH-bcd08c992185 - MySQL GitHub Commit

## Title
Bug#34930219 Missing synchronization of access to THD::m_protocol causing SIGSEGV

- **SHA**: `bcd08c992185ca74d87ae6390e20a1f83fbbfa80`
- **Author**: Sivert Sørumgård
- **Date**: 2024-03-11T13:44:19.000+01:00
- **Bug ID**: 34930219
- **Search Query**: synchronization fix

## Commit Message
```
Bug#34930219 Missing synchronization of access to THD::m_protocol causing SIGSEGV

Followup fix: Moving test and result file to internal.

Change-Id: Ic9188da7aa08af6c2709219d5d3fb61f5c803913
(cherry picked from commit 9f841c44dd1b128fbd6288c2393f58db89d3e00e)
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/bcd08c992185ca74d87ae6390e20a1f83fbbfa80
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34930219