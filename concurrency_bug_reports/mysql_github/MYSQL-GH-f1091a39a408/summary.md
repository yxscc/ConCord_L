# MYSQL-GH-f1091a39a408 - MySQL GitHub Commit

## Title
Bug#26166852 TSAN: DATA RACE IN CLEANUP_INSTRUMENTS

- **SHA**: `f1091a39a4083278c3b91b3f2693b08d37c26b0d`
- **Author**: Tor Didriksen
- **Date**: 2017-05-30T14:30:29.000+02:00
- **Bug ID**: 26166852
- **Search Query**: data race

## Commit Message
```
Bug#26166852 TSAN: DATA RACE IN CLEANUP_INSTRUMENTS

TSAN reports cleanup/shutdown of performance schema.

Fix: use std::atomic<pointer> rather than raw pointer for
global_instr_class_memory_array

Change-Id: I2d0ec2633a35ab8813018c5c7dd8ee4e09c34cd5
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/f1091a39a4083278c3b91b3f2693b08d37c26b0d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=26166852