# Patch Context: MYSQL-GH-8b55384860b4

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8b55384860b4a0aec11f4fa834a4e0c2bae59970

### Commit Message
```
[PATCH] Bug#36846616 mysql_harness::dim does not scale

Benchmarking showed that at 64 parallel threads calling log_debug()
results in lock-contention around mysql_harness::DIM.

The DIM is storage for global pointers for the Config, the Logger, ...

It initialized at startup and read a lot while the application runs.

But the access to all fields is protected with a single mutex: if thread
A wants to get the pointer to Config, thread B can't get the pointer to
the Logger. Even though that's not needed.

Each get_* method also has to use a exclusive mutex as it may lazy init
the "to-be-get" object which only happens once. It would be better to
make get purely read-only and use a "std::shared_lock".

Change
======

- removed lazy instantiation in DIM
- replaced global single mutex with a std::shared_mutex per object in
  DIM to allow parallel "get" operations.
- removed all factory-methods as lazy instantiation is removed.
- refactored the DIM code

Change-Id: I7c28e46884f7a50f219603e33559edcc4dac773f
---
 router/src/harness/include/dim.h              | 545 +++---------------
 router/src/harness/shared/src/test_helpers.cc |  29 +-
 .../src/harness/src/logging/logger_plugin.cc  |   3 +-
 .../src/harness/tests/test_keyring_manager.cc |  11 +-
 router/src/mock_server/src/main.cc            |  23 +-
 router/src/router/src/main.cc                 |  25 +-
 router/src/router/src/router_app.cc           |  42 +-
 .../router/tests/issues/test_bug24909259.cc   |  11 +-
 .../src/router/tests/test_keyring_frontend.cc |  11 +-
 .../src/router/tests/test_mysqlrouter_app.cc  |  10 +-
 router/tests/component/test_logging.cc        |  10 +-
 .../test_master_key_reader_writer.cc          |  10 +-
 .../tests/component/test_rest_mock_server.cc  |  11 +-
 .../component/test_routing_connection.cc      |  10 +-
 router/tests/helpers/router_component_test.cc |  11 +-
 15 files changed, 157 insertions(+), 605 deletions(-)
```

### File: `router/src/harness/include/dim.h`

**Changed lines:**
```diff
+
-#include <mutex>  // using fwd declaration + ptr-to-implementation gives build errors on BSD-based systems
-#include <string>  // unfortunately, std::string is a typedef and therefore not easy to forward-declare
-
-/** @file
- *  @brief Provides simple, yet useful dependency injection mechanism
- *
- * # Introduction
- *
- * Let's start with showing usage, for example class Foo:
- *
- * @code
- *     class Foo {
- *      public:
- *       Foo();
- *       void do_something();
- *     };
- * @endcode
- *
- * We want DIM to make instance(s) of this class available throughout our
- * application.
- *
- * ## Scenario 1: when Foo is a singleton
- *
- * @code
- *     void init_code() {
- *       DIM::instance().set_Foo([](){ return new Foo; });
- *     }
- *
- *     void use_code() {
- *       Foo& foo = DIM::instance().get_Foo();
- *
- *       // each call works on the same object
- *       foo.do_something();
- *       foo.do_something();
- *       foo.do_something();
- *     }
- * @endcode
- *
- * ## Scenario 2: when Foo is not a singleton
- *
- * @code
- *     void init_code() {
- *       DIM::instance().set_Foo([](){ return new Foo; });
- *     }
- *
- *     void use_code() {
- *       // each call generates a new object
- *       UniquePtr<Foo> foo1 = DIM::instance().new_Foo();
- *       foo1->do_something();
... (truncated)
```

### File: `router/src/harness/shared/src/test_helpers.cc`

**Changed lines:**
```diff
-  mysql_harness::DIM &dim = mysql_harness::DIM::instance();
-  dim.set_LoggingRegistry(
-      []() {
-        static mysql_harness::logging::Registry registry;
-        return &registry;
-      },
-      [](mysql_harness::logging::Registry *) {}  // don't delete our static!
-  );
+  static mysql_harness::logging::Registry static_registry;
+
+  mysql_harness::DIM::instance().set_static_LoggingRegistry(&static_registry);
+
-  std::unique_ptr<mysql_harness::LoaderConfig> config(
-      new mysql_harness::LoaderConfig(mysql_harness::Config::allow_keys));
-  config->add(mysql_harness::logging::kConfigSectionLogger);
-  config->get(mysql_harness::logging::kConfigSectionLogger, "")
-      .add(mysql_harness::logging::options::kLevel, "debug");
+  if (!dim.has_Config()) {
+    auto config = std::make_unique<mysql_harness::LoaderConfig>(
+        mysql_harness::Config::allow_keys);
+    config->add(mysql_harness::logging::kConfigSectionLogger);
+    config->get(mysql_harness::logging::kConfigSectionLogger, "")
+        .add(mysql_harness::logging::options::kLevel, "debug");
-  mysql_harness::DIM::instance().set_Config(
-      [&]() { return config.release(); },
-      std::default_delete<mysql_harness::LoaderConfig>());
+    dim.set_Config(config.release(),
+                   std::default_delete<mysql_harness::LoaderConfig>());
+  }
```

