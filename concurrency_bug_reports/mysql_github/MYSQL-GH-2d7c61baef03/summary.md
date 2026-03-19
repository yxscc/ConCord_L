# MYSQL-GH-2d7c61baef03 - MySQL GitHub Commit

## Title
Bug#37303055 MySQL Router crashes and restarts

- **SHA**: `2d7c61baef03f94d5a66ef35eae2fa23bbbb3d10`
- **Author**: Jan Kneschke
- **Date**: 2025-03-31T09:47:59.000+02:00
- **Bug ID**: 37303055
- **Search Query**: data race

## Commit Message
```
Bug#37303055 MySQL Router crashes and restarts

TSAN reported a data race in the connection-pool when the async-idle
check tries to close a connection while the same connection is tried to
be taken from the connection pool by another thread.

Change
======

- Synchronize the async_idle() and unstash()/pop*() with a mutex.
- use a shared_ptr<> to keep the PooledConnection alive until all its
  users are finished: ConnectionPool, async_idle(), async_recv_message()

Change-Id: If0ea69c3743ef65c4ca850339ee034422bb31f95
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/2d7c61baef03f94d5a66ef35eae2fa23bbbb3d10
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37303055