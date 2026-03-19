# MYSQL-GH-11f719dd665e - MySQL GitHub Commit

## Title
Bug#36554026 Ndb : optimized_node_selection control and behaviour issues

- **SHA**: `11f719dd665e20484b8f082cdccfcac8fe7a62aa`
- **Author**: Frazer Clement
- **Date**: 2024-05-29T15:27:03.000+01:00
- **Bug ID**: 36554026
- **Search Query**: thread safety

## Commit Message
```
Bug#36554026 Ndb : optimized_node_selection control and behaviour issues

Extend testing of the ndb_optimized_node_selection variable in
MySQL Server, and fix a few issues.

ndb_optimized_node_selection MTR test is extended to give some
coverage of :
 - Table types : Read Primary, Read Backup, Fully Replicated
 - O_N_S variants : 0,1,2,3

Surfaced issues :

 - Reading and Setting optimized_node_selection option on
   (one of) the ndb_cluster_connection objects and/or on
   the session's Ndb object with implications for thread
   safety, testability, behaviour
 - Two Round-robin unhinted transaction issues :
   - Proximity ignoring Round-robin algorithm logic error
     resulting in imbalance.
   - Proximity info used in some cases even when
     optimized_node_selection is disabled.

Changes
 - Avoid setting/clearing ndb_cluster_connection
   optimized_node_selection value
   - Rename the variable to indicate that it's a
     connection default
   - Modify NdbApi level code to consistently use
     the Ndb session object's value for decisions
   - Modify ha_ndbcluster code to consistently set
     the Ndb object's optimized_node_selection value
     prior to starting a transaction

 - Fix Round-robin bugs.

Change-Id: I7205837bc3672110490d23c2470a95a963237e3d
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/11f719dd665e20484b8f082cdccfcac8fe7a62aa
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36554026