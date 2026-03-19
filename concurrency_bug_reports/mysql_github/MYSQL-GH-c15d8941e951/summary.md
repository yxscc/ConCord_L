# MYSQL-GH-c15d8941e951 - MySQL GitHub Commit

## Title
Bug#37912472 pb2 failure - router.mrs_metadata_logger_logger_log_level

- **SHA**: `c15d8941e951e4487908cd7da4e0f1b3aba5631f`
- **Author**: Andrzej Religa
- **Date**: 2025-05-06T08:17:43.000+02:00
- **Bug ID**: 37912472
- **Search Query**: race condition

## Commit Message
```
Bug#37912472 pb2 failure - router.mrs_metadata_logger_logger_log_level

When the Router shuts down there is a possible race condition between
metadata logging thread start and stop. This is more likely with a very
slow runtime (like Valgrind). The stop() is called from the mysql_rest_service
plugin's stop() method, while there is schema_monitor still running that can
call start(). This can lead to the destruction of an unjoined std::thread
that results in crash.

This patch changes the order in the plugin's stop: the logging thread stop
is done after the schema_monitor has been stopped.

Change-Id: Ie6be2b436a247b0d4eb3be6c2e76015d97eae68a
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c15d8941e951e4487908cd7da4e0f1b3aba5631f
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37912472