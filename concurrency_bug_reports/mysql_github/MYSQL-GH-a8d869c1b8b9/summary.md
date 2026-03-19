# MYSQL-GH-a8d869c1b8b9 - MySQL GitHub Commit

## Title
Bug#27880478 - DATA RACES IN MEB

- **SHA**: `a8d869c1b8b979990be07d580a6a9cc0ff019d8b`
- **Author**: Pekka Lampio
- **Date**: 2018-10-31T18:36:06.000+02:00
- **Bug ID**: 27880478
- **Search Query**: data race

## Commit Message
```
Bug#27880478 - DATA RACES IN MEB

The Thread Sanitizer of the GNU C/C++ compiler reported data races in
MEB during the execution of MTR tests invoking mysqlbackup. A data
race occurs when reading and writing of a variable (or a memory
location) by multiple threads yields different results depending on the
timing of the threads.

The Thread Sanitizer reports all data race conditions, but only some
of them are real bugs. A data race condition allows different execution
orders, but if all the possible executions yield a correct result,
then the data race condition is not a bug.

This patch removes the race conditions by adding new critical sections
in the MEB code for accessing variables shared by multiple threads.
The new critical sections are implemented either with the existing
mutexes or by introducing new mutexes for the new critical sections.
All the new critical sections are created by enclosing a segment of
existing code with mutex lock() and unlock() calls.

This patch does not change the functionality or printouts of MEB in
any way. The only goal of this patch is to remove all warnings given
by the Thread Sanitizer when the MTR tests of the meb suite are run
with mysqlbackup built with TSAN=1.

Review: 20472
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a8d869c1b8b979990be07d580a6a9cc0ff019d8b
- MySQL Bug: https://bugs.mysql.com/bug.php?id=27880478