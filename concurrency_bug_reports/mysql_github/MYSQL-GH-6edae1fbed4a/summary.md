# MYSQL-GH-6edae1fbed4a - MySQL GitHub Commit

## Title
Bug#28938810 LOCK_ORDER: X PLUGIN STARTUP AND AUDIT PLUGIN INSTALLATION DEADLOCKS

- **SHA**: `6edae1fbed4a96e28cb93e83bda38d4ee225e07f`
- **Author**: Marek Szymczak
- **Date**: 2018-11-22T14:32:26.000+01:00
- **Bug ID**: 28938810
- **Search Query**: lock order

## Commit Message
```
Bug#28938810 LOCK_ORDER: X PLUGIN STARTUP AND AUDIT PLUGIN INSTALLATION DEADLOCKS

Problem
=======
Audit Log plugin installation deadlocks randomly, when X Plugin is enabled.

Analysis
========
X plugin is initialized in the deferred way at server startup. Audit Log plugin
installed by executing the INSTALL PLUGIN query. Lock order of the LOCK_plugin
and LOCK_global_system_variables mutexes used by both initialization can deadlock.

Fix
===
Lock order of the mutexes used by the X Plugin initialization changed.

Reviewed-by
===========
Marc Alff <marc.alff@oracle.com>
Murthy Sidagam <vsidagam@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6edae1fbed4a96e28cb93e83bda38d4ee225e07f
- MySQL Bug: https://bugs.mysql.com/bug.php?id=28938810