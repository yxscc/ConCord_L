# MYSQL-GH-4404fae248f4 - MySQL GitHub Commit

## Title
BUG#29719701 LOCK_ORDER INITIALIZATION PROBLEMS

- **SHA**: `4404fae248f434d14483cf62eae7aa3c5625b81f`
- **Author**: Marc Alff
- **Date**: 2019-05-03T16:31:42.000+02:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
BUG#29719701 LOCK_ORDER INITIALIZATION PROBLEMS

This fix is a general cleanup on server startup,
which improves error handling and error messages
when the LOCK_ORDER tool fails to start properly.

In general:

Errors related to initialization now use the expected error format,
(2019-05-03T13:27:11.912986Z 0 [ERROR] [MY-013453] [Server] ...),
as opposed to just the raw text.

In particular:

1)

The --lock-order-output-directory is optional.
When no directory is provided, the tool should
look for files in the current directory.

Previously, the tool looked for a broken "(null)/" directory.

2)

When the tool fails to write to the log file,
it now fails with a clean error in the server log:

2019-05-03T13:14:25.544798Z 0 [ERROR] [MY-013450]
  [Server] LOCK_ORDER: Failed to write to file </abc/lock_order-1556889265-22749.log>.
2019-05-03T13:14:25.544842Z 0 [Warning] [MY-013427]
  [Server] Lock order disabled (reason: init failed).

Previously, initialization would continue.

3)

When the tool fails to open a dependency file,
given with --lock-order-dependencies or --lock-order-extra-dependencies,
it now fails with a clean error in the server log:

2019-05-03T13:22:00.376503Z 0 [ERROR] [MY-013451]
  [Server] LOCK_ORDER: Failed to read from file </no/such/file.txt>.
2019-05-03T13:22:00.376542Z 0 [Warning] [MY-013427]
  [Server] Lock order disabled (reason: init failed).

Previously, the tool would ignore the file and continue.

Note that using no dependencies at all is legal,
an empty dependency graph is used in this case.

4)

When parsing the content of a lock order dependency file
leads to a syntax error,
an error message is now printed in the logs.

For example with the following input:
  cat /tmp/broken.txt
  ARC FROM "here" TO "there"
  # Syntax error
  NODE "This" is garbage.
  ARC FROM "earth" TO "moon"

The server log contains:
2019-05-03T14:24:58.370568Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:13) - (3:14) : Unrecognized character: i
2019-05-03T14:24:58.370590Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:14) - (3:15) : Unrecognized character: s
2019-05-03T14:24:58.370609Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:16) - (3:17) : Unrecognized character: g
2019-05-03T14:24:58.370627Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:17) - (3:18) : Unrecognized character: a
2019-05-03T14:24:58.370641Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:18) - (3:19) : Unrecognized character: r
2019-05-03T14:24:58.370658Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:19) - (3:20) : Unrecognized character: b
2019-05-03T14:24:58.370675Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:20) - (3:21) : Unrecognized character: a
2019-05-03T14:24:58.370692Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:21) - (3:22) : Unrecognized character: g
2019-05-03T14:24:58.370711Z 0 [ERROR] [MY-013454]
  [Server] Lock order scanner: (3:22) - (3:23) : Unrecognized character: e
2019-05-03
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/4404fae248f434d14483cf62eae7aa3c5625b81f