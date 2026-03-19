# MYSQL-GH-60b649d56947 - MySQL GitHub Commit

## Title
Bug#13395168  IMPROVE DICT_SYS_GET_NEW_ROW_ID

- **SHA**: `60b649d5694774af346811356dba9bbd8d8e479e`
- **Author**: Gangupomu Hemanthi
- **Date**: 2025-11-17T13:36:20.000+01:00
- **Bug ID**: 13395168
- **Search Query**: atomicity

## Commit Message
```
Bug#13395168  IMPROVE DICT_SYS_GET_NEW_ROW_ID

Description:
  Currently dict_sys_get_new_row_id() holds dict_sys->mutex throughout
its operation of generating a new row id and flushing the row id to the
DICT_HDR_ROW_ID when the row id reaches DICT_HDR_ROW_ID_WRITE_MARGIN.

Issue:
  This leads to contention on the dict_sys->mutex. This contention is
significant when many different connections are inserting rows into
independent tables when each table has no primary key.

Fix:
  Replace the global counter dict_sys->row_id with a std::atomic. Reduce
contention on dict_sys->mutex by acquiring it only when attempting to
flush the row id to DICT_HDR_ROW_ID. Generate new row ids using atomic
compare_exchange_weak in a loop.

Note:
  The function dict_sys_set_min_next_row_id is introduced to ensure new
row_id generated is at least equal to specified value. This requirement
comes from Loader::set_sys_max_rowid and row_import_set_sys_max_row_id.

Change-Id: I31829ca4759a4b5342e27412162505c614d19e65
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/60b649d5694774af346811356dba9bbd8d8e479e
- MySQL Bug: https://bugs.mysql.com/bug.php?id=13395168