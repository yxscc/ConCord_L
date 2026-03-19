# MYSQL-GH-56c0ea06541b - MySQL GitHub Commit

## Title
BUG#24801209: RPL_GTID.RPL_GTID_TEMP_TABLE FAILS SPORADICALLY ON PB2

- **SHA**: `56c0ea06541bfb6345ad93127958eb66e5c1cd89`
- **Author**: Joao Gramacho
- **Date**: 2017-01-20T09:53:01.000Z
- **Bug ID**: N/A
- **Search Query**: synchronization fix

## Commit Message
```
BUG#24801209: RPL_GTID.RPL_GTID_TEMP_TABLE FAILS SPORADICALLY ON PB2
              IN DIFF_TABLES.INC

Problem
-------

The MTR test rpl_gtid.rpl_gtid_temp_table fails sporadically on
pushbuild on perpush as well as weekly/daily runs due to diff-
erence in table contents between master and slave being reported
by "include/diff_tables.inc".

Analysis
--------

The issue seems to be caused because of missing synchronization point
between master and slave after the workload and before the master/slave
diff tables check.

Fix
---

Added a master/slave synchronization before table diff checks.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/56c0ea06541bfb6345ad93127958eb66e5c1cd89