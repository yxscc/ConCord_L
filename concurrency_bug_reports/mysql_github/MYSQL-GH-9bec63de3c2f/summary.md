# MYSQL-GH-9bec63de3c2f - MySQL GitHub Commit

## Title
Recommit after resolving merge conflicts:

- **SHA**: `9bec63de3c2f5fcb7dcdf5bee62f15b374ebd423`
- **Author**: Ole John Aske
- **Date**: 2010-10-29T23:21:45.000+02:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Recommit after resolving merge conflicts:

spj-svs: Fixed mutex / mt concurrency problem when receiving fragment data.

Ensure that the class NdbQueryImpl member fields m_pendingFrags & m_finalBatchFrags 
are only accessed when the PollGuard mutex is locked.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9bec63de3c2f5fcb7dcdf5bee62f15b374ebd423