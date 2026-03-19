# Patch Context: MYSQL-GH-bfe4ec642977

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bfe4ec6429772e164c033fcd11372c6d00204e8c

### Commit Message
```
[PATCH] Bug #29623286 Refactor HandlerList as a handler [2/7]

The Logger class internally contains a LogHandler list which
contains all of the log handlers which will be given the opportunity
to log each event.

This functionality is extracted into a class which implements the
LogHandler interface. This allows alternate implementations to be
used, and a pipeline of log handlers to be defined.

Mutex changes:
 - m_handler_mutex is renamed to m_handler_creation_mutex
   This guards against multiple threads creating 'singleton'
   handler objects using the Logger factory methods

 - m_listMutex is added, which protects against concurrent list
   modifications and list iteration.

 - m_mutex is renamed to m_log_mutex and protects against concurrent
calls to the Logger API functions

Where multiple mutexes are taken together the order should be e.g.
  1- m_handler_creation_mutex : Protects against concurrent singleton
  changes
  2- m_log_mutex : Protects against concurrent Logger API usage
  3- m_list_mutex   : Protects against concurrent LogHandler list
changes

Change-Id: I201aa95fd9afae8ccf57dc2f172de6e15689ad31
---
 storage/ndb/include/logger/LogHandler.hpp |   4 +-
 storage/ndb/include/logger/Logger.hpp     |   9 +-
 storage/ndb/src/common/logger/Logger.cpp  | 173 ++++++++++++++--------
 3 files changed, 122 insertions(+), 64 deletions(-)
```

### File: `storage/ndb/include/logger/LogHandler.hpp`

**Changed lines:**
```diff
-  void append(const char *pCategory, Logger::LoggerLevel level,
-              const char *pMsg, time_t now);
+  virtual void append(const char *pCategory, Logger::LoggerLevel level,
+                      const char *pMsg, time_t now);
```

### File: `storage/ndb/include/logger/Logger.hpp`

**Changed lines:**
```diff
-class LogHandlerList;
+class InternalLogListHandler;
-  NdbMutex *m_mutex;
+  /* Serialises the Logger front-end API calls */
+  NdbMutex *m_log_mutex;
-  LogHandlerList *m_pHandlerList;
-  NdbMutex *m_handler_mutex;
+  NdbMutex *m_handler_creation_mutex;
+  InternalLogListHandler *m_internalLogListHandler;
```

### File: `storage/ndb/src/common/logger/Logger.cpp`

**Changed lines:**
```diff
+
+/**
+ * LogHandler that passes log events to every log handler
+ * in a list.
+ */
+class InternalLogListHandler : public LogHandler {
+ public:
+  InternalLogListHandler()
+      : m_pHandlerList(new LogHandlerList()), m_listMutex(NdbMutex_Create()) {}
+
+  ~InternalLogListHandler() override {
+    delete m_pHandlerList;
+    NdbMutex_Destroy(m_listMutex);
+  }
+
+  bool open() override { return true; }
+
+  bool close() override { return true; }
+
+  bool is_open() override { return true; }
+
+  bool setParam(const BaseString & /*param*/,
+                const BaseString & /*value*/) override {
+    return true;
+  }
+
+  /**
+   * Here we pass the message to all bound in LogHandlers
+   */
+  void append(const char *pCategory, Logger::LoggerLevel level,
+              const char *pMsg, time_t now) override {
+    Guard g(m_listMutex);
+
+    LogHandler *pHandler = NULL;
+    while ((pHandler = m_pHandlerList->next()) != NULL) {
+      pHandler->append(pCategory, level, pMsg, now);
+    }
+  }
+
+  bool addHandler(LogHandler *pHandler) {
+    Guard g(m_listMutex);
+    assert(pHandler != NULL);
+
+    if (!pHandler->is_open() && !pHandler->open()) {
+      // Failed to open
+      return false;
+    }
+
+    if (!m_pHandlerList->add(pHandler)) return false;
+
... (truncated)
```
