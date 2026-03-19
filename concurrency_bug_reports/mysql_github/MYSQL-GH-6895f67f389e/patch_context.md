# Patch Context: MYSQL-GH-6895f67f389e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6895f67f389e5be172aaa89157a459ec6f5748be

### Commit Message
```
[PATCH] Bug #29597249 TABLESPACE NOT SET IN DD::TABLE OBJECT DURING
 SYNCHRONIZATION

Post push fix: Update the result file of the ndb_print_backup_file
test. The new output includes the stored backup files added in the
original fix

Change-Id: I9e11aa32ef53407c157407ca9312d6eb3d271c6c
---
 mysql-test/suite/ndb/r/ndb_print_backup_file.result | 12 ++++++++++++
 1 file changed, 12 insertions(+)
```

### File: `mysql-test/suite/ndb/r/ndb_print_backup_file.result`

**Changed lines:**
```diff
+ndb_print_backup_file suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1-0.1.Data
+173 bytes in output
+ndb_print_backup_file suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1-0.2.Data
+173 bytes in output
+ndb_print_backup_file suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.1.ctl
+35918 bytes in output
+ndb_print_backup_file suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.1.log
+173 bytes in output
+ndb_print_backup_file suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.2.ctl
+35918 bytes in output
+ndb_print_backup_file suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.2.log
+173 bytes in output
```
