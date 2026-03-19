# MYSQL-GH-d2742f14acb5 - MySQL GitHub Commit

## Title
BUG#34380370 truncate table not free mutex in some case

- **SHA**: `d2742f14acb582566942cef1b77f60ef7650ae56`
- **Author**: Gabor Buella
- **Date**: 2022-08-12T11:44:09.000+02:00
- **Bug ID**: N/A
- **Search Query**: mutex

## Commit Message
```
BUG#34380370 truncate table not free mutex in some case

release mutex on all return paths in truncate_t::truncate

Change-Id: I5aeee262503db191ced7773d2456bd32d7007c53
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/d2742f14acb582566942cef1b77f60ef7650ae56