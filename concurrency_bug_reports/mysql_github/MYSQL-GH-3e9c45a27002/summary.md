# MYSQL-GH-3e9c45a27002 - MySQL GitHub Commit

## Title
Post-push fix: Bug#36507020 relay_log_space_limit GTID and large txns may lead to no channel progres

- **SHA**: `3e9c45a27002138cb1d96cc8f4db9bc24e36c4c3`
- **Author**: Sven Sandberg
- **Date**: 2024-05-03T21:07:19.000+02:00
- **Bug ID**: 36507020
- **Search Query**: deadlock

## Commit Message
```
Post-push fix: Bug#36507020 relay_log_space_limit GTID and large txns may lead to no channel progress

The previous push was supposed to remove the two tests
rpl.rpl_relayspace and rpl.rpl_relay_log_space_limit_deadlock, since
they are superseded by the new tests. But the removals were missed in
the push. This push removes the two tests.

Change-Id: I6258b0983454e112bf3667a67b6e96de56ecb7d1
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3e9c45a27002138cb1d96cc8f4db9bc24e36c4c3
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36507020