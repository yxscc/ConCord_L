# MYSQL-GH-6a04a659f337 - MySQL GitHub Commit

## Title
Bug#37271715 	[ERROR] [MY-013183] [InnoDB] Assertion failure: dict0stats.cc:456:table->stat_in

- **SHA**: `6a04a659f337074fc3b0ec2c6fa18f3a99017b85`
- **Author**: Jakub Łopuszański
- **Date**: 2024-11-13T15:38:56.000+01:00
- **Bug ID**: 37271715
- **Search Query**: mutex

## Commit Message
```
Bug#37271715 	[ERROR] [MY-013183] [InnoDB] Assertion failure: dict0stats.cc:456:table->stat_in

The queries on performance_schema.data_locks and data_lock_waits tables
were accessing the dict_sys hashtable which contains dict_table_t
objects to access the table->locks list of locks for a given table.
This code correctly incremented and decremented table->n_ref_count when
doing so by using dd_table_open_on_id_in_mem(..) and dd_table_close(..).
However, this access pattern seems to interfere with the logic of table
creation and dropping (or both in case of TRUNCATE TABLE) in two ways:

1. The logic of table creation (also reused by truncate) tries to
   populate the stats and expects that they will not be deinitialized
   until it finishes persisting them. However, it didn't increment
   n_ref_count, so when P_S called dd_table_close() it saw n_ref_count
   equal to 0 and thus called dict_stats_deinit().
   To solve this problem the call to dd_table_close() was replaced with
   table->release() which is what remains from dd_table_close(), if we
   ignore the code related to calling dict_stats_deinit() which seemed
   to be not a very important piece of logic for handling FLUSH TABLES.
   This difference could only matter in case n_ref_count indeed become
   0 due to call to table->release(), but in this patch this is called
   in the same critical section protected by dict_sys->mutex in which
   the P_S code incremented it, which, combined with the fact that
   increments only happen under dict_sys->mutex (see:
   dict_table::acquire) means the n_ref_count had to be 0 right before
   P_S acquired dict_sys->mutex, which in turn means, that if whoever
   wanted the stats to be deinitialized should have already done that,
   when the n_ref_count dropped to 0 earlier.

2. The logic of dropping the table (also reused in truncate) was
   assumming that the n_ref_count must be zero. It is not clear where
   this assumption comes from, but plausibly it follows from some
   exclusive MDL held by the dropping thread, which shouldn't let others
   acquire the table again in "usual" scenarios. However P_S accessed
   the table hash directly without acquiring any MDL, thus could
   increase the n_ref_count.
   To solve this problem P_S will decrement n_ref_count before releasing
   dict_sys->mutex, so that the elevated state of n_ref_count can not be
   observed by threads which check its value under dict_sys->mutex, such
   as row_drop_table_for_mysql().
   Before releasing dict_sys->mutex it acquires lock sys shard, so that
   if there are any table->locks to iterate over, they can not be
   released (and also: the table object itself cant be freed).

Change-Id: I32712499bc32ee792be73f8ea021cb05a76fc7ad
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6a04a659f337074fc3b0ec2c6fa18f3a99017b85
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37271715