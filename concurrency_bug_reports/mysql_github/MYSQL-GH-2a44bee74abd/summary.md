# MYSQL-GH-2a44bee74abd - MySQL GitHub Commit

## Title
Protect the access to stat_n_diff_key_vals[] and stat_n_sample_sizes[]

- **SHA**: `2a44bee74abdaff6a26b1bf5a688e232844f3c3d`
- **Author**: Vasil Dimov
- **Date**: 2010-05-11T23:36:38.000+03:00
- **Bug ID**: 53046
- **Search Query**: concurrent access

## Commit Message
```
Protect the access to stat_n_diff_key_vals[] and stat_n_sample_sizes[]
members of dict_index_t with the dict_index_stat_mutex_enter() call.

This is a propagation of the fix of
Bug#53046 dict_update_statistics_low can still be run concurrently on same table
onto the persistent stats feature.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/2a44bee74abdaff6a26b1bf5a688e232844f3c3d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=53046