# MYSQL-GH-f14d2bfcaa22 - MySQL GitHub Commit

## Title
part of WL#6347 InnoDB: Index level compression stats

- **SHA**: `f14d2bfcaa224f26b9e7313d13cabd1da2256358`
- **Author**: Vasil Dimov
- **Date**: 2012-08-10T10:52:51.000+03:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
part of WL#6347 InnoDB: Index level compression stats

Protect access to the per index stats container with a mutex. We choose to
use a mutex instead of rwlock because the performance critical part is in
page_zip_compress() and page_zip_decompress() where we need write access.
So a rwlock would not increase the concurrency of the performance critical
code but it is slower to acquire than a mutex.

Hide "map<index_id_t, page_zip_stat_t>" behind a typedef.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/f14d2bfcaa224f26b9e7313d13cabd1da2256358