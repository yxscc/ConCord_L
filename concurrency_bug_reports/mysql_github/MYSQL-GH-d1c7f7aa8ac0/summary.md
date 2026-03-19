# MYSQL-GH-d1c7f7aa8ac0 - MySQL GitHub Commit

## Title
Bug#29719713 LOCK_ORDER SYSTEM VARIABLES INVISIBLE TO SHOW VARIABLES

- **SHA**: `d1c7f7aa8ac0aa4a045686966b803c95d920740a`
- **Author**: Marc Alff
- **Date**: 2019-05-06T14:41:47.000+02:00
- **Bug ID**: 29719713
- **Search Query**: lock order

## Commit Message
```
Bug#29719713 LOCK_ORDER SYSTEM VARIABLES INVISIBLE TO SHOW VARIABLES

When building WITH_LOCK_ORDER,
the output of SHOW VARIABLES did not show the following variables:
- lock-order-dependencies
- lock-order-extra-dependencies
- lock-order-output-directory

The root cause is the use of flag NOT_VISIBLE when defining
the variables, which is not justified.

The fix is to remove the NOT_VISIBLE flag in
the system variables definition.

Approved by: Chris Powers <chris.powers@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/d1c7f7aa8ac0aa4a045686966b803c95d920740a
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29719713