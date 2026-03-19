# MYSQL-GH-a0c474d1a19b - MySQL GitHub Commit

## Title
Bug#30627292 NDB METADATA SYNC FAILS TO SYNC TABLES BELONGING TO DETECTED SCHEMA

- **SHA**: `a0c474d1a19be2bdf4bdad9a32e0f519c026263a`
- **Author**: Arnab Ray
- **Date**: 2019-12-06T15:17:44.000+05:30
- **Bug ID**: 30627292
- **Search Query**: synchronization fix

## Commit Message
```
Bug#30627292 NDB METADATA SYNC FAILS TO SYNC TABLES BELONGING TO DETECTED SCHEMA

Problem:
--------

The ndb_metadata_sync system variable is set by the user to trigger
synchronization of metadata between the DD of a MySQL server and NDB
Dictionary. It is designed to detect and synchronize mismatches in terms of
logfile groups, tablespaces, schemata, and tables.

When the user triggers a sync using the above variable, the change monitor
thread enters a phase of continuous detection submitting objects to the binlog
thread for synchronization. It eventually stalls itself when it determines
that there are no more mismatches and waits until the binlog thread has made
its way through the queue of objects to be synchronized. The ndb_metadata_sync
variable was flipped when all objects in the afore-mentioned queue were
processed.

One scenario involving the detection of schema not present in the DD but
currently being used in the NDB Dictionary sometimes led to the variable
being flipped before the tables belonging to the schema were successfully
synchronized. This is due to the fact that tables belonging to "detected"
schema can only be detected as mismatches themselves when the schema
is created in the DD of the MySQL server. The timing of this synchronization
by the binlog thread is asynchronous by design.

Fix:
----

The fix is to essentially delay the flipping of the ndb_metadata_sync
variable. After the first instance of all objects in the queue being
processed is detected, the change monitor thread embarks on at least one
more detection and synchronization cycle. These cycles are repeated until
it is ascertained that the entire queue has been processed for a second
time.

Change-Id: Ib2395f84c5516c003d57a2339591352b15ce3a2e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a0c474d1a19be2bdf4bdad9a32e0f519c026263a
- MySQL Bug: https://bugs.mysql.com/bug.php?id=30627292