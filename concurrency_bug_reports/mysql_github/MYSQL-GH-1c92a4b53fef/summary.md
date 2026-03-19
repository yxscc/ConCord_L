# MYSQL-GH-1c92a4b53fef - MySQL GitHub Commit

## Title
Bug#29832974 Refactor: Make synchronize_threads_for_blocks() ignore proxy blocks.

- **SHA**: `1c92a4b53fefbc4d381ae0b03d707f2a344e8f2c`
- **Author**: Mauritz Sundell
- **Date**: 2019-06-25T13:51:49.000+02:00
- **Bug ID**: 29832974
- **Search Query**: synchronization fix

## Commit Message
```
Bug#29832974 Refactor: Make synchronize_threads_for_blocks() ignore proxy blocks.

synchronize_threads_for_blocks() explicitly ignored the current threads,
this patch changes this to excluding proxy block instances instead.

Only current use of synchronize_threads_for_blocks() is in DBDIH and
indirectly from QMGR, both from main thread, there it synchronize with all
DBTC worker block threads, the proxy DBTC block was excluded since it
happen to be in main thread.

That is, no functional change with current code.

Rather this change will be utilized in later patch with bug fix.

Also a minor bug fix is that wrong variable instance instead of (block)
index was used as first index to thr_map when calculating the array size.

Reviewed-by: Mikael Ronström <mikael.ronstrom@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/1c92a4b53fefbc4d381ae0b03d707f2a344e8f2c
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29832974