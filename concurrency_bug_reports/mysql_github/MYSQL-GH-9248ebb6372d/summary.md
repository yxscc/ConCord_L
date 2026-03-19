# MYSQL-GH-9248ebb6372d - MySQL GitHub Commit

## Title
Bug#35387076 ndb_desc_extra occasionally fails in PB2 due to content mismatch

- **SHA**: `9248ebb6372dbc1670de81848f7fd754c2baa26e`
- **Author**: Frazer Clement
- **Date**: 2023-05-30T16:42:39.000+01:00
- **Bug ID**: 35387076
- **Search Query**: data race

## Commit Message
```
Bug#35387076 ndb_desc_extra occasionally fails in PB2 due to content mismatch

Also fixing :
  Bug#35416104 ndb_read_local occasionally fails in PB2 due to timeout
  Bug#34944798 ndb_binlog.ndb_autodiscover3 fails sporadically in PB2
  Bug#34196275 ndb_desc_extra fails with missing hashmap
  Bug#34196250 Test metadata_immediate_sync can fail in PB2
  Bug#33809408 Failure of the ndb_restore_schema_partitions test
  Bug#32368395 NDB_DESC UTILITY CAN FAIL ON DEVBLD
  Bug#35433318 PB2: ndb_rpl.ndb_rpl_sync sporadically fails to create hashmap

Problem

  - Transporters will only deliver a subset of signals until communication
    is enabled - other signals are dropped
  - Therefore it is important to only send general signals after
    communication is enabled as otherwise they may be dropped.
  - API nodes should not receive API_REGCONF from a data node until
    after communication is enabled, so can use this as a 'safe to proceed'
    indicator.
  - However if an API_REGREQ signal is received by a data node while it
    is enabling communication then it will currently send an immediate
    API_REGCONF - before communication is enabled.
  - If the API then sends general signals to the data node these race
    with the ENABLE_COMREQ and there is a chance that these signals are
    dropped
  - This can result in high level timeout errors such as error 4008 from
    early post-API_REGCONF activities (getTable, getHashmap etc)

Solution
  - Add assertion to ensure that data nodes only send API_REGCONF when
    API is in correct state
  - Add test insertion to give coverage of 'slow' ENABLE_COMORD to bias
    the race
  - Add testcase testNdbApi -n TestSlowConnectEnable to show :
    i)   4008 type scenario with error insertion
    ii)  Assertion failure with error insertion + assertion
    iii) No problem with fix
  - Fix by not sending API_REGCONF when waiting for ENABLE_COMCONF.

Change-Id: I796d9e5cab04a6048afa3b08c2558667a59331f9
Change-Id: I93d39e55b2c10ead06b419b69f254b45f6ad0bde
Change-Id: I277bd1e0e984358ef4cba1f5143d8be707d84a25
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9248ebb6372dbc1670de81848f7fd754c2baa26e
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35387076