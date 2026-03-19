# Patch Context: MYSQL-GH-a81f251dd8ef

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a81f251dd8ef12aab5ce6a11c5351a02d162979a

### Commit Message
```
[PATCH] WL#16918 Dynamic Loader improvement

  *PROBLEM*
  when dynamic loader loads the component (or bunch of components)
  it registers services of un-initialized components first
  and then initializes them. This creates a short window of undefined
  behavior which might even cause mysqld crash.

  *SOLUTION*
  revert the order of init & register dynamic loader operations,
  so dynamic loader initializes the components first and then exposes
  its services via the registry.

  unload operation is modified too, so it deregisters the services first
  and then deinitializes the components. deinit() invocation is taken
  out of registry write lock, so components are enabled to use registry
  operation in their deinit routines.

  *RELATED CHANGES*
  a. all the keyring components are modified:
     log_builtins & log_builtins_string services are removed from
     the provided services list
  b. component_reference_cache is modified, so the services:
     - dynamic_loader_services_loaded_notification
     - dynamic_loader_services_unload_notification
     are removed from provided list and are registered explicitly
     by component's init()
  c. component_test_reference_cache is modified, so it no longer uses
     the provided service in its init(). The post load init is created
     and the service is used there
  d. reference_cache-t is modified to invoke the post load init of
     component_test_reference_cache
  e. the following components are altered to use synchronized
     registry API functions instead of _no_lock variant:
       component_connection_control
       component_keyring_file
       component_validate_password
       component_autoindexing
       component_health_monitor
       component_hll
       component_instance_metadata
       component_vector
       component_enterprise_encryption
       component_keyring_encrypted_file
       component_keyring_hashicorp
       component_masking
       component_masking_functions
       component_mle
      
```

### File: `client/migrate_keyring/CMakeLists.txt`

**Changed lines:**
```diff
+  # log_builtin component implementation helpers
+  ${CMAKE_SOURCE_DIR}/components/keyrings/common/component_helpers/src/keyring_log_builtins_definition.cc
+
```

### File: `client/migrate_keyring/components.cc`

**Changed lines:**
```diff
+#include "components/keyrings/common/component_helpers/include/keyring_log_builtins_definition.h"
+/*
+  We need to register log_builins implementation because keyring components
+  depends on it (in terms of REQUIRES_SERVICE_PLACEHOLDER)
+  and minchassis does not provide it
+*/
+namespace log_builtins_component_helper {
+KEYRING_LOG_BUILTINS_IMPLEMENTOR(mysql_migrate_keyring);
+KEYRING_LOG_BUILTINS_STRING_IMPLEMENTOR(mysql_migrate_keyring);
+
+void setup() {
+  reg_reg->register_service(
+      "log_builtins.mysql_migrate_keyring",
+      (my_h_service) const_cast<void *>((const void *)&SERVICE_IMPLEMENTATION(
+          mysql_migrate_keyring, log_builtins)));
+
+  reg_reg->register_service(
+      "log_builtins_string.mysql_migrate_keyring",
+      (my_h_service) const_cast<void *>((const void *)&SERVICE_IMPLEMENTATION(
+          mysql_migrate_keyring, log_builtins_string)));
+}
+
+void teardown() {
+  reg_reg->unregister("log_builtins.mysql_migrate_keyring");
+  reg_reg->unregister("log_builtins_string.mysql_migrate_keyring");
+}
+
+}  // namespace log_builtins_component_helper
+
+  log_builtins_component_helper::setup();
+  log_builtins_component_helper::teardown();
```

### File: `components/connection_control/connection_control.cc`

**Changed lines:**
```diff
-REQUIRES_SERVICE_PLACEHOLDER_AS(registry, mysql_service_registry_no_lock);
-REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                mysql_service_registration_no_lock);
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry_registration,
-                                       mysql_minimal_chassis_no_lock,
-                                       mysql_service_registration_no_lock),
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry, mysql_minimal_chassis_no_lock,
-                                       mysql_service_registry_no_lock),
```

### File: `components/connection_control/connection_control.h`

**Changed lines:**
```diff
-extern REQUIRES_SERVICE_PLACEHOLDER_AS(registry,
-                                       mysql_service_registry_no_lock);
-extern REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                       mysql_service_registration_no_lock);
```

### File: `components/connection_control/option_usage.cc`

**Changed lines:**
```diff
-      mysql_service_registry_no_lock, mysql_service_registration_no_lock,
+      SERVICE_PLACEHOLDER(registry), SERVICE_PLACEHOLDER(registry_registration),
-                                             mysql_service_registry_no_lock)) {
+                                             SERVICE_PLACEHOLDER(registry))) {
```

### File: `components/keyrings/keyring_file/keyring_file.cc`

