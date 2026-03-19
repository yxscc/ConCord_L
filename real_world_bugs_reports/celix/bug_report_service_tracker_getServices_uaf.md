# [Bug] Celix ServiceTracker returns dangling pointers via `serviceTracker_getServices` on concurrent unregister (deprecated API doesn’t retain useCount)

### Summary
`serviceTracker_getServices` (deprecated) returns an array of service pointers without retaining useCount for tracked entries. When another thread unregisters the same service, `serviceTracker_untrackTracked` ungets and frees the tracked entry; previously returned pointers in the array become dangling, causing UAF/crash.

### Component
- File: `libs/framework/src/service_tracker.c`
- API: `serviceTracker_getServices` (deprecated but callable)
- Scenario: concurrent “get services array” vs “unregister service”

### Root Cause
1. The array returned by `serviceTracker_getServices` contains raw pointers; no useCount bump/retain is done.  
2. `serviceTracker_untrackTracked` frees tracked entries after unget; callers still holding the array can dereference freed objects.  
3. API remains callable despite being deprecated; multithreaded consumers can hit UAF.

Key code reference (same unregister path as in getService):
```502:575:libs/framework/src/service_tracker.c
static void serviceTracker_untrackTracked(...) {
    ...
    bundleContext_ungetService(tracker->context, tracked->reference, &ungetSuccess);
    bundleContext_ungetServiceReference(tracker->context, tracked->reference);
    assert(tracked->useCount == 1);
    ... // free(tracked)
}
```

### Reproduction (self-contained gtest)

```cpp
TEST(ServiceTrackerUafRepro, DeprecatedGetServicesUaf) {
    struct dummy { uint64_t magic; };
    celix_properties_t* props = celix_properties_create();
    celix_properties_setBool(props, CELIX_FRAMEWORK_CLEAN_CACHE_DIR_ON_CREATE, true);
    celix_properties_set(props, CELIX_FRAMEWORK_CACHE_DIR, ".cacheServiceTrackerUafArr");
    celix_framework_t* fw = celix_frameworkFactory_createFramework(props);
    auto* ctx = celix_framework_getFrameworkContext(fw);

    auto* svc = static_cast<dummy*>(malloc(sizeof(dummy)));
    long svcId = celix_bundleContext_registerService(ctx, svc, "dummy_uaf_arr", nullptr);

    int handle = 0;
    service_tracker_customizer_pt cust = nullptr;
    ASSERT_EQ(CELIX_SUCCESS, serviceTrackerCustomizer_create(&handle, nullptr, nullptr, nullptr, nullptr, &cust));
    service_tracker_t* tracker = nullptr;
    ASSERT_EQ(CELIX_SUCCESS, serviceTracker_create(ctx, "dummy_uaf_arr", cust, &tracker));
    ASSERT_EQ(CELIX_SUCCESS, serviceTracker_open(tracker));

    std::atomic<bool> stop{false};
    std::thread tGet([&] {
        while (!stop.load()) {
            celix_array_list_t* arr = serviceTracker_getServices(tracker);
            if (arr) {
                for (int i = 0; i < celix_arrayList_size(arr); ++i) {
                    auto* s = static_cast<dummy*>(celix_arrayList_get(arr, i));
                    if (s) s->magic = 0xCAFEBABECAFED00DULL;
                }
                celix_arrayList_destroy(arr);
            }
        }
    });
    std::thread tUnreg([&] {
        for (int i = 0; i < 2000 && !stop.load(); ++i) {
            celix_bundleContext_unregisterService(ctx, svcId);
            free(svc);
            svc = static_cast<dummy*>(malloc(sizeof(dummy)));
            svcId = celix_bundleContext_registerService(ctx, svc, "dummy_uaf_arr", nullptr);
        }
        stop.store(true);
    });
    tUnreg.join();
    stop.store(true);
    tGet.join();

    celix_bundleContext_unregisterService(ctx, svcId);
    free(svc);
    serviceTracker_close(tracker);
    serviceTracker_destroy(tracker);
    serviceTrackerCustomizer_destroy(cust);
    celix_frameworkFactory_destroyFramework(fw);
}
```

Build & run (Debug/ASan recommended):
```
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug -DENABLE_TESTING=ON -DBUILD_TESTING=ON
cmake --build build --target test_framework -j4
cd build && ./libs/framework/gtest/test_frameworkd --gtest_filter=*ServiceTrackerUafRepro.DeprecatedGetServicesUaf*
```

Expected result: runtime crash such as `free(): invalid size` (exit 134) or ASan UAF, showing `serviceTracker_getServices` can return freed pointers when unregister races.

### Impact
- Callers using the returned array may dereference freed objects under concurrency, leading to crashes or wrong behavior.

### Notes
- No fix proposed; options include disabling the API, adding useCount protection, or clearly documenting it as non-thread-safe.










