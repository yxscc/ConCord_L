# MYSQL-GH-918736d8bdcc - MySQL GitHub Commit

## Title
Bug #16207700 : PURGE DOES NOT ALWAYS RUN INTO COMPLETION

- **SHA**: `918736d8bdcce951e2f02fe0fa6fab7bdf007275`
- **Author**: Yasufumi Kinoshita
- **Date**: 2013-02-26T19:30:55.000+09:00
- **Bug ID**: N/A
- **Search Query**: data race

## Commit Message
```
Bug #16207700 : PURGE DOES NOT ALWAYS RUN INTO COMPLETION

Fixes race condition for rare opportunity not to wake the purge thread up.
It was not so serious for users, no lost of data, nothing for performance.
The problem only affect for accurate testing around purge.

rb#2036 approved by Sunny.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/918736d8bdcce951e2f02fe0fa6fab7bdf007275