**Changed lines:**
```diff
-/* Log_builtins_keyring */
-#include <components/keyrings/common/component_helpers/include/keyring_log_builtins_definition.h>
-REQUIRES_SERVICE_PLACEHOLDER_AS(registry, mysql_service_registry_no_lock);
-REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                mysql_service_registration_no_lock);
-/* Used if log_builtins is not available */
-KEYRING_LOG_BUILTINS_IMPLEMENTOR(component_keyring_file);
-KEYRING_LOG_BUILTINS_STRING_IMPLEMENTOR(component_keyring_file);
-    PROVIDES_SERVICE(component_keyring_file, log_builtins),
-    PROVIDES_SERVICE(component_keyring_file, log_builtins_string),
-    REQUIRES_SERVICE(status_variable_registration),
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry_registration,
-                                       mysql_minimal_chassis_no_lock,
-                                       mysql_service_registration_no_lock),
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry, mysql_minimal_chassis_no_lock,
-                                       mysql_service_registry_no_lock),
-    END_COMPONENT_REQUIRES();
+    REQUIRES_SERVICE(status_variable_registration), END_COMPONENT_REQUIRES();
```

### File: `components/keyrings/keyring_file/keyring_file.h`

**Changed lines:**
```diff
-extern REQUIRES_SERVICE_PLACEHOLDER(registry_registration);
-extern REQUIRES_SERVICE_PLACEHOLDER_AS(registry,
-                                       mysql_service_registry_no_lock);
-extern REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                       mysql_service_registration_no_lock);
+extern REQUIRES_SERVICE_PLACEHOLDER(registry_registration);
```

### File: `components/keyrings/keyring_file/option_usage.cc`

**Changed lines:**
```diff
-      mysql_service_registry_no_lock, mysql_service_registration_no_lock,
+      SERVICE_PLACEHOLDER(registry), SERVICE_PLACEHOLDER(registry_registration),
-                                             mysql_service_registry_no_lock)) {
+                                             SERVICE_PLACEHOLDER(registry))) {
```

### File: `components/libminchassis/dynamic_loader.cc`

**Changed lines:**
```diff
+  @section dynamic_loader_load_order Dynamic Loader load order
+  when mysql_dynamic_loader_imp::load() API is invoked (possibly for
+  multiple components) the dynamic loader starts the sequence of operations:
+
+  1. loads the components according to their schemes, for example executes
+     dlopen() for "file://" scheme.
+  2. collects all services which are provided by the components being loaded
+     into one common list.
+  3. for each component checks if its dependencies are satisfied.
+     The dependencies are considered as satisfied when each of the required
+     services is found. Firstly the provided services list is checked. If the
+     required service is not present there, then the registry is checked.
+     If the service is found in the registry, it is acquired.
+  4. invokes init() for each component.
+  5. registers all provided services into the registry
+  6. for each component acquires all the required services from the registry
+     if they are not acquired yet.
+
+It is worth to note the implication: at the time of init() (step 4 above)
+no service provided by the components is registered. So the provided services
+can not be used in component's init() function body.
+
+@section dynamic_loader_unload_order Dynamic Loader unload order
+When user issues an UNINSTALL COMPONENT mysql command (possibly for
+multiple components) the dynamic loader starts the sequence of operations
+tending to unload the components. Simplified description of the sequence is:
+
+  1. check the operation feasibility.
+  2. unload dependencies of the components.
+  3. unregister all the services provided by the components.
+  4. deinitialize the components.
+  5. unload the components.
+
+The registry lock is taken for steps 2 & 3. Registry lock is unlocked before
+step 4 so deinit() might use synchronized version of registry access API
+functions. Thus _no_lock version of these functions are considered as
+deprecated. See @ref registry_no_lock_deprecated for more information.
+
-    /* This method calls a chain of methods to perform load operation.
-      Each element in chain performs specific part of process, a stage, is
+    /* This method calls a tree of methods to perform load operation.
+      Each element in the tree performs specific part of process, a stage, is
-      - load_do_load_component_by_scheme
-      - load_do_collect_services_provided
-      - load_do_check_dependencies
-      - load_do_register_services
-      - load_do_resolve_dependencies
-      - load_do_initialize_components
-      - load_do_commit */
+
... (truncated)
```

### File: `components/libminchassis/dynamic_loader_imp.h`

