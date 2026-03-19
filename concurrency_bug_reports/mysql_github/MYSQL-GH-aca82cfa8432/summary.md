# MYSQL-GH-aca82cfa8432 - MySQL GitHub Commit

## Title
A couple of fixes to address issues found by Michael:

- **SHA**: `aca82cfa843222311d68e91482adf6fd7bc54f37`
- **Author**: Jimmy Yang
- **Date**: 2011-07-15T05:05:29.000-07:00
- **Bug ID**: N/A
- **Search Query**: synchronization fix

## Commit Message
```
A couple of fixes to address issues found by Michael:
1) Initialized local variable "new_primary" in add_index() as error condition
could jump before its value was assigned.
2) Enhance synchronization at the last step FTS cache sync at server shutdown
time
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/aca82cfa843222311d68e91482adf6fd7bc54f37