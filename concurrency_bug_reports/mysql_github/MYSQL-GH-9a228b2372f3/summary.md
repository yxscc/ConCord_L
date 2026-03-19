# MYSQL-GH-9a228b2372f3 - MySQL GitHub Commit

## Title
Bug#37251508 REST API access to /routes/{name}/connections crashes

- **SHA**: `9a228b2372f38d0bfabd761a1c865737b61d5ddd`
- **Author**: Jan Kneschke
- **Date**: 2024-11-07T15:22:42.000+01:00
- **Bug ID**: 37251508
- **Search Query**: mutex

## Commit Message
```
Bug#37251508 REST API access to /routes/{name}/connections crashes

Accessing /routes/{name}/connections while a benchmark runs queries
through the Router sporadically leads to crashes.

The stacktrace shows:

- MysqlRoutingClassicConnectionBase::get_server_address()
- MySQLRouting::get_connections()
- MySQLRoutingAPI::get_connections()

Background
==========

With the help of TSAN the crash can be identified to:

- get_server_address() getting called while the
  connection->server_conn() gets assigned by another thread.
- assigning the server_conn() takes different mutex than
  get_server_address()

Change
======

- move the server-address and client-address (that are exposed by the
  REST API) into the "Stats" structure that's properly protected with a
  mutex.
- removed client_id_ and server_id_ which duplicate the
  server-address/client-address of the 'stats' fields
- removed get_client_address() and get_server_address() in favour of
  just querying get_stats() once and getting all the fields to avoid
  extra mutex lock()-calls

Change-Id: Ic1e3133f7119146b9756100d1d243746c238d54d
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9a228b2372f38d0bfabd761a1c865737b61d5ddd
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37251508