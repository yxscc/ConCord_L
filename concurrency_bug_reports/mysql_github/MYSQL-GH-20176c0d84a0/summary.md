# MYSQL-GH-20176c0d84a0 - MySQL GitHub Commit

## Title
Bug#35384953 Lost connection at out-of-filedescriptors

- **SHA**: `20176c0d84a00e644991c31e2b03ba5809c41beb`
- **Author**: Jan Kneschke
- **Date**: 2023-05-11T18:11:31.000+02:00
- **Bug ID**: 35384953
- **Search Query**: data race

## Commit Message
```
Bug#35384953 Lost connection at out-of-filedescriptors

When Router fails to create a socket due to "Too many open files"
when connecting to a backend it drops the connection without
returning an error to the client.

The debug log shows:

  ...:loop(): Too many open files.

Change
------

- handle error's when opening sockets gracefully and bubble up the error
  to the callers allowing them to send back an error to the client.
- fixed data-race between clearing the connection pool because of
  out-of-file-descriptors and taking connections out of the pool.

Change-Id: I2fa8514de618febc219aca36aae034baa3d87162
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/20176c0d84a00e644991c31e2b03ba5809c41beb
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35384953