### File: `router/src/harness/src/logging/logger_plugin.cc`

**Changed lines:**
```diff
-      [&registry]() { return registry.release(); },
+      registry.release(),
-  DIM::instance().reset_LoggingRegistry();
```

### File: `router/src/harness/tests/test_keyring_manager.cc`

**Changed lines:**
```diff
-  mysql_harness::DIM::instance().set_RandomGenerator(
-      []() {
-        static mysql_harness::FakeRandomGenerator rg;
-        return &rg;
-      },
-      [](mysql_harness::RandomGeneratorInterface *) {}
-      // don't delete our static!
-  );
+  static mysql_harness::FakeRandomGenerator static_rg;
+
+  mysql_harness::DIM::instance().set_static_RandomGenerator(&static_rg);
```

### File: `router/src/mock_server/src/main.cc`

**Changed lines:**
```diff
+#include <memory>
-  mysql_harness::DIM &dim = mysql_harness::DIM::instance();
+  static mysql_harness::logging::Registry static_registry;
-  dim.set_LoggingRegistry(
-      []() {
-        static mysql_harness::logging::Registry registry;
-        return &registry;
-      },
-      [](mysql_harness::logging::Registry *) {}  // don't delete our static!
-  );
+  mysql_harness::DIM::instance().set_static_LoggingRegistry(&static_registry);
-    std::unique_ptr<mysql_harness::LoaderConfig> loader_config(
-        new mysql_harness::LoaderConfig(mysql_harness::Config::allow_keys));
+    auto loader_config = std::make_unique<mysql_harness::LoaderConfig>(
+        mysql_harness::Config::allow_keys);
+
-    mysql_harness::DIM::instance().set_Config(
-        [&]() { return loader_config.release(); },
-        std::default_delete<mysql_harness::LoaderConfig>());
+    dim.set_Config(loader_config.release(),
+                   std::default_delete<mysql_harness::LoaderConfig>());
-                                                        *loader_config);
+                                                        dim.get_Config());
```

### File: `router/src/router/src/main.cc`

**Changed lines:**
```diff
-  mysql_harness::DIM &dim = mysql_harness::DIM::instance();
+  static mysql_harness::RandomGenerator static_rg;
-  dim.set_RandomGenerator(
-      []() {
-        static mysql_harness::RandomGenerator rg;
-        return &rg;
-      },
-      [](mysql_harness::RandomGeneratorInterface *) {}
-      // don't delete our static!
-  );
+  mysql_harness::DIM::instance().set_static_RandomGenerator(&static_rg);
+  static mysql_harness::logging::Registry static_registry;
+
-  {
-    mysql_harness::DIM &dim = mysql_harness::DIM::instance();
-    dim.set_LoggingRegistry(
-        []() {
-          static mysql_harness::logging::Registry registry;
-          return &registry;
-        },
-        [](mysql_harness::logging::Registry *) {}  // don't delete our static!
-    );
-  }
+
+  mysql_harness::DIM::instance().set_static_LoggingRegistry(&static_registry);
```

### File: `router/src/router/src/router_app.cc`

**Changed lines:**
```diff
-    DIM::instance().reset_Config();  // simplifies unit tests
-    DIM::instance().set_Config(
-        [this, &config_files]() { return make_config({}, config_files); },
-        std::default_delete<mysql_harness::LoaderConfig>());
-    mysql_harness::LoaderConfig &config = DIM::instance().get_Config();
+    auto &dim = DIM::instance();
+
+    dim.set_Config(make_config({}, config_files),
+                   std::default_delete<mysql_harness::LoaderConfig>());
+
+    mysql_harness::LoaderConfig &config = dim.get_Config();
-    const std::string dynamic_state_file =
-        config.get_default(router::options::kDynamicState);
-        [=]() { return new DynamicState(dynamic_state_file); },
+        new DynamicState(config.get_default(router::options::kDynamicState)),
-    // force object creation, the further code relies on it's existence
-    DIM::instance().get_DynamicState();
-    std::unique_ptr<mysql_harness::logging::Registry> registry(
-        new mysql_harness::logging::Registry());
+    auto registry = std::make_unique<mysql_harness::logging::Registry>();
-        [&registry]() { return registry.release(); },
+        registry.release(),
-    DIM::instance().reset_LoggingRegistry();
+  auto &dim = DIM::instance();
+
-  DIM::instance().reset_Config();  // simplifies unit tests
-  DIM::instance().set_Config(
-      [this, &config_files]() {
-        return make_config(get_default_paths(), config_files);
-      },
-      std::default_delete<mysql_harness::LoaderConfig>());
+  dim.set_Config(make_config(get_default_paths(), config_files),
+                 std::default_delete<mysql_harness::LoaderConfig>());
+
-  if (user_cmd_line_.empty() && config.has_default(router::options::kUser)) {
-    set_user(config.get_default(router::options::kUser), true,
-             this->sys_user_operations_);
+  {
+    if (user_cmd_line_.empty() && config.has_default(router::options::kUser)) {
+      set_user(config.get_default(router::options::kUser), true,
+               this->sys_user_operations_);
+    }
```

