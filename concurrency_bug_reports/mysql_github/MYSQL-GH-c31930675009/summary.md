# MYSQL-GH-c31930675009 - MySQL GitHub Commit

## Title
Bug#34930219 Missing synchronization of access to THD::m_protocol causing SIGSEGV

- **SHA**: `c3193067500964ccb250e7ce75752f4dbd3c6f55`
- **Author**: Sivert Sørumgård
- **Date**: 2024-03-11T13:44:19.000+01:00
- **Bug ID**: 34930219
- **Search Query**: synchronization fix

## Commit Message
```
Bug#34930219 Missing synchronization of access to THD::m_protocol causing SIGSEGV

Followup fix: Moving test and result file to internal.

Change-Id: Ic9188da7aa08af6c2709219d5d3fb61f5c803913
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c3193067500964ccb250e7ce75752f4dbd3c6f55
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34930219