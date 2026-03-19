# MYSQL-GH-b52079e9e2f6 - MySQL GitHub Commit

## Title
Bug#29603018 TABLESPACE DOES NOT EXIST DURING UPGRADE

- **SHA**: `b52079e9e2f636fd8a28188a4dc7289492342f0d`
- **Author**: Arnab Ray
- **Date**: 2019-08-12T17:36:12.000+05:30
- **Bug ID**: 29603018
- **Search Query**: synchronization fix

## Commit Message
```
Bug#29603018 TABLESPACE DOES NOT EXIST DURING UPGRADE

Problem:
--------

The original issue i.e. the failing upgrade was fixed under
Bug#30113440 5.7 -> 8.0 INPLACE UPGRADE INCLUDING NDB TABLES FAILS.
However, there still existed a possibility of the same scenario
occurring where the tablespace wasn't created successfully in DD
during schema synchronization. This in turn resulted in the
subsequent synchronization of the disk data table failing

Fix:
----

While synchronizing disk data tables present in NDB Dictionary and
not in DD, the presence of the tablespace in DD is checked. If the
tablespace is missing, an attempt is made to install it in DD (in
effect a retry of the previously unsuccessful tablespace
synchronization) before the table is installed.

Note that this fix changes the behaviour for both "regular" disk
data table metadata synchronization as well as ones involving
metadata upgrade

Change-Id: Iee2f3199840d6a32c1a420b0d0ede1ed35a376ba
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b52079e9e2f636fd8a28188a4dc7289492342f0d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29603018