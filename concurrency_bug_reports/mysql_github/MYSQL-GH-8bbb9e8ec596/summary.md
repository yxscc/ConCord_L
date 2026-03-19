# MYSQL-GH-8bbb9e8ec596 - MySQL GitHub Commit

## Title
Implement WL#5674 InnoDB: report all deadlocks (Bug#1784)

- **SHA**: `8bbb9e8ec596d885a70008ee1f03cd4b92ee4557`
- **Author**: Vasil Dimov
- **Date**: 2010-12-13T14:08:11.000+02:00
- **Bug ID**: 1784
- **Search Query**: deadlock

## Commit Message
```
Implement WL#5674 InnoDB: report all deadlocks (Bug#1784)

Bug#1784 ability to log details on all deadlocks

When InnoDB encounters a deadlock it prints the information to a
dedicated file. Later when SHOW ENGINE INNODB STATUS is called, it
reads the data from this file and sends it to the user.

When a new deadlock occurs, the dedicated file is rewind(3)ed and the
information about the new deadlock is printed into it.

The implementation of this WorkLog simply duplicates what is
printed into the dedicated file into stderr.

A new configuration parameter is added --innodb-print-all-deadlocks (off
by default) which when enabled causes the deadlock info to be printed to
stderr.

Approved by:	Jimmy (rb://533)
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8bbb9e8ec596d885a70008ee1f03cd4b92ee4557
- MySQL Bug: https://bugs.mysql.com/bug.php?id=1784