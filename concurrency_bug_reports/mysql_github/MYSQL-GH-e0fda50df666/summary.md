# MYSQL-GH-e0fda50df666 - MySQL GitHub Commit

## Title
Bug #25959028: REPLACE MY_ATOMIC WITH C++11 STD::ATOMIC

- **SHA**: `e0fda50df6661e53878559b48b1d4ec3b1eff0db`
- **Author**: Steinar H. Gunderson
- **Date**: 2017-04-26T10:40:49.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Bug #25959028: REPLACE MY_ATOMIC WITH C++11 STD::ATOMIC

Replace all use of my_atomic_* with C++11 std::atomic, and remove the old
my_atomic files.

Change-Id: Ib5b560b770b22dcd0a68caebefcc6647907c5d68
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e0fda50df6661e53878559b48b1d4ec3b1eff0db