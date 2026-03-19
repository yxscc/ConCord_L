# MYSQL-GH-31800872bce2 - MySQL GitHub Commit

## Title
Bug#37329988 Debug Sync Facility documentation isn't linked properly

- **SHA**: `31800872bce2e4621f0a81949b0f4a5a348f09c1`
- **Author**: Marc Alff
- **Date**: 2025-09-23T13:59:29.000+02:00
- **Bug ID**: 37329988
- **Search Query**: synchronization fix

## Commit Message
```
Bug#37329988 Debug Sync Facility documentation isn't linked properly

In the doxygen documentation:
- the page PAGE_THREAD_SYNCHRONIZATION.html links to itself
- the documentation for DEBUG_SYNC exists but is hard to find.

This fix creates a proper doxygen page for the DEBUG_SYNC utility,
and adds it to the doxygen table of content.

The PAGE_THREAD_SYNCHRONIZATION.html page from the MTR manual
now refers to the DEBUG_SYNC page, as originally intended.

Change-Id: Id16d7a3925e945a2529b42bb58f93a057f35274d
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/31800872bce2e4621f0a81949b0f4a5a348f09c1
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37329988