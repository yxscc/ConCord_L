# MYSQL-GH-7f8e547a477e - MySQL GitHub Commit

## Title
Bug#33472935: dict_stats_analyze_index() may always discard optimal

- **SHA**: `7f8e547a477e5cf0981cb51fc79db805c2fe0f43`
- **Author**: Krystian Warzocha
- **Date**: 2025-09-18T21:56:59.000+02:00
- **Bug ID**: 33472935
- **Search Query**: atomicity

## Commit Message
```
Bug#33472935: dict_stats_analyze_index() may always discard optimal
index-based access paths

Post-push fix: Refactoring to have same assert logic for
dict_index_t and dict_index_constructed_stats_t.
Moving dict_stats_empty_index_stats into
dict_stats_create_index_stats and making
dict_table_t::stats_bg_flag atomic.

Change-Id: I3e103cd577c7d815d0213dd1081820d7b8f2dcf7
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7f8e547a477e5cf0981cb51fc79db805c2fe0f43
- MySQL Bug: https://bugs.mysql.com/bug.php?id=33472935