# MYSQL-GH-c846b4877e2f - MySQL GitHub Commit

## Title
Bug#37885940 Race condition in POST and PUT, MRS Optimizations

- **SHA**: `c846b4877e2fedfbcfce82db29414a816d76a1da`
- **Author**: Alfredo Kojima
- **Date**: 2025-04-14T20:01:50.000-07:00
- **Bug ID**: 37885940
- **Search Query**: race condition

## Commit Message
```
Bug#37885940 Race condition in POST and PUT, MRS Optimizations

- Moved SELECT issued after a POST/PUT update in the same transaction as the
update itself
- Replaced SELECT LAST_INSERT_ID() call on insert with
session->last_insert_id()
- Use regular transaction type instead of CONSISTENT SNAPSHOT, which was
overkill, to reduce overhead.

Change-Id: Ibfd56e2ee88909ba375beb75035ddea1319e6545
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c846b4877e2fedfbcfce82db29414a816d76a1da
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37885940