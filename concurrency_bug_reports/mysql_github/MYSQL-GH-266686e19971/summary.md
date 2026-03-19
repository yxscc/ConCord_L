# MYSQL-GH-266686e19971 - MySQL GitHub Commit

## Title
Bug#36931007 routertest_component_socket_close sporadically hangs

- **SHA**: `266686e199714ca64105dd6aeb1bd021e8adc778`
- **Author**: Jan Kneschke
- **Date**: 2024-08-08T13:59:47.000+02:00
- **Bug ID**: 36931007
- **Search Query**: data race

## Commit Message
```
Bug#36931007 routertest_component_socket_close sporadically hangs

Running:

  $ routertest_component_socket_close --gtest_repeat=100

hangs sporadically in:

  FailToOpenROSocketAfterStartup.ROportTaken/*

Background
==========

Running the test in gdb shows that the test waits for the acceptor
thread to join() in the unlock():

  acceptor.close()

  // HANG: T1. worker doesn't join
  if (worker_.joinable()) worker_.join();

The .join() hangs as the acceptor-thread entered another accept()
that doesn't get interrupted.

Change
======

- added a tomb-stone "is_stopped_" which ensures that the acceptor
  thread doesn't enter another round in case it unlock() is called.
- moved the .close() of the acceptor after the .join() of the
  acceptor-thread to make it data-race-free
  (.close()/.native_handle()/.is_open())

Change-Id: I698b9b366d8e87aa42114473358e2be272ae9862
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/266686e199714ca64105dd6aeb1bd021e8adc778
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36931007