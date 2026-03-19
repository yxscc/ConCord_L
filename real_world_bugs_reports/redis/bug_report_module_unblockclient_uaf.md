## Summary

Redis core has a **heap-use-after-free** in `RM_UnblockClient()` (`src/module.c`) that can be triggered via the **Modules API** when:

- a module blocks a client with `RedisModule_BlockClientOnKeys(...)`, and
- the client disconnects, and
- a module background thread later calls `RedisModule_UnblockClient(bc, ...)` using the stale `RedisModuleBlockedClient*` handle.

This was first suggested by static analysis of the blocking/unblocking concurrency path, and confirmed with an ASan-based reproducer.

## Lifecycle / concurrency timeline (event sequence)

Minimal event sequence leading to UAF:

1. Client sends module command `race.trigger <key>`.
2. Module calls `RedisModule_BlockClientOnKeys(...)` and obtains `RedisModuleBlockedClient *bc`.
3. Module spawns a background `pthread` that keeps a copy of `bc` and will later call `RedisModule_UnblockClient(bc, ...)`.
4. Client disconnects immediately.
5. Redis main thread processes module-unblocked clients in the event loop (`beforeSleep()` → `blockedBeforeSleep()` → `moduleHandleBlockedClients()`), and **frees the `bc` object** (`zfree(bc)`).
6. Background thread wakes up later and calls `RedisModule_UnblockClient(bc, ...)`.
7. `RM_UnblockClient()` dereferences the freed `bc` and triggers **heap-use-after-free**.

## Harmfulness / Impact

- **High**: can crash the Redis server process (DoS). Under non-sanitized builds this is still **undefined behavior** and may lead to memory corruption depending on timing and allocator reuse.

## User triggerability

- **Yes, user-triggerable** in deployments that have a module loaded which spawns background threads and calls `RedisModule_UnblockClient(...)`.
- Trigger action is a normal client behavior: execute the module command and **disconnect immediately**.
- While loading a module is typically an operator/admin action, the crash can be triggered by an unprivileged client once the module is present.

## Affected code

- `src/module.c` `RM_UnblockClient(RedisModuleBlockedClient *bc, void *privdata)`

## Tested version

- Redis branch: `unstable`
- Commit: `16068d6b6312bdd6c191afbed703b2296df4909b`
- Repo state: clean `origin/unstable` checkout

## Reproduction artifacts

Stored outside the Redis repo to keep upstream tree clean:

- Repro directory: `/home/ConCord/repros/redis/module_unblock_race/`
  - `repro_module.c` / `repro_module.so`
  - `repro_script.py`
  - `run.sh`
  - `redis.log` (ASan crash output)

## How to reproduce (ASan)

### Build Redis with ASan

```bash
cd /home/ConCord/targets/redis
make -j"$(nproc)" SANITIZER=address
```

### Build the repro module

```bash
cd /home/ConCord/repros/redis/module_unblock_race
./compile.sh
```

### Run the reproducer (starts redis-server + runs client script)

```bash
cd /home/ConCord/repros/redis/module_unblock_race
./run.sh
```

### Expected result

`redis-server` aborts with AddressSanitizer reporting **heap-use-after-free** inside `RM_UnblockClient`.

## Observed output (ASan: alloc / free / use proof)

This is a single ASan report showing:

- **use**: UAF occurs in `RM_UnblockClient()` on the module thread
- **free**: `RedisModuleBlockedClient` is freed by the main thread in `moduleHandleBlockedClients()`
- **alloc**: the same object was allocated in `moduleBlockClient()` during `RM_BlockClientOnKeys()`

From `/home/ConCord/repros/redis/module_unblock_race/redis.log`:

```text
==1901551==ERROR: AddressSanitizer: heap-use-after-free on address 0x60c00000ba94
...
SUMMARY: AddressSanitizer: heap-use-after-free /home/ConCord/targets/redis/src/module.c:8507 in RM_UnblockClient
==1901551==ABORTING
```

Key stack frames from the same report:

```text
READ (use-after-free) in module thread:
  #0 RM_UnblockClient /home/ConCord/targets/redis/src/module.c:8507
  #1 RaceThread (/home/ConCord/repros/redis/module_unblock_race/repro_module.so+0xbec3)

FREED by main thread:
  #0 __interceptor_free
  #1 zfree /home/ConCord/targets/redis/src/zmalloc.c:477
  #3 moduleHandleBlockedClients /home/ConCord/targets/redis/src/module.c:8649
  #4 blockedBeforeSleep /home/ConCord/targets/redis/src/blocked.c:782

ALLOCATED by main thread:
  #1 zcalloc /home/ConCord/targets/redis/src/zmalloc.c:314
  #3 moduleBlockClient /home/ConCord/targets/redis/src/module.c:8033
  #4 RM_BlockClientOnKeys /home/ConCord/targets/redis/src/module.c:8432
  #5 RaceCommand (/home/ConCord/repros/redis/module_unblock_race/repro_module.so+0xbf72)
```

## Notes

- This reproducer uses a minimal module that blocks on keys and spawns a background `pthread` which calls `RedisModule_UnblockClient` after the client disconnect path has had time to run.
- No Redis core source modifications are required to reproduce; Redis is tested at a clean `origin/unstable` checkout.

## API contract / classification note

This report assumes that calling `RedisModule_UnblockClient()` from a module-created thread is a supported use case (the core code comments mention this pattern).
If the intended contract is that a `RedisModuleBlockedClient*` handle becomes invalid after client disconnect and modules must synchronize externally, then the crash can be classified as "module API misuse".
However, even in that case, the current behavior is a **core-level UAF** and could be considered for defensive hardening (e.g., making stale handles fail safely rather than dereferencing freed memory).

## Non-ASan behavior

On a non-sanitized (release) build, the reproducer did not reliably crash in my runs; behavior is consistent with undefined behavior that may or may not manifest as an immediate crash depending on timing and allocator reuse.


