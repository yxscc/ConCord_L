# Patch Context: MYSQL-GH-83701ef1f346

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/83701ef1f3464a06e1fcabcd4ff1029767ddb9fd

### Commit Message
```
[PATCH] Bug#34778746 use-after-free after async_send_tls() in
 mock-server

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
---
 router/src/mock_server/src/statement_reader.h | 10 ++++++----
 1 file changed, 6 insertions(+), 4 deletions(-)
```

### File: `router/src/mock_server/src/statement_reader.h`

**Changed lines:**
```diff
-        net::defer([compl_handler = std::move(init.completion_handler),
+        net::defer(client_socket_.get_executor(),
+                   [compl_handler = std::move(init.completion_handler),
-      net::defer([compl_handler = std::move(init.completion_handler),
+      net::defer(client_socket_.get_executor(),
+                 [compl_handler = std::move(init.completion_handler),
-        compl_handler({}, transferred);
-      });
+                   compl_handler({}, transferred);
+                 });
```
