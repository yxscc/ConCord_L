# MYSQL-GH-3f29aff167aa - MySQL GitHub Commit

## Title
ndb - implemented mutex deadlock detector ala linux kernel lockdep

- **SHA**: `3f29aff167aabed46b3e5901fb56e01a68e214b1`
- **Author**: jonas oreland
- **Date**: 2011-09-27T19:28:13.000+02:00
- **Bug ID**: N/A
- **Search Query**: deadlock

## Commit Message
```
ndb - implemented mutex deadlock detector ala linux kernel lockdep
  (google linux kernel lockdep dor description)
  1) currently only active if setting NDB_EXTRA_FLAGS=-DNDB_MUTEX_DEADLOCK_DETECTOR
  2) only "monitors" NdbMutex (e.g not mysql mutexes)
  3) only supports basic/simple schemes...i.e not nested locking etc..
     (but we don't use that anyway)

  Found the ndb_mgmd mutex deadlock directly
  When a potential deadlock is detected, code aborts
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3f29aff167aabed46b3e5901fb56e01a68e214b1