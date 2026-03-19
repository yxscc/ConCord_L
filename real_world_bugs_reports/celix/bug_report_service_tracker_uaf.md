# [Bug] Celix ServiceTracker returns dangling pointers / UAF on concurrent unregister (deprecated API doesn’t retain useCount)

### Summary
`serviceTracker_getService` (deprecated) returns the service pointer without retaining `tracked->useCount` or waiting for ongoing unregister. If another thread unregisters the same service, `serviceTracker_untrackTracked` waits for useCount to drop to 1, then calls `bundleContext_ungetService` and frees `tracked`. Any caller still using the old pointer hits freed memory → UAF.

### Component
- File: `libs/framework/src/service_tracker.c`
- API: `serviceTracker_getService` (deprecated but still callable)
- Scenario: concurrent “get service” vs “unregister service”

### Root Cause
1. `serviceTracker_getService` only locks the list and returns `tracked->service`; it does not bump useCount or keep the entry alive.  
2. `serviceTracker_untrackTracked` waits for useCount, then ungets and frees the tracked entry; previously returned raw pointers become dangling.  
3. The function is marked “TODO deprecated warning -> not locked” but is neither disabled nor concurrency-safe, so multithreaded callers (common in async callbacks) hit UAF.

Key code excerpts:

```20:78:libs/framework/src/service_tracker.c
// returns raw pointer, no useCount retain
void *serviceTracker_getService(service_tracker_t* tracker) {
    //TODO deprecated warning -> not locked
    void *service = NULL;
    celixThreadMutex_lock(&tracker->state.mutex);
    ... // find tracked->service
    celixThreadMutex_unlock(&tracker->state.mutex);
    return service;
}
```

```502:575:libs/framework/src/service_tracker.c
// unregister path eventually frees tracked
static void serviceTracker_untrackTracked(...) {
    serviceTracker_invokeRemovingService(tracker, tracked);
    ...
    celixThreadMutex_lock(&tracked->mutex);
    while (tracked->useCount > 1) {
        celixThreadCondition_wait(&tracked->useCond, &tracked->mutex);
    }
    celixThreadMutex_unlock(&tracked->mutex);

    bundleContext_ungetService(tracker->context, tracked->reference, &ungetSuccess);
    bundleContext_ungetServiceReference(tracker->context, tracked->reference);
    assert(tracked->useCount == 1);
    ... // destroy mutex/cond & free(tracked)
}
```

### Reproduction (self-contained, suitable for Issue review)

See split reports:
- `bug_report_service_tracker_getService_uaf.md`
- `bug_report_service_tracker_getServices_uaf.md`

### Impact
- Callers may get freed service pointers under concurrency, leading to crashes or wrong behavior.  
- Misuse risk is high because the deprecated API is still callable and older code may rely on it.

### Notes
- No fix is proposed here; options include disabling the API, adding useCount protection, or clearly documenting it as non-thread-safe.

