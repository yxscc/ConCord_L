# MYSQL-GH-9cca5dded5e7 - MySQL GitHub Commit

## Title
BUG#37644518: Race condition on rpl_opt_tracker [Post-fix]

- **SHA**: `9cca5dded5e73e2cad598d44ff1124a496d5dc4a`
- **Author**: Nuno Carvalho
- **Date**: 2025-03-14T17:45:12.000+01:00
- **Bug ID**: N/A
- **Search Query**: race condition

## Commit Message
```
BUG#37644518: Race condition on rpl_opt_tracker [Post-fix]

Fix the compilation warning, escalated to error, on Windows:
```
sql\rpl_opt_tracker.cc(122,1):
error C2220: the following warning is treated as an error
sql\rpl_opt_tracker.cc(113):
warning C26417: Shared pointer parameter 'service_guard' is passed
by reference and not reset or reassigned. Use T* or T& instead
(r.35).
```

To solve the above issue, made the parameter `service_guard`
constant.

Change-Id: Ia4509fd72fe2478abf8465225a7e921dea5a2680
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9cca5dded5e73e2cad598d44ff1124a496d5dc4a