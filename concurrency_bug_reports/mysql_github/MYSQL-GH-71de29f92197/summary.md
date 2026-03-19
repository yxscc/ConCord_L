# MYSQL-GH-71de29f92197 - MySQL GitHub Commit

## Title
Bug #28366531 "LOCK ORDER VIOLATION, OPEN_TABLE(), TABLE_SHARE::LOCK_HA_DATA - LOCK_TABLE_CACHE"

- **SHA**: `71de29f92197db9c71e5023858e171dcf9c2265a`
- **Author**: Dmitry Lenev
- **Date**: 2018-11-14T07:05:58.000+03:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
Bug #28366531 "LOCK ORDER VIOLATION, OPEN_TABLE(), TABLE_SHARE::LOCK_HA_DATA - LOCK_TABLE_CACHE"

Lock Order tool complained about different order of acquisition of
TABLE_SHARE::LOCK_ha_data and LOCK_table_cache locks in code
responsible for opening and closing InnoDB partitioned tables.

When open table instance was removed from Table Cache we have
acquired LOCK_table_cache lock first and then called ha_innopart::close()
method which acquired TABLE_SHARE::LOCK_ha_data lock. OTOH code
which is responsible for opening table/adding it to Table Cache
called ha_innopart::open() method which acquired TABLE_SHARE::LOCK_ha_data
and then in some cases tried to access Data Dictionary, which led
to access to Table Cache and LOCK_table_cache lock acquisition.

In theory such discrepancy order of lock acquisition could have led
to deadlock, although this was extremely unlikely in practice.

This patch solves the problem by changing ha_innopart::open() code
to temporarily release TABLE_SHARE::LOCK_ha_data when code which
might require Data Dictionary access is called.

There is no test case as the deadlock was hard to repeat (if possible
at all).
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/71de29f92197db9c71e5023858e171dcf9c2265a