# MYSQL-GH-a81f251dd8ef - MySQL GitHub Commit

## Title
WL#16918 Dynamic Loader improvement

- **SHA**: `a81f251dd8ef12aab5ce6a11c5351a02d162979a`
- **Author**: Krzysztof Horszczaruk
- **Date**: 2025-05-21T13:53:28.000+02:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
WL#16918 Dynamic Loader improvement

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
       component_scheduler
       component_telemetry
       component_group_replication_elect_prefers_most_updated
       component_group_replication_resource_manager
       component_option_tracker
  f. _no_lock removed from sql/rpl_opt_tracker.cc file
     (which is a part of WL#16529: Replication Feature Usage),
  g. doxygen part added documenting modified dyloader load/unload
     operation order
  h. doxygen part added on _no_lock registry API depracation
  i. MTR tests added
  j. packaging information updated

Change-Id: Ie17b7ee5a569bbd899ca48aea7adb214fde6cfbc
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a81f251dd8ef12aab5ce6a11c5351a02d162979a