# MYSQL-GH-761f94dad1e2 - MySQL GitHub Commit

## Title
Bug#32547741 - SYNCHRONIZATION ISSUE WHEN STARTING SOCKET IN DEST ROUND ROBIN

- **SHA**: `761f94dad1e243b229752dd38dce4719cefa77ab`
- **Author**: Tomasz Stepniak
- **Date**: 2021-03-04T14:26:57.000+01:00
- **Bug ID**: 32547741
- **Search Query**: synchronization fix

## Commit Message
```
Bug#32547741 - SYNCHRONIZATION ISSUE WHEN STARTING SOCKET IN DEST ROUND ROBIN

Issue
=====
In dest_round_robin.cc there is a start_router_socket_acceptor_callback()
call, but it is not guarded with a proper mutex.

Fix
===
Added lock before the call to the start_router_socket_acceptor_callback

RB: 26034
Reviewed by: Jan Kneschke <jan.kneschke@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/761f94dad1e243b229752dd38dce4719cefa77ab
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32547741