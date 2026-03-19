# MYSQL-GH-206b7bdbc114 - MySQL GitHub Commit

## Title
Merge remote-tracking branch 'myrepo/mysql-trunk' into mysql-trunk-wl7170

- **SHA**: `206b7bdbc114e7505fb52d8349a4433be22caf48`
- **Author**: Vasil Dimov
- **Date**: 2015-07-13T19:17:19.000+03:00
- **Bug ID**: 21383284
- **Search Query**: thread safety

## Commit Message
```
Merge remote-tracking branch 'myrepo/mysql-trunk' into mysql-trunk-wl7170

* myrepo/mysql-trunk:
  BUG#21389101 ST_GEOMFROMGEOJSON: STACK OVERFLOW IN RAPIDJSON::GENERICREADER
  Bug#21383284: ASSERTION IN SELECT_LEX::SETUP_CONDS
  BUG#21303289  Removed sqlbench leftover in deb platform pkg src
  BUG#21434004   UBUNTU 15.04 REPO PACKAGES DO NOT CONTAIN ESSENTIAL SCRIPT LIKE MYSQLD_SAFE list of files being re-installed in server pkg: +usr/bin/mysqlbinlog +usr/bin/mysqld_multi +usr/bin/mysqld_safe
  Remove MCP_GLOBAL_SCHEMA_LOCK patch
  Fix syntax error in ndbinfo_sql.cpp
  Fixed mysql_ssl_rsa_setup test failing on Windows after pushing bug fix for bug#21025377
  BUG#21280816 CONNECTION PERFORMANCE REGRESSION TEST HANGS SYSBENCH
  Keep ndbinfo_sql.ccp in sync with mysql_system_tables.sql
  Remove unintentional change in variables-big.test
  Bug #20168526 YASSL: CORRUPT SSL-KEY CRASHES CLIENT
  Version change in d/changelog for DEB pkg src 5.7.9+ are non-rc releases
  - Bug#21407023: DISABLING AHI SHOULD AVOID TAKING AHI LATCH   Currently if AHI is disabled check for it was protected by AHI latch which   caused latch overhead even though the feature is not adding any value.
  Bug#21429471 - COMMUNITY/COMMERCIAL EL7 UPDATE FAILING WHEN MARIADB-BENCH.X86_64 INSTALLED
  Bug #20728894: MEMORY LEAK IN ADD_DERIVED_KEY()
  Bug #21056907: CONTENTS OF NOT REQUESTED CHAR/VARCHAR                COLUMN ARE REVEALED
  Bug #20777016: DELETE CHECKS PRIVILEGES ON THE WRONG                DATABASE WHEN USING TABLE ALIASES
  Bug #18636874	PASSWORD VALIDATE PLUGIN: DICTIONARY CHECK MISBEHAVES WITH GOOD HEX INPUT
  WL#7254 Audit API extensions
  Bug#21374104 SETUP_TIMERS INITIALIZATION ASSUMES CYCLE TIMER IS ALWAYS AVAILABLE
  Bug #20087571: 5.7 EASILY HITS ERROR 1436 (HY000): THREAD STACK OVERRUN ERRORS ON MANY EXPR'S
  Bug#21383896 DECIMAL FIELD TAKES IN VALUES FROM OTHER FIELDS
  Bug#21153489 VALGRIND ERRORS IN ITEM_BOOL_FUNC2::IS_NULL LEAD TO CRASH LATER
  Fix syntax errors in 16node-tests.txt and upgrade-tests.txt
  Bug#21337139 ATRT SILENTLY STOPS TESTING AT FIRST SYNTAX ERROR IN TEST CASE FILE
  Fix a compilation error after bc098885
  Bug#21338012 MTR MANUAL-GDB OPTION DOES NOT WORK
  Bug #21280801: VERSION TOKEN LOCKING DOES NOT WORK
  BUG#21421471 LICENSE HEADERS MISSING IN FILES
  Bug#21300774 ASSERT `!INIT_FTFUNCS(THD, SELECT_LEX)` IN JOIN::RESET AT SQL/SQL_SELECT.CC:874
  Bug#21300774 ASSERT `!INIT_FTFUNCS(THD, SELECT_LEX)` IN JOIN::RESET AT SQL/SQL_SELECT.CC:874
  Bug #18871046 SET NUMA MEMPOLICY FOR OPTIMUM MYSQLD PERFORMANCE
  BUG#20074353 HANDLE_FATAL_SIGNAL (SIG=11) IN MY_B_WRITE | MYSYS/MF_IOCACHE.C:1597
  Bug #18871046 SET NUMA MEMPOLICY FOR OPTIMUM MYSQLD PERFORMANCE
  Addendum 2 to bug #21034322: removed the max test due to it being different for different OSes
  Follow up fix for WL#8149 change, fix create_thd() issue and test mismatches
  Merge WL#8149 related worklogs to mysql-trunk
  Bug#21271736 UNITTEST UT0CRC32-T HANGS ON SOLARIS 10 SPARC
  B
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/206b7bdbc114e7505fb52d8349a4433be22caf48
- MySQL Bug: https://bugs.mysql.com/bug.php?id=21383284