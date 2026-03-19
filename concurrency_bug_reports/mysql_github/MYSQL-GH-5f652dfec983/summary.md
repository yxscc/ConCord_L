# MYSQL-GH-5f652dfec983 - MySQL GitHub Commit

## Title
Bug #26299705	ASSERTION FAILURE: TRX0I_S.CC:1003 FOR FETCH_DATA_INTO_CACHE_LOW

- **SHA**: `5f652dfec983e5b3665a3bbc2c1c4d6f828ca327`
- **Author**: Thirunarayanan Balathandayuthapani
- **Date**: 2017-09-25T10:49:53.000+05:30
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
Bug #26299705	ASSERTION FAILURE: TRX0I_S.CC:1003 FOR FETCH_DATA_INTO_CACHE_LOW

Problem:
=======
	Race condition while checking the transaction state without
transaction mutex for information schema query.

Solution:
========
	Access the state after taking transaction mutex.

Reviewed-by: Bin Su <bin.x.su@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/5f652dfec983e5b3665a3bbc2c1c4d6f828ca327