### File: `router/src/router/tests/issues/test_bug24909259.cc`

**Changed lines:**
```diff
-  mysql_harness::DIM::instance().set_RandomGenerator(
-      []() {
-        static mysql_harness::FakeRandomGenerator rg;
-        return &rg;
-      },
-      [](mysql_harness::RandomGeneratorInterface *) {}
-      // don't delete our static!
-  );
+  static mysql_harness::FakeRandomGenerator static_rg;
+
+  mysql_harness::DIM::instance().set_static_RandomGenerator(&static_rg);
```

### File: `router/src/router/tests/test_keyring_frontend.cc`

**Changed lines:**
```diff
+  static mysql_harness::logging::Registry static_registry;
+
-  dim.set_LoggingRegistry(
-      []() {
-        static mysql_harness::logging::Registry registry;
-        return &registry;
-      },
-      [](mysql_harness::logging::Registry *) {}  // don't delete our static!
-  );
+  dim.set_static_LoggingRegistry(&static_registry);
+
```

### File: `router/src/router/tests/test_mysqlrouter_app.cc`

**Changed lines:**
```diff
-  std::unique_ptr<mysql_harness::logging::Registry> registry(
-      new mysql_harness::logging::Registry());
-      [&registry]() { return registry.release(); },
+      new mysql_harness::logging::Registry(),
-  mysql_harness::DIM::instance().reset_LoggingRegistry();
-  std::unique_ptr<mysql_harness::logging::Registry> registry(
-      new mysql_harness::logging::Registry());
-      [&registry]() { return registry.release(); },
+      new mysql_harness::logging::Registry(),
-  mysql_harness::DIM::instance().reset_LoggingRegistry();
```

### File: `router/tests/component/test_logging.cc`

**Changed lines:**
```diff
+    static mysql_harness::RandomGenerator rg;
+
-    dim.set_RandomGenerator(
-        []() {
-          static mysql_harness::RandomGenerator rg;
-          return &rg;
-        },
-        [](mysql_harness::RandomGeneratorInterface *) {});
+    dim.set_RandomGenerator(&rg,
+                            [](mysql_harness::RandomGeneratorInterface *) {});
```

### File: `router/tests/component/test_master_key_reader_writer.cc`

**Changed lines:**
```diff
+    static mysql_harness::RandomGenerator rg;
+
-    dim.set_RandomGenerator(
-        []() {
-          static mysql_harness::RandomGenerator rg;
-          return &rg;
-        },
-        [](mysql_harness::RandomGeneratorInterface *) {});
+    dim.set_RandomGenerator(&rg,
+                            [](mysql_harness::RandomGeneratorInterface *) {});
```

### File: `router/tests/component/test_rest_mock_server.cc`

**Changed lines:**
```diff
+  static mysql_harness::logging::Registry static_registry;
+
-  dim.set_LoggingRegistry(
-      []() {
-        static mysql_harness::logging::Registry registry;
-        return &registry;
-      },
-      [](mysql_harness::logging::Registry *) {}  // don't delete our static!
-  );
+  dim.set_static_LoggingRegistry(&static_registry);
+
```

### File: `router/tests/component/test_routing_connection.cc`

**Changed lines:**
```diff
+    static mysql_harness::RandomGenerator static_rg;
+
-    dim.set_RandomGenerator(
-        []() {
-          static mysql_harness::RandomGenerator rg;
-          return &rg;
-        },
-        [](mysql_harness::RandomGeneratorInterface *) {});
+    dim.set_static_RandomGenerator(&static_rg);
+
```

### File: `router/tests/helpers/router_component_test.cc`

**Changed lines:**
```diff
-  mysql_harness::DIM &dim = mysql_harness::DIM::instance();
-  // RandomGenerator
-  dim.set_RandomGenerator(
-      []() {
-        static mysql_harness::RandomGenerator rg;
-        return &rg;
-      },
-      [](mysql_harness::RandomGeneratorInterface *) {});
+  static mysql_harness::RandomGenerator static_rg;
+
+  mysql_harness::DIM::instance().set_static_RandomGenerator(&static_rg);
```
