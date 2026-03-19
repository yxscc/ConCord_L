# MYSQL-GH-21e946ff1f6f - MySQL GitHub Commit

## Title
Bug #33601434   InnoDB: AHI-related fields n_fields, n_bytes, left_side should be atomically set

- **SHA**: `21e946ff1f6f8993f2667c2314dac7fbb5b7773b`
- **Author**: Tor Didriksen
- **Date**: 2022-08-15T14:32:44.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Bug #33601434   InnoDB: AHI-related fields n_fields, n_bytes, left_side should be atomically set

Post-push fix for broken Clang build

ld.lld: error: undefined symbol: __atomic_store
>>> referenced by atomic:243 (/bin/../lib/gcc/x86_64-linux-gnu/9/../../../../include/c++/9/atomic:243)
buf0buf.cc.o:(std::atomic<btr_search_prefix_info_t>::store(btr_search_prefix_info_t, std::memory_order))
in archive ../storage/innobase/libinnobase.a

Note that the fix requires the package 'libatomic' or 'libatomic1'
or 'libatomic-static' (depending on Linux variant) to be installed.

Also fix -Wdeprecated-copy-with-user-provided-dtor in a unit test.

Change-Id: I9173bdc11d10f9af9981f99e8790633c62bebd58
(cherry picked from commit 2614274f1d742140d23cd471dad6abe47caff6ce)
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/21e946ff1f6f8993f2667c2314dac7fbb5b7773b