# MYSQL-GH-f309c91b2357 - MySQL GitHub Commit

## Title
Bug#33472935: dict_stats_analyze_index() may always discard

- **SHA**: `f309c91b23579c1e8c6a815d46792e2b1bff7fa8`
- **Author**: Krystian Warzocha
- **Date**: 2025-07-07T21:52:29.000+02:00
- **Bug ID**: 33472935
- **Search Query**: concurrent access

## Commit Message
```
Bug#33472935: dict_stats_analyze_index() may always discard
optimal index-based access paths

Problem:
--------
Both foreground ANALYZE command and the background statistics
thread invoke dict_stats_analyze_index() to gather index
statistics.

These InnoDB persistent statistics are kept in shared dict
objects and read without latching by the cost-based optimizer
to calculate costs for access paths including table scan and
index-based ones.

There are three problems:

  1) When dict_stats_analyze_index() is in progress, empty
     index statistics may be read concurrently by the server.
     For a big enough table, REF access path could be disabled,
     even if it could be much more efficient than table scan.

  2) When dict_stats_analyze_index() does an error return,
     empty index statistics lasts until the next call on the
     same index. There are two possible consequences. One is
     always making table scan due to implied zero table rows.
     The other is disabled REF access path as above.

  3) There is a risk of thread race conditions because
     optimizer is reading statistics without latches.

In these cases, optimal index-based access paths could be
disabled until statistics are refreshed and table scan is used
even for large tables, which can hurt query performance. It is
caused by the lack of locking during statistics calculation and
clearing them at the beginning of the time-consuming calculation.

Analysis:
---------
1. Why the optimizer chooses a bad plan on empty statistics:

The optimizer uses KEY::rec_per_key to estimate selectivity of
join conditions and equality ranges (in the latter case if
the count exceeds sysvar eq_range_index_dive_limit). When the
statistic value is big enough, REF access path is considered
useless.

The rec_per_key statistic is converted from stat_n_diff_key_vals
by innodb_rec_per_key(), and set to stat_n_rows if it is zero as
in empty statistics. So REF access path is always considered
useless for a big enough table. Note that BUG#99924 suggests
a magic number instead of stat_n_rows as a workaround.

The optimizer uses file->stats.records to estimate table scan
cost. When it is small enough, table scan is considered the
optimal access path, so index-based paths are disabled.

The records statistic is from dict_table_t::stat_n_rows, which
is in turn from index_t::stat_n_diff_key_vals of the primary
index. Zero is small enough to always select table scan.

2. How empty statistics are generated?

When statistics are being gathered, the server is free to fetch
statistics by info() calls without lock for performance reasons.
For example, opening a table on cache miss invokes
info(HA_STATUS_CONST | HA_STATUS_NO_LOCK) to set rec_per_key and
its float variant; optimizer initialization invokes
info(HA_STATUS_VARIABLE | HA_STATUS_NO_LOCK) to set file->stats.

Note that dict_stats_analyze_index() performs in-place
empty, calculate and fill operations on dict_index_t objects.

Calculation could take some tim
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/f309c91b23579c1e8c6a815d46792e2b1bff7fa8
- MySQL Bug: https://bugs.mysql.com/bug.php?id=33472935