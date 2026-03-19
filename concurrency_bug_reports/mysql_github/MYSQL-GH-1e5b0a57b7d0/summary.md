# MYSQL-GH-1e5b0a57b7d0 - MySQL GitHub Commit

## Title
Use boost::atomic instead of os_atomic_t

- **SHA**: `1e5b0a57b7d058c99295b48b1e9cf7655658fb9e`
- **Author**: Vasil Dimov
- **Date**: 2015-06-04T18:59:15.000+03:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Use boost::atomic instead of os_atomic_t

And remove the home grown os_atomic_t which was created solely to mimic
C++11's std::atomic which boost::atomic does better.

WL#7170 InnoDB buffer estimates for tables and indexes
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/1e5b0a57b7d058c99295b48b1e9cf7655658fb9e