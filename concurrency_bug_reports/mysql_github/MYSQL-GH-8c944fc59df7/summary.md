# MYSQL-GH-8c944fc59df7 - MySQL GitHub Commit

## Title
Bug#35037114 Server crash in old_index != nullptr at my_server_abort

- **SHA**: `8c944fc59df74eb923f6a75a0dc2d78922ad4783`
- **Author**: Ramakrishnan Kamalakannan
- **Date**: 2023-08-18T08:49:34.000+02:00
- **Bug ID**: 35037114
- **Search Query**: mutex

## Commit Message
```
Bug#35037114 Server crash in old_index != nullptr at my_server_abort

Issue:
  When clearing AHI index from all pages of the buffer pool, the block
  state may change to BUF_BLOCK_MEMORY before acquiring the block mutex.
  In these cases the AHI index will be null, and we must skip this block
  and go to the next instead of trying to make it null using
  btr_search_set_block_not_cached function.

Fix:
  Continue to next block after asserting that AHI index is null for
  blocks in other state (state other than BUF_BLOCK_FILE_PAGE and
  BUF_BLOCK_REMOVE_HASH).

Background:
  As indicated by AHI index's documentation, index may be modified to
  nullptr if btr_search_enabled is false and block is held in private in
  BUF_BLOCK_REMOVE_HASH state in buf_LRU_free_page(). This is what has
  happended in this scenario.

Change-Id: Ib0d07b1b1bf13c4cb8872bc06b97e95d86b74c40
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8c944fc59df74eb923f6a75a0dc2d78922ad4783
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35037114