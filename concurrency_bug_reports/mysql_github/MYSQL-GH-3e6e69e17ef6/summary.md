# MYSQL-GH-3e6e69e17ef6 - MySQL GitHub Commit

## Title
Bug#36511673 MLOG_FILE_EXTEND log record is not redo logged for System tablespace

- **SHA**: `3e6e69e17ef6be59a61fd4081fbd2ce0c03980ff`
- **Author**: Rahul Sisondia
- **Date**: 2024-10-07T07:12:52.000+02:00
- **Bug ID**: 36511673
- **Search Query**: mutex

## Commit Message
```
Bug#36511673 MLOG_FILE_EXTEND log record is not redo logged for System tablespace

Following two observations are reported in this bug.

1. Change buffer is a B-Tree that is persisted in the System tablespace.
   If innodb_file_per_table is turned OFF then tables are created in the
   system tablespace.
   Any of the above two may cause Innodb to extend the system
   tablespace but InnoDB stopped producing the MLOG_FILE_EXTEND log
   record type for the system tablespaces through WL#13782/RB#23888.
   The rationale of doing this change was clarified in the code
   comments but it doesn't justify of doing this change. We can easily
   see the system tablespace extending second case when
   innodb_file_per_table is turned off.

2. Right after extending the space size we were not updating the
   space and node(s) size variables under the shard mutex. This may
   cause IO thread(s) believing that space size and accumulated nodes
   size differ when it calls Fil_shard::validate() method.

Fix
====
1. Removed the artificial restriction of not producing the
   MLOG_FILE_EXTEND log record for the system tablespace as well.
   Also the tablespace scanning system doesn't track the system
   tablespace. Therefore, added a check to skip looking for
   system tablespace in fil_tablespace_redo_extend method.

2. Update the node and space size together under the shard mutex.
   Since we had shard handle so replaced the fil_flush() call with
   space_flush() that doesn't make any difference.

Added a test case to demonstrate that system tablespace extends when
the change buffer grows.

Change-Id: Icf53861c434565b98a22e949045393f98f9d27a9
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3e6e69e17ef6be59a61fd4081fbd2ce0c03980ff
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36511673