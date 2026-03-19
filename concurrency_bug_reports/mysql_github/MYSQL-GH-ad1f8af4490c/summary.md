# MYSQL-GH-ad1f8af4490c - MySQL GitHub Commit

## Title
BUG#25392280 - X PLUGIN RELEASES CONNECTIONS WHICH WERE NOT INITIALIZED WHEN VALIDATION OCCURS

- **SHA**: `ad1f8af4490c52319ddeff961990b559a679622c`
- **Author**: Lukasz Kotula
- **Date**: 2017-01-16T13:07:58.000+01:00
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
BUG#25392280 - X PLUGIN RELEASES CONNECTIONS WHICH WERE NOT INITIALIZED WHEN VALIDATION OCCURS

Description
===========
Race condition that occurs seldom disconnects a client before
the authentication process is finished, even the client has a lot time left.

Analyzis
========
Race condition occurs when ngs::Servers verification callback goes
through all connected clients and in mean time a new client is beeing accepted.
Accepting takes some CPU cycles to mark the client as accepted and in
mean time the verification callback checks the clients data. The data aren't
valid thus the ngs::Server tries to release the object.

RB: 15100
Reviewed by: Grzegorz Szwarc <grzegorz.szwarc@oracle.com>
Reviewed-by: Andrzej Religa <andrzej.religa@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/ad1f8af4490c52319ddeff961990b559a679622c