# MYSQL-GH-8d902f6f15be - MySQL GitHub Commit

## Title
Bug#37366607 	InnoDB: Simulated AIO handler is slow on older platforms on higher IO throughput

- **SHA**: `8d902f6f15be8d566e3ce06db6742a4b218168dc`
- **Author**: Marcin Babij
- **Date**: 2024-12-10T14:35:37.000+01:00
- **Bug ID**: 37366607
- **Search Query**: mutex

## Commit Message
```
Bug#37366607 	InnoDB: Simulated AIO handler is slow on older platforms on higher IO throughput

Symptom:
During high volume of AIO operations when Simulated AIO is used, the performance of IO is greatly decreased.

Root cause:
The `os_aio_simulated_handler` calls `SimulatedAIOHandler::select()` which indirectly calls `select_if_older()` which uses `std::chrono::steady_clock::now()` repeatedly for each of reserved slots, when
selecting a next IO to execute. On older platforms the `std::chrono::steady_clock::now()` causes a costly syscall, and as the `SimulatedAIOHandler::select()` is executed under the AIO::m_mutex, this greatly
reduces the IO concurrency and thus throughput.

Fix:
The `std::chrono::steady_clock::now()` is called once per `SimulatedAIOHandler::select()` call, before grabbing the AIO mutex.

Change-Id: Ifa8eabd43431ca3e537782ceb97a8b8705f3a1ec
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8d902f6f15be8d566e3ce06db6742a4b218168dc
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37366607