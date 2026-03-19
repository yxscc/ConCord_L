# MYSQL-GH-5f85659e51d3 - MySQL GitHub Commit

## Title
Bug#13997024 - SEGV IN SYNC_ARRAY_CELL_PRINT PRINTING OUT LONG SEMAPHORE WAIT DATA

- **SHA**: `5f85659e51d3f5773e21a082ff0e9f93d35f0b26`
- **Author**: Sunny Bains
- **Date**: 2013-01-09T18:59:25.000+11:00
- **Bug ID**: 13997024
- **Search Query**: data race

## Commit Message
```
Bug#13997024 - SEGV IN SYNC_ARRAY_CELL_PRINT PRINTING OUT LONG SEMAPHORE WAIT DATA

Fix a race condition. The cell can be freed while it is being printed.

rb#1822 Approved by Marko.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/5f85659e51d3f5773e21a082ff0e9f93d35f0b26
- MySQL Bug: https://bugs.mysql.com/bug.php?id=13997024