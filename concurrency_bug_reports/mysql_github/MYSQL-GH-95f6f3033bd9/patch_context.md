# Patch Context: MYSQL-GH-95f6f3033bd9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/95f6f3033bd97528cc06be40a2e1d022b5183a2c

### Commit Message
```
[PATCH] Bug#36275182: Thread pool deadlock seen when setting server
 offline mode

Problem: SET offline_mode=on could hang and make system unresponsive
Root cause: With many connections SET offline_mode could end up writing
so much to the TP notify descriptor that send() would block. If this
happens when the TP waiting_thread is waiting for a mutex held by SET
offline_mode a deadlock would result.

Solution: Add a flag which is set when the notify descriptor is written
to, and cleared by the waiting thread when it drains (reads all
available bytes) the notify descriptor. As long as the flag is set new
kill notifcations do not actually write to the notify descriptor. That
way the capacity of the notify descriptor is not exceeded.
Additional writes before the notify descriptor has been drained are
redundant since the waiting_thread iterates over
all connections in the thread group to identify those that are killed.

Increase the number of connections allowed by mysqltest, to be able to
create the required number of connections.

Fix an off-by-one error which prevented admin group connections from
being displayed in in P_S.tp_connections.

Change-Id: Ib6d6c7748a6a14bf6051b4c1d8152ee04e1e16ec
---
 client/mysqltest.cc | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `client/mysqltest.cc`

**Changed lines:**
```diff
-#define DEFAULT_MAX_CONN 128
+#define DEFAULT_MAX_CONN 512
-     &opt_max_connections, nullptr, GET_INT, REQUIRED_ARG, 128, 8, 5120,
+     &opt_max_connections, nullptr, GET_INT, REQUIRED_ARG, 512, 8, 5120,
```
