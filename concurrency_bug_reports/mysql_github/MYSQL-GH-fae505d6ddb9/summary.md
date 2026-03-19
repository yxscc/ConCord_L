# MYSQL-GH-fae505d6ddb9 - MySQL GitHub Commit

## Title
Bug#38381207 Data race in log_line_submit

- **SHA**: `fae505d6ddb9e99376255bee04fd06b83381b475`
- **Author**: Tor Didriksen
- **Date**: 2025-09-05T13:16:29.000+02:00
- **Bug ID**: 38381207
- **Search Query**: data race

## Commit Message
```
Bug#38381207 Data race in log_line_submit

ThreadSanitizer shows that there is a data race when multiple threads
read/write 'previous_microtime'. Convert it from a unsigned long long,
to atomic<unsigned long long>.

Change-Id: I01c0ec18308a296fda934da0dcba26144832c67a
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/fae505d6ddb9e99376255bee04fd06b83381b475
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38381207