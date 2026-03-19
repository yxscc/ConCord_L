# MYSQL-GH-83701ef1f346 - MySQL GitHub Commit

## Title
Bug#34778746 use-after-free after async_send_tls() in mock-server

- **SHA**: `83701ef1f3464a06e1fcabcd4ff1029767ddb9fd`
- **Author**: Jan Kneschke
- **Date**: 2022-11-08T15:37:55.000+01:00
- **Bug ID**: 34778746
- **Search Query**: data race

## Commit Message
```
Bug#34778746 use-after-free after async_send_tls() in mock-server

ASAN reports use-after-free around async_send_tls() when running
the routertest_component_mock_server.

async_send_tls() calls the completion function with net::defer()
without a execution-context, which leads to net::system_executor being
called which starts a new thread to run the completion function.

That's not intended and leads to a data-race.

Change
------

- net::defer() the execution of the completion function in the socket's
  execution context instead to properly synchronize.

Change-Id: I512c195adaa2a73210b541d18804b7d15a8d7f4e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/83701ef1f3464a06e1fcabcd4ff1029767ddb9fd
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34778746