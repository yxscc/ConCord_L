# ConCord V5 Full Statistics

Total Samples: 1240


## Primary Mechanism

| Category | Count | % |
| --- | --- | --- |
| Deadlock | 330 | 26.61% |
| MemoryOrderFailure | 78 | 6.29% |
| LifecycleCoordinationFailure | 324 | 26.13% |
| StateGateFailure | 187 | 15.08% |
| MutualExclusionFailure | 240 | 19.35% |
| Unknown | 81 | 6.53% |

## Violation Form

| Category | Count | % |
| --- | --- | --- |
| AtomicityViolation | 71 | 5.73% |
| OrderViolation | 547 | 44.11% |
| DataRace | 185 | 14.92% |
| Deadlock | 331 | 26.69% |
| Unknown | 105 | 8.47% |
| MutualExclusionFailure | 1 | 0.08% |

## Vulnerability Type

| Category | Count | % |
| --- | --- | --- |
| Use-After-Free | 271 | 21.85% |
| Deadlock | 302 | 24.35% |
| Data-Race | 114 | 9.19% |
| Null-Pointer-Dereference | 116 | 9.35% |
| Double-Free | 6 | 0.48% |
| Resource-Leak | 18 | 1.45% |
| Logical-Deadlock | 16 | 1.29% |
| Incorrect-Synchronization | 327 | 26.37% |
| Other | 53 | 4.27% |
| Unknown | 17 | 1.37% |

## Actor Role Pair

| Category | Count | % |
| --- | --- | --- |
| Worker-Worker | 491 | 39.60% |
| Worker-Cleanup | 268 | 21.61% |
| Worker-Interrupt | 155 | 12.50% |
| Worker-CallbackTimer | 162 | 13.06% |
| Worker-ErrorHandling | 11 | 0.89% |
| Other | 28 | 2.26% |
| Unknown | 125 | 10.08% |

## Primitive Visibility

| Category | Count | % |
| --- | --- | --- |
| Tier3_Explicit | 626 | 50.48% |
| Tier2_ImplicitAPI | 304 | 24.52% |
| Tier1_AdHoc | 199 | 16.05% |
| Unknown | 111 | 8.95% |

## Protocol Level

| Category | Count | % |
| --- | --- | --- |
| Level-0 | 504 | 40.65% |
| Level-1 | 506 | 40.81% |
| Level-2 | 117 | 9.44% |
| Unknown | 113 | 9.11% |

## Fix Strategy

| Category | Count | % |
| --- | --- | --- |
| Mutex | 419 | 33.79% |
| Wait/Drain | 96 | 7.74% |
| Gating | 356 | 28.71% |
| Ordering | 173 | 13.95% |
| Refactor | 164 | 13.23% |
| Unknown | 32 | 2.58% |

## Boolean Triggers

| Trigger | True Count | True % |
| --- | --- | --- |
| async_boundary_present | 293 | 23.63% |
| cleanup_phase_involved | 433 | 34.92% |

## Secondary Tags (Mechanism)

| Tag | Frequency | % of Samples |
| --- | --- | --- |
| teardown_cliff | 423 | 34.11% |
| async_dispatch_semantics | 288 | 23.23% |
| state_machine_transition | 271 | 21.85% |
| cross_thread_ordering | 269 | 21.69% |
| interrupt_context | 204 | 16.45% |
| drain_barrier | 166 | 13.39% |
| lock_ordering_issue | 163 | 13.15% |
| check_then_act_window | 140 | 11.29% |
| wrong_lock_variant | 127 | 10.24% |
| readiness_gate | 115 | 9.27% |
| refcount_protocol | 65 | 5.24% |
| registration_protocol | 55 | 4.44% |
| wrong_scope_locking | 32 | 2.58% |
