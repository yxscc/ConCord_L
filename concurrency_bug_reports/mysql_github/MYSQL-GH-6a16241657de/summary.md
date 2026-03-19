# MYSQL-GH-6a16241657de - MySQL GitHub Commit

## Title
BUG#37644518: Race condition on rpl_opt_tracker

- **SHA**: `6a16241657de3401d3b76a23c203918a2ea63e77`
- **Author**: Nuno Carvalho
- **Date**: 2025-03-13T12:06:38.000+01:00
- **Bug ID**: N/A
- **Search Query**: race condition

## Commit Message
```
BUG#37644518: Race condition on rpl_opt_tracker

A race condition was found on `Rpl_opt_tracker` that can make
instance pointers invalid.
The scenario is:
1) `Rpl_opt_tracker::worker()` calls
   `acquire_option_tracker_service()`;
2) Concurrently `Rpl_opt_tracker::track_replication_replica()` is
   called, which calls `acquire_option_tracker_service()` again and
   then calls `release_option_tracker_service()`.
This results in one service reference lost,
`m_option_tracker_handle` is overridden, and the invalidation of
`m_option_tracker_service`, which will cause a server error on the
next steps of `Rpl_opt_tracker::worker()`.

To solve the above issue, the helper methods were refactored to use
a guard that handles the service acquire/release on the methods that
interact with the service.

Change-Id: I433d4ef0009b33ac2319943a4defd9ec22d89a23
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6a16241657de3401d3b76a23c203918a2ea63e77