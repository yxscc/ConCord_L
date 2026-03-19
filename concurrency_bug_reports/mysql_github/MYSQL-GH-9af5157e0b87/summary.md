# MYSQL-GH-9af5157e0b87 - MySQL GitHub Commit

## Title
Bug#32252345 suppress std::ctype::narrow for TSAN

- **SHA**: `9af5157e0b877633df057e1bef18cd3454dd5de9`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:37:03.000+01:00
- **Bug ID**: 32252345
- **Search Query**: data race

## Commit Message
```
Bug#32252345 suppress std::ctype::narrow for TSAN

Problem
=======

Running router's tests with thread sanitizer reports a data race in
std::ctype::narrow when using libstdc++.

$ cmake -DWITH_TSAN=1
$ cmake --build .
$ ctest -R routertest_component_

Change
======

- suppress reports about data races in external libraries.

RB: 25619
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9af5157e0b877633df057e1bef18cd3454dd5de9
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252345