# Patch Context: MYSQL-GH-739bcdc91d29

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/739bcdc91d298f1d0622cc55d7136bb04d35dc5e

### Commit Message
```
[PATCH] Bug#34823366 possible data-race creating x-connections

TSAN reports a possible data-race between creating a x-connection and
further handing the connection.

The connection is created in the acceptor's io-thread until it blocks,
but then gets futher handled in the io-ctx of the client-socket ...
which may be another io-thread.

It also blocks the acceptor until the x-connection would-blocks (which may
take a long time if all data can be read from the socket directly),
resulting in a slower accept-rate.

Change
------

- defer handling the x-connection

Change-Id: I1323283ad0f05cbc82ec85274545099705749d83
---
 router/src/routing/src/mysql_routing.cc | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `router/src/routing/src/mysql_routing.cc`

**Changed lines:**
```diff
-      new_conn_ptr->async_run();
+      net::defer(io_ctx, [new_conn_ptr]() { new_conn_ptr->async_run(); });
```