**Changed lines:**
```diff
-    Checks if all dependencies can be satisfied with existing or to be added
-    Services.
+    For all Services that are provided by specified Components
+    checks if the required Service is present in provided Services.
+    If so, no further action is taken for the Service.
+    If not, tries to acquire the Service.
+    This time acquire() can fail and we continue the load process,
+    because we hope the required Service might be possibly registered later by
+    some Component init().
-  static bool load_do_check_dependencies(
+  static bool load_do_check_acquire(
-    Registers all Services that are provided by specified Components.
-    In case of failure rollbacks all changes, i.e. unregister registered Service
-    Implementations.
+    Calls Components initialization method to make Components ready to function.
+    In case of failure rollbacks all changes, i.e. calls deinitialization
+    methods on initialized Components.
-  static bool load_do_register_services(
+  static bool load_do_initialize_components(
-    Acquires Service Implementations for all dependencies of Components.
-    In case of failure rollbacks all changes, i.e. release Services that were
-    acquired.
+    Registers all Services that are provided by specified Components.
+    In case of failure rollbacks all changes, i.e. unregister registered Service
+    Implementations.
-  static bool load_do_resolve_dependencies(
+  static bool load_do_register_services(
-    Calls Components initialization method to make Components ready to function.
-    In case of failure rollbacks all changes, i.e. calls deinitialization
-    methods on initialized Components.
+    Acquires Service Implementations for these dependencies of Components,
+    which are not acquired yet.
+    In case of failure rollbacks all changes, i.e. release Services that were
+    acquired.
-  static bool load_do_initialize_components(
+  static bool load_do_acquire(
-    Prefetch all scheme loading Services before we get a lock on a Registry.
+    Takes a lock on the registry, to prevent reference count from being changed
+    and then invokes:
+     - unload_do_check_provided_services_reference_count,
+     - unload_do_unload_dependencies,
+     - unload_do_unregister_services.
+    Lock is removed then and the unload_do_deinitialize_components is invoked.
+    Manages the rollback in case of deinit failure - with use of scope guard.
-  static bool unload_do_get_scheme_services(
-      const std::vector<mysql_component *> &components_to_unload,
-      const std::map<const void *, std::vector<mysql_component *>>
-          &dependency_graph);
-
-  /**
... (truncated)
```

### File: `components/libminchassis/registry.cc`

**Changed lines:**
```diff
+  @section registry_no_lock_deprecated Registry _no_lock deprecation note
+
+  Dynamic Loader unload operation order is altered and does not require _no_lock
+  variant of registry API. For more information on dynamic loader unload
+  operation see @ref dynamic_loader_unload_order.
+
+  The following registry API functions are depreceated:
+
+    - mysql_registry_no_lock_imp::acquire()
+    - mysql_registry_no_lock_imp::acquire_related()
+    - mysql_registry_no_lock_imp::release()
+    - mysql_registry_no_lock_imp::register_service()
+    - mysql_registry_no_lock_imp::unregister()
+    - mysql_registry_no_lock_imp::set_default()
+
+  It is recommended to use synchronized variant of registry API instead:
+
+    - mysql_registry_imp::acquire()
+    - mysql_registry_imp::acquire_related()
+    - mysql_registry_imp::release()
+    - mysql_registry_imp::register_service()
+    - mysql_registry_imp::unregister()
+    - mysql_registry_imp::set_default()
+
```

### File: `components/reference_cache/component.cc`

**Changed lines:**
```diff
+BEGIN_SERVICE_IMPLEMENTATION(reference_caching,
+                             dynamic_loader_services_loaded_notification)
+reference_caching::service_notification::notify_after_load
+END_SERVICE_IMPLEMENTATION();
+
+BEGIN_SERVICE_IMPLEMENTATION(reference_caching,
+                             dynamic_loader_services_unload_notification)
+reference_caching::service_notification::notify_before_unload
+END_SERVICE_IMPLEMENTATION();
+
-    if (current_registry_registration->set_default(
+    if (current_registry_registration->register_service(
+            "dynamic_loader_services_loaded_notification.reference_caching",
+            reinterpret_cast<
+                my_h_service>(const_cast<
+                              mysql_service_dynamic_loader_services_loaded_notification_t
+                                  *>(
+                &imp_reference_caching_dynamic_loader_services_loaded_notification))) ||
+        current_registry_registration->register_service(
+            "dynamic_loader_services_unload_notification.reference_caching",
+            reinterpret_cast<
+                my_h_service>(const_cast<
+                              mysql_service_dynamic_loader_services_unload_notification_t
+                                  *>(
+                &imp_reference_caching_dynamic_loader_services_unload_notification))) ||
+        current_registry_registration->set_default(
+    if (current_registry_registration->unregister(
+            "dynamic_loader_services_loaded_notification.reference_caching") ||
+        current_registry_registration->unregister(
+            "dynamic_loader_services_unload_notification.reference_caching")) {
+      return 1;
+    }
-BEGIN_SERVICE_IMPLEMENTATION(reference_caching,
-                             dynamic_loader_services_loaded_notification)
-reference_caching::service_notification::notify_after_load
-END_SERVICE_IMPLEMENTATION();
-
-BEGIN_SERVICE_IMPLEMENTATION(reference_caching,
-                             dynamic_loader_services_unload_notification)
-reference_caching::service_notification::notify_before_unload
-END_SERVICE_IMPLEMENTATION();
-
-    PROVIDES_SERVICE(reference_caching,
-                     dynamic_loader_services_loaded_notification),
-    PROVIDES_SERVICE(reference_caching,
-                     dynamic_loader_services_unload_notification),
```

