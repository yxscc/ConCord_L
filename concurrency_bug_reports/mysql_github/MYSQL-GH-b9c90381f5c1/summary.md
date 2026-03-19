# MYSQL-GH-b9c90381f5c1 - MySQL GitHub Commit

## Title
BUG#13779291: RACE CONDITION AROUND ROTATE RELAY LOGS & FLUSH LOGS

- **SHA**: `b9c90381f5c182f4a2a94a74a68e03bdb407de98`
- **Author**: Nuno Carvalho
- **Date**: 2012-04-02T19:11:48.000+01:00
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
BUG#13779291: RACE CONDITION AROUND ROTATE RELAY LOGS & FLUSH LOGS
This is part 4 of the patch. It fixes the actual bug.
Problem:
Master_info::mi_description_event was accessed by concurrent
threads without a lock. This caused random crashes.
Fix:
Protect Master_info::mi_description_event by Master_info::data_lock.
(Why this lock and not any other? 1. Master_info::data_lock is, in
general, the correct lock to use for data that belongs to
Master_info. 2. the lock is already held in all time-critical
places where mi_description_event is used, so this should not degrade
performance.)
The fix has two parts:
 1. Add assertion in Master_info::[set|get]_mi_description_event
    to ensure the lock is held.
 2. Acquire the lock in all places that need it.
     @ mysql-test/suite/rpl/r/rpl_stress_flush_rotate_relay_log.result
  new result file
     @ mysql-test/suite/rpl/t/rpl_stress_flush_rotate_relay_log.test
  new test case
     @ sql/binlog.cc
   - Refactor MYSQL_BIN_LOG::append_[event|buffer] so that they
     hold mi->data_lock before accessing mi->mi_description_event.
   - Also make them take Master_info as parameter instead of
     reading active_mi.
     @ sql/binlog.h
   - MYSQL_BIN_LOG::append_[buffer|event] need a new parameters
     in order to acquire mi->data_lock correctly.
   - Added MYSQL_BIN_LOG::after_append_to_relay_log
     @ sql/rpl_mi.h
  Assert that the correct mutex is held before accessing
  mi_description_event
     @ sql/rpl_slave.cc
  Acquire mi->data_lock before using mi->mi_description_event:
   - In get_master_version_and_clock. This fixes a race between
     the startup code for the IO thread and FLUSH RELAY LOGS.
   - In write_ignored_events_to_relay_log. This fixes a race
     between the shutdown code for the IO thread and
     FLUSH RELAY LOGS.
   - In the startup code for the IO thread. This fixes a race
     between the startup code and FLUSH RELAY LOGS.
   - In the shutdown code for the IO thread. This fixes a race
     between the shutdown code and FLUSH RELAY LOGS.
   - Before invoking queue_old_event. This fixes races between
     the IO thread that reads old events and FLUSH RELAY LOGS.
   - In the beginning of queue_event, when it reads a START_EVENT_V3
     and accesses mi->mi_description_event. This fixes a race between
     the IO thread an FLUSH RELAY LOGS.
  Also:
   - remove obsolete LINT_INIT code.
     @ sql/sql_reload.cc
  Acquire the correct lock before rotating the relay log.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b9c90381f5c182f4a2a94a74a68e03bdb407de98