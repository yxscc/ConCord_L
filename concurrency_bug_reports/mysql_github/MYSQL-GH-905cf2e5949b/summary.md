# MYSQL-GH-905cf2e5949b - MySQL GitHub Commit

## Title
Bug#34824642 data-race on disconnect

- **SHA**: `905cf2e5949b6acb3febbc3b419252034f2ec469`
- **Author**: Jan Kneschke
- **Date**: 2022-11-22T08:49:17.000+01:00
- **Bug ID**: 34824642
- **Search Query**: data race

## Commit Message
```
Bug#34824642 data-race on disconnect

TSAN returns a data-race between disconnect() and socket-close().

disconnect() may be called from another thread, while socket-close() is
called from the io-thread the sockets io-ctx is owned by.

Change
------

- net::dispatch the socket-cancel to be executed in the io-ctx of the socket.
- wrap the connections in a shared-pointer to ensure that
  connection-object stays alive until net::dispatch() is finished even if
  the connection itself closed in the meantime.
- moved disconnect() into the .cc file.

Change-Id: I2133475d8e33839824ced150f9f7cf366e5144b6
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/905cf2e5949b6acb3febbc3b419252034f2ec469
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34824642