### File: `components/test/CMakeLists.txt`

**Changed lines:**
```diff
+MYSQL_ADD_COMPONENT(test_component_init_then_register
+  test_component_init_then_register.cc
+  MODULE_ONLY
+  TEST_ONLY
+  LINK_LIBRARIES mysys # DBUG_EXECUTE_IF
+  )
+MYSQL_ADD_COMPONENT(test_component_deinit_no_deadlock
+  test_component_deinit_no_deadlock.cc
+  MODULE_ONLY
+  TEST_ONLY
+  )
```

### File: `components/test/keyring_encryption_test/CMakeLists.txt`

**Changed lines:**
```diff
+  # log_builtin component implementation helpers
+  ${CMAKE_SOURCE_DIR}/components/keyrings/common/component_helpers/src/keyring_log_builtins_definition.cc
+
```

### File: `components/test/keyring_encryption_test/components.cc`

**Changed lines:**
```diff
+#include "components/keyrings/common/component_helpers/include/keyring_log_builtins_definition.h"
-      mysql_migrate_keyring, status_variable_registration) register_variable,
+      keyring_encryption_test, status_variable_registration) register_variable,
-          mysql_migrate_keyring, status_variable_registration)));
+          keyring_encryption_test, status_variable_registration)));
+/*
+  We need to register log_builins implementation because keyring components
+  depend on it (in terms of REQUIRES_SERVICE_PLACEHOLDER)
+  and minchassis does not provide it
+*/
+namespace log_builtins_component_helper {
+KEYRING_LOG_BUILTINS_IMPLEMENTOR(keyring_encryption_test);
+KEYRING_LOG_BUILTINS_STRING_IMPLEMENTOR(keyring_encryption_test);
+
+void setup() {
+  reg_reg->register_service(
+      "log_builtins.keyring_encryption_test",
+      (my_h_service) const_cast<void *>((const void *)&SERVICE_IMPLEMENTATION(
+          keyring_encryption_test, log_builtins)));
+
+  reg_reg->register_service(
+      "log_builtins_string.keyring_encryption_test",
+      (my_h_service) const_cast<void *>((const void *)&SERVICE_IMPLEMENTATION(
+          keyring_encryption_test, log_builtins_string)));
+}
+
+void teardown() {
+  reg_reg->unregister("log_builtins.keyring_encryption_test");
+  reg_reg->unregister("log_builtins_string.keyring_encryption_test");
+}
+
+}  // namespace log_builtins_component_helper
+
+  log_builtins_component_helper::setup();
+  log_builtins_component_helper::teardown();
```

