# [Bug] endpoint_discovery_poller: thread creation failure leaves running=true and joins uninitialized thread

## Summary
If `endpointDiscoveryPoller_create` fails to start its worker thread (e.g., due to resource limits), it still sets `running = true` and returns `CELIX_BUNDLE_EXCEPTION` **after** partially updating the poller. Later `endpointDiscoveryPoller_destroy` will unconditionally `celixThread_join(poller->pollerThread)` on an uninitialized thread handle, causing crashes/undefined behavior. Also, `running` remains true, so other code paths may assume the thread is active when it never started.

## Component
- File: `bundles/remote_services/discovery_common/src/endpoint_discovery_poller.c`
- Functions:
  - `endpointDiscoveryPoller_create`
  - `endpointDiscoveryPoller_destroy`

## Root Cause
1) In `endpointDiscoveryPoller_create`, `running` is set to true before thread creation. The code accumulates `status += celixThread_create(...)`; if thread creation fails, it converts to `CELIX_BUNDLE_EXCEPTION` but leaves `running` true and `pollerThread` uninitialized.
2) `endpointDiscoveryPoller_destroy` always executes:
   ```
   poller->running = false;
   celixThread_join(poller->pollerThread, NULL);
   ```
   If creation failed, `pollerThread` was never initialized → join on garbage → crash/UB.

### Code excerpts
```
115:122:bundles/remote_services/discovery_common/src/endpoint_discovery_poller.c
(*poller)->running = true;
status += celixThread_create(&(*poller)->pollerThread, NULL, endpointDiscoveryPoller_performPeriodicPoll, *poller);
...
if(status != CELIX_SUCCESS){
    status = CELIX_BUNDLE_EXCEPTION; // but running stays true, thread handle uninit
}
```

```
130:136:bundles/remote_services/discovery_common/src/endpoint_discovery_poller.c
poller->running = false;
celixThread_join(poller->pollerThread, NULL); // uninitialized if create failed
```

## Reproduction (deterministic by forcing thread creation failure)
1) Instrument `celixThread_create` to simulate failure (e.g., return `CELIX_BUNDLE_EXCEPTION` or `ENOMEM`) or run under strict ulimit to deny thread creation.
2) Call `endpointDiscoveryPoller_create` with valid inputs; it returns `CELIX_BUNDLE_EXCEPTION`.
3) Call `endpointDiscoveryPoller_destroy` on the partially constructed poller → crash in `celixThread_join` due to invalid thread handle.

## Impact
- Crashes/UB on cleanup when thread creation fails (low-resource conditions are realistic in embedded/edge deployments).
- `running` flag set to true while no thread exists, causing incorrect behavior if the poller instance is used after a partial create.

## Suggested Fix
- Only set `running = true` after successful `celixThread_create`.
- If thread creation fails, unwind cleanly: set `running = false`, destroy `entries`, unlock/destroy mutex, and avoid calling `celixThread_join` in destroy on an uninitialized handle (guard with a flag).
- Alternatively, initialize `pollerThread` to `CELIX_THREAD_INVALID` and check before join.










