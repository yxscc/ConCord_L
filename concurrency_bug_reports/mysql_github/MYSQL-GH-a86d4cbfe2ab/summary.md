# MYSQL-GH-a86d4cbfe2ab - MySQL GitHub Commit

## Title
BUG#31069563: CORRUPTION MEMORY ON CONCURRENT STOP GROUP REPLICATION AND RECOVERY

- **SHA**: `a86d4cbfe2ab924bc741fdb1db9f784aeb663b00`
- **Author**: Anibal Pinto
- **Date**: 2020-04-02T11:34:45.000+02:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
BUG#31069563: CORRUPTION MEMORY ON CONCURRENT STOP GROUP REPLICATION AND RECOVERY

Recovery state transfer has a pointer for a member that will be the
donor on recovery.

Due the possible parallelism of recovery with a call to UNINSTALL GROUP
REPLICATION can produce strange behaviors.

Now we keep memory local on recovery state transfer to prevent access to
invalid memory.

RB: 24171
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a86d4cbfe2ab924bc741fdb1db9f784aeb663b00