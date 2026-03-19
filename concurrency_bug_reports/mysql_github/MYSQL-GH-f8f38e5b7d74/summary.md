# MYSQL-GH-f8f38e5b7d74 - MySQL GitHub Commit

## Title
Bug#33944595 BUILD BREAK WHEN USING WITH_LOCK_ORDER

- **SHA**: `f8f38e5b7d7425b69b235657bdf24eef03185a2f`
- **Author**: Marc Alff
- **Date**: 2022-03-10T11:39:08.000+01:00
- **Bug ID**: 33944595
- **Search Query**: lock order

## Commit Message
```
Bug#33944595 BUILD BREAK WHEN USING WITH_LOCK_ORDER

Problem
=======

With building -DWITH_LOCK_ORDER,
the build fails.

Root cause
==========

File storage/perfschema/pfs_name.h
does not follow "include what you use" principles.

It uses memcpy, so should include string.h

The regular build works by side effect,
but the WITH_LOCK_ORDER build fails.

Fix
===

Added the missing header in pfs_name.h,
to fix the build.

Adjusted LO_MAX_MUTEX_CLASS,
to fix the runtime execution,
as more instruments are present in the code.

Tested both a regular build and a lock order build.

Tested mtr --mem --lock_order.cycle,
to make sure the tool works.

Change-Id: If5afbb5281d4ea92b25a859e5e3c178241f99eb5
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/f8f38e5b7d7425b69b235657bdf24eef03185a2f
- MySQL Bug: https://bugs.mysql.com/bug.php?id=33944595