### File: `components/test/test_component_deinit_no_deadlock.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2020, 2025, Oracle and/or its affiliates.
+
+This program is free software; you can redistribute it and/or modify
+it under the terms of the GNU General Public License, version 2.0,
+as published by the Free Software Foundation.
+
+This program is designed to work with certain software (including
+but not limited to OpenSSL) that is licensed under separate terms,
+as designated in a particular file or component or in included license
+documentation.  The authors of MySQL hereby grant you an additional
+permission to link the program and your derivative works with the
+separately licensed software that they have either included with
+the program or referenced in the documentation.
+
+This program is distributed in the hope that it will be useful,
+but WITHOUT ANY WARRANTY; without even the implied warranty of
+MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+GNU General Public License, version 2.0, for more details.
+
+You should have received a copy of the GNU General Public License
+along with this program; if not, write to the Free Software
+Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include <mysql/components/component_implementation.h>
+
+/**
+  This file contains a definition of the test_component_deinit_no_deadlock.
+  This component is used to test a dynamic loader bahavior, which is altered
+  by WL#16918. Dynamic loader load operation is expected to invoke the
+  component init() first and only then register component's provided services
+  into the registry.
+*/
+
+REQUIRES_SERVICE_PLACEHOLDER(registry_registration);
+
+namespace do_nothing_service_imp {
+static DEFINE_BOOL_METHOD(do_nothing, ());
+}  // namespace do_nothing_service_imp
+
+DEFINE_BOOL_METHOD(do_nothing_service_imp::do_nothing, ()) { return false; }
+
+BEGIN_SERVICE_DEFINITION(do_nothing_service)
+DECLARE_BOOL_METHOD(do_nothing, ());
+END_SERVICE_DEFINITION(do_nothing_service)
+
+BEGIN_SERVICE_IMPLEMENTATION(test_component_deinit_no_deadlock,
+                             do_nothing_service)
+do_nothing_service_imp::do_nothing, END_SERVICE_IMPLEMENTATION();
+/**
+  Initialization entry method for Component used when loading the Component.
... (truncated)
```

### File: `components/test/test_component_init_then_register.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2020, 2025, Oracle and/or its affiliates.
+
+This program is free software; you can redistribute it and/or modify
+it under the terms of the GNU General Public License, version 2.0,
+as published by the Free Software Foundation.
+
+This program is designed to work with certain software (including
+but not limited to OpenSSL) that is licensed under separate terms,
+as designated in a particular file or component or in included license
+documentation.  The authors of MySQL hereby grant you an additional
+permission to link the program and your derivative works with the
+separately licensed software that they have either included with
+the program or referenced in the documentation.
+
+This program is distributed in the hope that it will be useful,
+but WITHOUT ANY WARRANTY; without even the implied warranty of
+MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+GNU General Public License, version 2.0, for more details.
+
+You should have received a copy of the GNU General Public License
+along with this program; if not, write to the Free Software
+Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include <mysql/components/component_implementation.h>
+
+#include "my_dbug.h"  // DBUG_EXECUTE_IF
+/**
+  This file contains a definition of the test_component_init_then_register.
+  This component is used to test a dynamic loader bahavior, which is altered
+  by WL#16918. Dynamic loader load operation is expected to invoke the
+  component init() first and only then register component's provided services
+  into the registry.
+*/
+
+REQUIRES_SERVICE_PLACEHOLDER(registry_registration);
+
+namespace do_nothing_service_imp {
+static DEFINE_BOOL_METHOD(do_nothing, ());
+}  // namespace do_nothing_service_imp
+
+DEFINE_BOOL_METHOD(do_nothing_service_imp::do_nothing, ()) { return false; }
+
+BEGIN_SERVICE_DEFINITION(do_nothing_service)
+DECLARE_BOOL_METHOD(do_nothing, ());
+END_SERVICE_DEFINITION(do_nothing_service)
+
+BEGIN_SERVICE_IMPLEMENTATION(test_component_init_then_register,
+                             do_nothing_service)
+do_nothing_service_imp::do_nothing, END_SERVICE_IMPLEMENTATION();
+
... (truncated)
```

### File: `components/validate_password/option_usage.cc`

**Changed lines:**
```diff
-      mysql_service_registry_no_lock, mysql_service_registration_no_lock,
+      SERVICE_PLACEHOLDER(registry), SERVICE_PLACEHOLDER(registry_registration),
-                                             mysql_service_registry_no_lock)) {
+                                             SERVICE_PLACEHOLDER(registry))) {
```

### File: `components/validate_password/validate_password_imp.cc`

**Changed lines:**
```diff
-REQUIRES_SERVICE_PLACEHOLDER_AS(registry, mysql_service_registry_no_lock);
-REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                mysql_service_registration_no_lock);
-    REQUIRES_SERVICE(registry_registration),
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry_registration,
-                                       mysql_minimal_chassis_no_lock,
-                                       mysql_service_registration_no_lock),
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry, mysql_minimal_chassis_no_lock,
-                                       mysql_service_registry_no_lock),
-    REQUIRES_PSI_MEMORY_SERVICE, REQUIRES_MYSQL_RWLOCK_SERVICE,
-    END_COMPONENT_REQUIRES();
+    REQUIRES_SERVICE(registry_registration), REQUIRES_PSI_MEMORY_SERVICE,
+    REQUIRES_MYSQL_RWLOCK_SERVICE, END_COMPONENT_REQUIRES();
```

### File: `components/validate_password/validate_password_imp.h`

**Changed lines:**
```diff
-extern REQUIRES_SERVICE_PLACEHOLDER_AS(registry,
-                                       mysql_service_registry_no_lock);
-extern REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                       mysql_service_registration_no_lock);
+
```

### File: `include/mysql/components/util/weak_service_reference.h`

**Changed lines:**
```diff
-
-  @warning Please pass the _no_lock registry variants to the deinit() call! It's
-  because component deinit function is called while the registry lock is held.
-  So trying to take the lock again (which is what the normal registry functions
-  do) is going to lead to a deadlock!
-
-  REQUIRES_SERVICE_PLACEHOLDER_AS(registry, mysql_service_registry_no_lock);
-  REQUIRES_SERVICE_PLACEHOLDER_AS(registry_registration,
-                                mysql_service_registration_no_lock);
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry_registration,
-                                       mysql_minimal_chassis_no_lock,
-                                       mysql_service_registration_no_lock),
-    REQUIRES_SERVICE_IMPLEMENTATION_AS(registry, mysql_minimal_chassis_no_lock,
-                                       mysql_service_registry_no_lock),
-    if (weak_option::deinit(
-      mysql_service_registry_no_lock, mysql_service_registration_no_lock,
+    if (weak_option::deinit(SERVICE_PLACEHOLDER(registry),
+    SERVICE_PLACEHOLDER(registry_registration),
```

### File: `mysql-test/include/have_component_deinit_no_deadlock.inc`

**Changed lines:**
```diff
+disable_query_log;
+
+#
+# Check if the variable $COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK is set
+#
+if (!$COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK) {
+   --skip component requires the environment variable \$COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK to be set (normally done by mtr), see the file plugin.defs
+}
+
+#
+## Check if --plugin-dir was setup for the component
+#
+if (`SELECT CONCAT('--plugin-dir=', REPLACE(@@plugin_dir, '\\\\', '/')) != '$COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK_OPT/'`) {
+    --skip component_test requires that --plugin-dir is set to the component_test dir (the .opt file does not contain \$COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK_OPT)
+}
+
+enable_query_log;
```

### File: `mysql-test/include/have_component_init_then_register.inc`

**Changed lines:**
```diff
+disable_query_log;
+
+#
+# Check if the variable $COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER is set
+#
+if (!$COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER) {
+   --skip component requires the environment variable \$COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER to be set (normally done by mtr), see the file plugin.defs
+}
+
+#
+## Check if --plugin-dir was setup for the component
+#
+if (`SELECT CONCAT('--plugin-dir=', REPLACE(@@plugin_dir, '\\\\', '/')) != '$COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER_OPT/'`) {
+    --skip component_test requires that --plugin-dir is set to the component_test dir (the .opt file does not contain \$COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER_OPT)
+}
+
+enable_query_log;
```

### File: `mysql-test/include/plugin.defs`

**Changed lines:**
```diff
+
+# init before register test component
+component_test_component_init_then_register     plugin_output_directory  no  COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER
+
+# deinit no deadlock test component
+component_test_component_deinit_no_deadlock     plugin_output_directory  no  COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK
```

### File: `mysql-test/r/component_deinit_no_deadlock.result`

**Changed lines:**
```diff
+# setup
+INSTALL COMPONENT "file://component_test_component_deinit_no_deadlock";
+# test registry synchronized access within component's deinit() has no deadlock problem
+UNINSTALL COMPONENT "file://component_test_component_deinit_no_deadlock";
```

### File: `mysql-test/r/component_init_then_register.result`

**Changed lines:**
```diff
+#
+# init before register test
+#
+# install the component
+INSTALL COMPONENT "file://component_test_component_init_then_register";
+#
+# check the component is actually installed
+SELECT COUNT(component_urn) FROM mysql.component WHERE component_urn = 'file://component_test_component_init_then_register';
+COUNT(component_urn)
+1
+#
+# uninstall the component
+UNINSTALL COMPONENT "file://component_test_component_init_then_register";
+#
+# check the component is actually un-installed
+SELECT * from mysql.component;
+component_id	component_group_id	component_urn
```

### File: `mysql-test/r/dynamic_loader_guard.result`

**Changed lines:**
```diff
+#
+# This tests checks dynamic loader rollback
+# for case when component's init() fails.
+#
+
+# force the component init() to fail and expect an error
+SET GLOBAL DEBUG = '+d,force_component_init_failure';
+INSTALL COMPONENT "file://component_test_component_init_then_register";
+ERROR HY000: Initialization method provided by component 'mysql:test_component_init_then_register' failed.
+
+# unset debug flag for cleanup
+SET GLOBAL DEBUG = '-d,force_component_init_failure';
+
+# check the component is not installed
+SELECT COUNT(component_urn) FROM mysql.component WHERE component_urn='file://component_test_component_init_then_register';
+COUNT(component_urn)
+0
```

### File: `mysql-test/t/component_deinit_no_deadlock-master.opt`

**Changed lines:**
```diff
+$COMPONENT_TEST_COMPONENT_DEINIT_NO_DEADLOCK_OPT
```

### File: `mysql-test/t/component_deinit_no_deadlock.test`

**Changed lines:**
```diff
+--source include/have_component_deinit_no_deadlock.inc
+
+--echo # setup
+INSTALL COMPONENT "file://component_test_component_deinit_no_deadlock";
+
+--echo # test registry synchronized access within component's deinit() has no deadlock problem
+UNINSTALL COMPONENT "file://component_test_component_deinit_no_deadlock";
```

### File: `mysql-test/t/component_init_then_register-master.opt`

**Changed lines:**
```diff
+$COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER_OPT
```

### File: `mysql-test/t/component_init_then_register.test`

**Changed lines:**
```diff
+--source include/have_component_init_then_register.inc
+
+--echo #
+--echo # init before register test
+--echo #
+
+--echo # install the component
+INSTALL COMPONENT "file://component_test_component_init_then_register";
+
+--echo #
+--echo # check the component is actually installed
+SELECT COUNT(component_urn) FROM mysql.component WHERE component_urn = 'file://component_test_component_init_then_register';
+
+--echo #
+--echo # uninstall the component
+UNINSTALL COMPONENT "file://component_test_component_init_then_register";
+
+--echo #
+--echo # check the component is actually un-installed
+SELECT * from mysql.component;
```

### File: `mysql-test/t/dynamic_loader_guard-master.opt`

**Changed lines:**
```diff
+$COMPONENT_TEST_COMPONENT_INIT_THEN_REGISTER_OPT
```

### File: `mysql-test/t/dynamic_loader_guard.test`

**Changed lines:**
```diff
+--source include/have_component_init_then_register.inc
+
+--echo #
+--echo # This tests checks dynamic loader rollback
+--echo # for case when component's init() fails.
+--echo #
+
+--echo
+--echo # force the component init() to fail and expect an error
+SET GLOBAL DEBUG = '+d,force_component_init_failure';
+--error ER_COMPONENTS_LOAD_CANT_INITIALIZE
+INSTALL COMPONENT "file://component_test_component_init_then_register";
+
+--echo
+--echo # unset debug flag for cleanup
+SET GLOBAL DEBUG = '-d,force_component_init_failure';
+
+--echo
+--echo # check the component is not installed
+SELECT COUNT(component_urn) FROM mysql.component WHERE component_urn='file://component_test_component_init_then_register';
+
```

### File: `packaging/deb-in/deb_debug.cmake`

**Changed lines:**
```diff
+usr/lib/mysql/plugin/debug/component_test_component_deinit_no_deadlock.so
+usr/lib/mysql/plugin/debug/component_test_component_init_then_register.so
```

### File: `packaging/deb-in/mysql-packagesource-test.install.in`

**Changed lines:**
```diff
+usr/lib/mysql/plugin/component_test_component_deinit_no_deadlock.so
+usr/lib/mysql/plugin/component_test_component_init_then_register.so
```

### File: `packaging/rpm-docker/mysql.spec.in`

**Changed lines:**
```diff
+         component_test_component_deinit_no_deadlock.so \
+         component_test_component_init_then_register.so \
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0-1
+- Added component_test_component_deinit_no_deadlock
+
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0-1
+- Added component_test_component_init_then_register
+
```

### File: `packaging/rpm-fedora/mysql.spec.in`

**Changed lines:**
```diff
+%attr(755, root, root) %{_libdir}/mysql/plugin/component_test_component_deinit_no_deadlock.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/component_test_component_init_then_register.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/debug/component_test_component_deinit_no_deadlock.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/debug/component_test_component_init_then_register.so
+
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0
+- Added component_test_component_deinit_no_deadlock
+
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0
+- Added component_test_component_init_then_register
+
```

### File: `packaging/rpm-oel/mysql.spec.in`

**Changed lines:**
```diff
+%attr(755, root, root) %{_libdir}/mysql/plugin/component_test_component_deinit_no_deadlock.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/component_test_component_init_then_register.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/debug/component_test_component_deinit_no_deadlock.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/debug/component_test_component_init_then_register.so
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0-1
+- Added component_test_component_deinit_no_deadlock
+
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0-1
+- Added component_test_component_init_then_register
+
```

### File: `packaging/rpm-sles/mysql.spec.in`

**Changed lines:**
```diff
+%attr(755, root, root) %{_libdir}/mysql/plugin/component_test_component_deinit_no_deadlock.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/component_test_component_init_then_register.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/debug/component_test_component_deinit_no_deadlock.so
+%attr(755, root, root) %{_libdir}/mysql/plugin/debug/component_test_component_init_then_register.so
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0-1
+- Added component_test_component_deinit_no_deadlock
+
+* Wed Apr 30 2025 Krzysztof Horszczaruk <krzysztof.horszczaruk@oracle.com> - 9.4.0-1
+- Added component_test_component_init_then_register
+
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-SERVICE_TYPE_NO_CONST(registry_registration) *
-    srv_registry_registration_no_lock{nullptr};
+  // We still need this because _no_lock registry API variant introduced by
+  // Bug#34741098 is not removed yet.
-  srv_registry->acquire(
-      "registry_registration.mysql_minimal_chassis_no_lock",
-      reinterpret_cast<my_h_service *>(&srv_registry_registration_no_lock));
-
-      srv_registry_no_lock, srv_registry_registration_no_lock,
+      srv_registry, srv_registry_registration,
-               optimizer_options_usage_deinit(opt, srv_registry_no_lock);
+               optimizer_options_usage_deinit(opt, srv_registry);
-  srv_registry->release(
-      reinterpret_cast<my_h_service>(srv_registry_registration_no_lock));
-  rpl_opt_tracker = new Rpl_opt_tracker(srv_registry_registration,
-                                        srv_registry_registration_no_lock);
+  rpl_opt_tracker = new Rpl_opt_tracker();
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-extern SERVICE_TYPE_NO_CONST(registry_registration) *
-    srv_registry_registration_no_lock;
```

### File: `sql/rpl_opt_tracker.cc`

**Changed lines:**
```diff
-Rpl_opt_tracker::Rpl_opt_tracker(SERVICE_TYPE_NO_CONST(registry_registration) *
-                                     srv_registry_registration,
-                                 SERVICE_TYPE_NO_CONST(registry_registration) *
-                                     srv_registry_registration_no_lock)
-    : m_srv_registry_registration_no_lock(srv_registry_registration_no_lock) {
+Rpl_opt_tracker::Rpl_opt_tracker() {
-      srv_registry_no_lock, m_srv_registry_registration_no_lock,
+      srv_registry, srv_registry_registration,
-                                           cb_binlog, srv_registry_no_lock);
+                                           cb_binlog, srv_registry);
-                                           cb_replica, srv_registry_no_lock);
+                                           cb_replica, srv_registry);
```

### File: `sql/rpl_opt_tracker.h`

**Changed lines:**
```diff
-  Rpl_opt_tracker(SERVICE_TYPE_NO_CONST(registry_registration) *
-                      srv_registry_registration,
-                  SERVICE_TYPE_NO_CONST(registry_registration) *
-                      srv_registry_registration_no_lock);
+  Rpl_opt_tracker();
-  SERVICE_TYPE_NO_CONST(registry_registration) *
-      m_srv_registry_registration_no_lock{nullptr};
-
```

### File: `unittest/gunit/components/mysql_server/reference_cache-t.cc`

**Changed lines:**
```diff
+using ref_cache_init_type_t =
+    SERVICE_TYPE_NO_CONST(test_ref_cache_post_load_init);
+
+SERVICE_TYPE(test_ref_cache_post_load_init) * ref_cache_init;
+    ref_cache_init = nullptr;
+
+  ASSERT_FALSE(
+      reg->acquire("test_ref_cache_post_load_init",
+                   reinterpret_cast<my_h_service *>(
+                       const_cast<ref_cache_init_type_t **>(&ref_cache_init))));
+
+  ASSERT_FALSE(ref_cache_init->mysql_test_ref_cache_init());
+  if (ref_cache_init) {
+    ASSERT_FALSE(reg->release(reinterpret_cast<my_h_service>(
+        const_cast<ref_cache_init_type_t *>(ref_cache_init))));
+  }
+
```

### File: `unittest/gunit/components/mysql_server/test_reference_cache.cc`

**Changed lines:**
```diff
-  const char *service_names[] = {"mysql_test_foo", nullptr};
-  if (mysql_service_reference_caching_channel->create(service_names, &channel))
-    channel = nullptr;
+  // channel is created by mysql_test_ref_cache post load init
+  // since reference_caching_channel service provided by
+  // component_reference_cache can not be acquired yet cause we are before
+  // dyloader register step here
+  // although init() is empty, we still need to deinit,
+  // because channel was created by mysql_test_ref_cache_init post load init
+static DEFINE_BOOL_METHOD(mysql_test_ref_cache_init, ()) {
+  const char *service_names[] = {"mysql_test_foo", nullptr};
+  if (mysql_service_reference_caching_channel->create(service_names, &channel))
+    channel = nullptr;
+  return false;
+}
+
+BEGIN_SERVICE_IMPLEMENTATION(test_reference_cache,
+                             test_ref_cache_post_load_init)
+mysql_test_ref_cache_init END_SERVICE_IMPLEMENTATION();
+
-PROVIDES_SERVICE(test_reference_cache, mysql_test_foo)
-, PROVIDES_SERVICE(test_reference_cache, test_ref_cache_producer),
+PROVIDES_SERVICE(test_reference_cache, mysql_test_foo),
+    PROVIDES_SERVICE(test_reference_cache, test_ref_cache_post_load_init),
+    PROVIDES_SERVICE(test_reference_cache, test_ref_cache_producer),
```

### File: `unittest/gunit/components/mysql_server/test_reference_cache.h`

**Changed lines:**
```diff
+BEGIN_SERVICE_DEFINITION(test_ref_cache_post_load_init)
+DECLARE_BOOL_METHOD(mysql_test_ref_cache_init, ());
+END_SERVICE_DEFINITION(test_ref_cache_post_load_init)
+
```
