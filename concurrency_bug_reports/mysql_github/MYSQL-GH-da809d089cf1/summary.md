# MYSQL-GH-da809d089cf1 - MySQL GitHub Commit

## Title
Bug#35936421: Fix clang-tidy warnings for sql/debug_lock_order.cc

- **SHA**: `da809d089cf14d8476fc97102ae1fc5dcf9fdc01`
- **Author**: Miroslav Rajcic
- **Date**: 2023-10-23T09:15:10.000+02:00
- **Bug ID**: 35936421
- **Search Query**: lock order

## Commit Message
```
Bug#35936421: Fix clang-tidy warnings for sql/debug_lock_order.cc

The focus of the bug is to fix warnings (as many as possible) reported by clang-tidy tool, on a single file only (sql/debug_lock_order.cc).
All reported issues are minor, but they add to the overall volume of clang-tidy issues reported on the product.

Examples of issues being fixed:
- replace empty constructors/destructors with "= default;"
sql/debug_lock_order.cc:1802:11: warning: use '= default' to define a trivial destructor [hicpp-use-equals-default,modernize-use-equals-default]
  virtual ~LO_class() {}
          ^           ~~
                      = default;

- different parameter names in declaration vs definition:
sql/debug_lock_order.cc:2004:8: note: differing parameters are named here: ('new_cond'), in definition: ('new_lock')
  void check_cond(LO_thread *thread, const LO_lock *old_lock,

- virtual keyword is redundant if override keyword also used:
/mnt/c/temp/git/mysql/sql/debug_lock_order.cc:2198:11: warning: 'virtual' is redundant since the function is already declared 'override' [hicpp-use-override,modernize-use-override]
  virtual ~LO_mutex_class() override;
  ~~~~~~~~^

- use "auto" to avoid writing same type twice in the same line:
sql/debug_lock_order.cc:2455:5: warning: use auto when initializing with a cast to avoid duplicating the type name [hicpp-use-auto,modernize-use-auto]
    LO_rwlock_proxy *proxy = reinterpret_cast<LO_rwlock_proxy *>(psi);
    ^~~~~~~~~~~~~~~
    auto

- mark single-argument constructors "explicit" to avoid unintentional conversions:
sql/debug_lock_order.cc:2459:3: warning: single-argument constructors must be marked explicit to avoid unintentional implicit conversions [google-explicit-constructor,hicpp-explicit-conversions]
  LO_rwlock(const LO_rwlock_class *klass) : m_class(klass), m_chain(nullptr) {
  ^
  explicit

- simplify boolean expressions:
sql/debug_lock_order.cc:3761:39: warning: redundant boolean literal supplied to boolean operator [readability-simplify-boolean-expr]
          if (n2->m_scc.m_on_stack == true) {
              ~~~~~~~~~~~~~~~~~~~~~~~~^~~~
              n2->m_scc.m_on_stack

Change-Id: Ia2cb268e41fdbf8ce20e1836afbcee914cb4a396
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/da809d089cf14d8476fc97102ae1fc5dcf9fdc01
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35936421