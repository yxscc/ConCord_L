# MYSQL-GH-9413d6582f1c - MySQL GitHub Commit

## Title
Bug #34827945 FetchWholeTopologyConnections fails randomly

- **SHA**: `9413d6582f1c84be78814e4d2f70bc32fed664ec`
- **Author**: Andrzej Religa
- **Date**: 2022-11-23T10:45:44.000+01:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Bug #34827945 FetchWholeTopologyConnections fails randomly

TSAN complains about the concurrent r/w access to the fetch_whole_topology_
boolean flag.
When this is addressed the test still sometimes fails because it does not
wait long enough for the call to fetch_whole_topology() to porpage before
doing the checks that rely on that.

This patch makes the fetch_whole_topology_ flag atomic.
It also fixes the test to wait long enough after the fetch_whole_topology()
call to cover worst timing cases.

Change-Id: I8c6d02624f5585abb865ad9b513a1d7c898d0b2b
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9413d6582f1c84be78814e4d2f70bc32fed664ec