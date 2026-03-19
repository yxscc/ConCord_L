# MYSQL-GH-e754d6a838c1 - MySQL GitHub Commit

## Title
Bug#31575027 data-race on g_reopen_thread

- **SHA**: `e754d6a838c128becf7e26dcddca9bd94367696d`
- **Author**: Jan Kneschke
- **Date**: 2020-07-02T20:26:11.000+02:00
- **Bug ID**: 31575027
- **Search Query**: data race

## Commit Message
```
Bug#31575027 data-race on g_reopen_thread

Problem
=======

g_reopen_thread is a global thread which watches for reopen requests for
the logfile. It waits for notifications from the SIGHUP signal handler.

The signal handler for SIGHUP is started before g_reopen_thread is
initialized.

TSAN reports a data-race on g_reopen_thread the signal-handler and
the initializing of g_reopen_thread.

Change
======

- add and check mutex around g_reopen_thread.

RB: 24735
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e754d6a838c128becf7e26dcddca9bd94367696d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=31575027