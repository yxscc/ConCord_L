# MYSQL-GH-53289737e70d - MySQL GitHub Commit

## Title
Bug#37183999: UBSan error on Rpl_commit_order_queue_test.Simulate_mts

- **SHA**: `53289737e70d2c2c05339b25ab5b8b3c33ee7f14`
- **Author**: Lukasz Gniadzik
- **Date**: 2025-03-17T13:52:24.000+01:00
- **Bug ID**: 37183999
- **Search Query**: atomicity

## Commit Message
```
Bug#37183999: UBSan error on Rpl_commit_order_queue_test.Simulate_mts

Description:
------------

The UBSan reports "load of value 16, which is not a valid
value for type 'bool'" error when running
|Rpl_commit_order_queue_test.Simulate_mts| test.

Analysis:
---------

The undefined behaviour identified by UBSan is caused by using
test()/test_and_set() methods on default constructed
std::atomic_flag object as in this case it has undeterminate
initial value (until C++20).

Fix:
----

Although it is possible to fix this issue and continue using
std::atomic_flag in the problematic unit test, there is no
strong reason to prefer it over std::atomic<bool> in that
place. Switching to std::atomic<bool> simplifies the test code
and improves readability.

As a result, all instances of std::atomic_flag have been
replaced with std::atomic<bool>, ensuring that code no longer
accesses uninitialized variables.

Additionally, the missing code formatting has been applied in a
couple of places, within the same test file.

Change-Id: I4ed03bb6633d61afb7a842f9ea37e7578c42e71a
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/53289737e70d2c2c05339b25ab5b8b3c33ee7f14
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37183999