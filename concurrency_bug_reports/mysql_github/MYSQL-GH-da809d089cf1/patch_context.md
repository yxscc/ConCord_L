# Patch Context: MYSQL-GH-da809d089cf1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/da809d089cf14d8476fc97102ae1fc5dcf9fdc01

### Commit Message
```
[PATCH] Bug#35936421: Fix clang-tidy warnings for
 sql/debug_lock_order.cc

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
sql/debug_lock_order.cc:3761:39: warning: redundant boolean literal supplied to boolean operator [
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
-  virtual ~LO_class() {}
+  virtual ~LO_class() = default;
-  virtual ~LO_node() {}
+  virtual ~LO_node() = default;
-                  const LO_cond_wait *new_cond);
+                  const LO_cond_wait *new_lock);
-  void compute_scc_girth(int iter_scc, const SCC_visitor *v);
+  void compute_scc_girth(int number_of_scc, const SCC_visitor *v);
-  LO_thread(const LO_thread_class *klass)
+  explicit LO_thread(const LO_thread_class *klass)
-  virtual ~LO_mutex_class() override;
+  ~LO_mutex_class() override;
-  virtual unsigned int get_unified_key() const override {
+  unsigned int get_unified_key() const override {
-  virtual void add_to_graph(LO_graph *g) const override;
+  void add_to_graph(LO_graph *g) const override;
-  virtual LO_node *get_state_node_by_name(const char *name) const override;
+  LO_node *get_state_node_by_name(const char *name) const override;
-  virtual LO_node *get_operation_node_by_name(
-      bool recursive, const char *state, const char *operation) const override;
+  LO_node *get_operation_node_by_name(bool recursive, const char *state,
+                                      const char *operation) const override;
-    LO_mutex *lo = reinterpret_cast<LO_mutex *>(psi);
+    auto *lo = reinterpret_cast<LO_mutex *>(psi);
-  LO_mutex(const LO_mutex_class *klass)
+  explicit LO_mutex(const LO_mutex_class *klass)
-  ~LO_mutex() {}
+  ~LO_mutex() = default;
-  ~LO_mutex_locker() {}
+  ~LO_mutex_locker() = default;
-  ~LO_mutex_lock() override {}
+  ~LO_mutex_lock() override = default;
-  virtual const char *get_class_name() const override;
+  const char *get_class_name() const override;
-  virtual LO_node *get_state_node() const override;
+  LO_node *get_state_node() const override;
-  virtual const char *get_state_name() const override;
+  const char *get_state_name() const override;
-  virtual ~LO_rwlock_class() override;
+  ~LO_rwlock_class() override;
-  virtual unsigned int get_unified_key() const override {
+  unsigned int get_unified_key() const override {
-  virtual LO_node *get_state_node_by_name(const char *name) const override;
-  virtual LO_node *get_operation_node_by_name(
-      bool recursive, const char *state, const char *operation) const override;
+  LO_node *get_state_node_by_name(const char *name) const override;
+  LO_node *get_operation_node_by_name(bool recursive, const char *state,
+                                      const char *operation) const override;
-  virtual void add_to_graph(LO_graph *g) const override = 0;
+  void add_to_graph(LO_graph *g) const override = 0;
... (truncated)
```

### File: `sql/debug_lock_order.h`

**Changed lines:**
```diff
-void LO_add_node_properties(LO_graph *g, const LO_node_properties *node);
+void LO_add_node_properties(LO_graph *g, const LO_node_properties *prop);
-PSI_thread *LO_get_chain_thread(PSI_thread *psi);
+PSI_thread *LO_get_chain_thread(PSI_thread *thread);
```
