# MYSQL-GH-c486d4da9895 - MySQL GitHub Commit

## Title
Fix bit-rot left by the multiple buffer pools patch.

- **SHA**: `c486d4da989502377996027b61330c4314fcfdf7`
- **Author**: Marko Mäkelä
- **Date**: 2010-10-20T14:46:28.000+03:00
- **Bug ID**: N/A
- **Search Query**: mutex

## Commit Message
```
Fix bit-rot left by the multiple buffer pools patch.

Rename buf_pool_watch, buf_pool_mutex, buf_pool_zip_mutex
to buf_pool->watch, buf_pool->mutex, buf_pool->zip_mutex
in comments. Refer to buf_pool->flush_list_mutex instead of
flush_list_mutex.

Remove obsolete declarations of buf_pool_mutex and buf_pool_zip_mutex.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c486d4da989502377996027b61330c4314fcfdf7