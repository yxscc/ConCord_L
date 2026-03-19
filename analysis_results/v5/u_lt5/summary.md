# ConCord V5 u_lt5 Statistics

Total Samples: 1166


## Primary Mechanism

| Category | Count | % |
| --- | --- | --- |
| Deadlock | 328 | 28.13% |
| MemoryOrderFailure | 78 | 6.69% |
| LifecycleCoordinationFailure | 323 | 27.70% |
| StateGateFailure | 187 | 16.04% |
| MutualExclusionFailure | 239 | 20.50% |
| Unknown | 11 | 0.94% |

## Violation Form

| Category | Count | % |
| --- | --- | --- |
| AtomicityViolation | 71 | 6.09% |
| OrderViolation | 545 | 46.74% |
| DataRace | 185 | 15.87% |
| Deadlock | 329 | 28.22% |
| Unknown | 35 | 3.00% |
| MutualExclusionFailure | 1 | 0.09% |

## Vulnerability Type

| Category | Count | % |
| --- | --- | --- |
| Use-After-Free | 267 | 22.90% |
| Deadlock | 300 | 25.73% |
| Data-Race | 114 | 9.78% |
| Null-Pointer-Dereference | 96 | 8.23% |
| Double-Free | 4 | 0.34% |
| Resource-Leak | 16 | 1.37% |
| Logical-Deadlock | 16 | 1.37% |
| Incorrect-Synchronization | 323 | 27.70% |
| Other | 29 | 2.49% |
| Unknown | 1 | 0.09% |

## Actor Role Pair

| Category | Count | % |
| --- | --- | --- |
| Worker-Worker | 490 | 42.02% |
| Worker-Cleanup | 268 | 22.98% |
| Worker-Interrupt | 154 | 13.21% |
| Worker-CallbackTimer | 161 | 13.81% |
| Worker-ErrorHandling | 10 | 0.86% |
| Other | 26 | 2.23% |
| Unknown | 57 | 4.89% |

## Primitive Visibility

| Category | Count | % |
| --- | --- | --- |
| Tier3_Explicit | 623 | 53.43% |
| Tier2_ImplicitAPI | 301 | 25.81% |
| Tier1_AdHoc | 196 | 16.81% |
| Unknown | 46 | 3.95% |

## Protocol Level

| Category | Count | % |
| --- | --- | --- |
| Level-0 | 489 | 41.94% |
| Level-1 | 506 | 43.40% |
| Level-2 | 117 | 10.03% |
| Unknown | 54 | 4.63% |

## Fix Strategy

| Category | Count | % |
| --- | --- | --- |
| Mutex | 418 | 35.85% |
| Wait/Drain | 96 | 8.23% |
| Gating | 339 | 29.07% |
| Ordering | 171 | 14.67% |
| Refactor | 141 | 12.09% |
| Unknown | 1 | 0.09% |

## Boolean Triggers

| Trigger | True Count | True % |
| --- | --- | --- |
| async_boundary_present | 291 | 24.96% |
| cleanup_phase_involved | 430 | 36.88% |

## Secondary Tags (Mechanism)

| Tag | Frequency | % of Samples |
| --- | --- | --- |
| teardown_cliff | 423 | 36.28% |
| async_dispatch_semantics | 286 | 24.53% |
| state_machine_transition | 270 | 23.16% |
| cross_thread_ordering | 268 | 22.98% |
| interrupt_context | 202 | 17.32% |
| drain_barrier | 166 | 14.24% |
| lock_ordering_issue | 162 | 13.89% |
| check_then_act_window | 140 | 12.01% |
| wrong_lock_variant | 126 | 10.81% |
| readiness_gate | 115 | 9.86% |
| refcount_protocol | 65 | 5.57% |
| registration_protocol | 55 | 4.72% |
| wrong_scope_locking | 32 | 2.74% |
