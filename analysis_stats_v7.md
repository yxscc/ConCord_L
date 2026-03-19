# Concurrency Bug Analysis Statistics (V7)

**Total Bugs Analyzed**: 1713

## Overview by System

| System | Count | Percentage |
|--------|-------|------------|
| Linux | 1212 | 70.8% |
| Firefox | 268 | 15.6% |
| MySQL | 233 | 13.6% |

## RQ1: Why Synchronization Fails

### Violation Form (Classic Taxonomy)

| Violation Form | Count | Percentage |
|----------------|-------|------------|
| DataRace | 624 | 36.4% |
| Deadlock | 458 | 26.7% |
| OrderViolation | 349 | 20.4% |
| AtomicityViolation | 275 | 16.1% |
| Unknown | 7 | 0.4% |

### Sync Error (What Synchronization Was Missing/Wrong)

| Sync Error | Count | Percentage |
|------------|-------|------------|
| Atomicity_Gap | 354 | 20.7% |
| Lock_Order_Violation | 296 | 17.3% |
| Inadequate_Lock | 277 | 16.2% |
| Missing_Lock | 266 | 15.5% |
| Missing_Wait_Drain | 252 | 14.7% |
| Missing_Barrier | 243 | 14.2% |
| Missing_Signal_Notify | 18 | 1.1% |
| Unknown | 7 | 0.4% |

## RQ2: Synchronization Primitives

### Primitive Category

| Category | Count | Percentage |
|----------|-------|------------|
| Explicit_Lock | 585 | 34.2% |
| Ad_Hoc | 417 | 24.3% |
| Implicit_API | 334 | 19.5% |
| Ordering_Primitive | 196 | 11.4% |
| Atomic_Op | 144 | 8.4% |
| Unknown | 37 | 2.2% |

### Top 20 Sync Primitives Involved

| Primitive | Count |
|-----------|-------|
| READ_ONCE | 165 |
| mutex_lock | 124 |
| mutex_unlock | 115 |
| WRITE_ONCE | 106 |
| rcu_read_lock | 76 |
| rcu_read_unlock | 54 |
| spin_lock | 48 |
| spin_lock_bh | 39 |
| mutex | 35 |
| lock_sock | 33 |
| rcu_dereference | 32 |
| spin_lock_irq | 29 |
| std::atomic | 26 |
| release_sock | 26 |
| spin_unlock | 24 |
| rcu_assign_pointer | 24 |
| call_rcu | 24 |
| atomic_read | 23 |
| spin_lock_irqsave | 23 |
| spin_unlock_irq | 22 |

## RQ3: How Are Concurrency Bugs Fixed

### Fix Strategy

| Fix Strategy | Count | Percentage |
|--------------|-------|------------|
| Refactor | 1066 | 62.2% |
| Add_Lock | 169 | 9.9% |
| Add_Barrier | 147 | 8.6% |
| Add_Wait_Drain | 103 | 6.0% |
| Change_Lock | 85 | 5.0% |
| Add_Atomic | 81 | 4.7% |
| Reorder_Lock | 42 | 2.5% |
| Unknown | 17 | 1.0% |
| Add_Signal | 3 | 0.2% |

## RQ4: Cross-system & Temporal Patterns

### Sync Error Distribution by System

| System | Atomicity_Gap | Inadequate_Lock | Lock_Order_Violation | Missing_Barrier | Missing_Lock | Missing_Signal_Notify | Missing_Wait_Drain | Unknown |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|
| Firefox | 59 | 35 | 39 | 44 | 52 | 11 | 27 | 1 |
| Linux | 233 | 211 | 226 | 183 | 152 | 6 | 196 | 5 |
| MySQL | 62 | 31 | 31 | 16 | 62 | 1 | 29 | 1 |

### Fix Strategy Distribution by System

| System | Add_Atomic | Add_Barrier | Add_Lock | Add_Signal | Add_Wait_Drain | Change_Lock | Refactor | Reorder_Lock | Unknown |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| Firefox | 34 | 1 | 20 | 2 | 4 | 4 | 196 | 7 | 0 |
| Linux | 32 | 146 | 110 | 1 | 82 | 74 | 729 | 23 | 15 |
| MySQL | 15 | 0 | 39 | 0 | 17 | 7 | 141 | 12 | 2 |

### Violation Form Distribution by System

| System | AtomicityViolation | DataRace | Deadlock | OrderViolation | Unknown |
|--------|-------|-------|-------|-------|-------|
| Firefox | 16 | 137 | 79 | 36 | 0 |
| Linux | 202 | 385 | 340 | 279 | 6 |
| MySQL | 57 | 102 | 39 | 34 | 1 |

## Impact: Vulnerability Type

| Vulnerability Type | Count | Percentage |
|--------------------|-------|------------|
| Use-After-Free | 542 | 31.6% |
| Deadlock | 445 | 26.0% |
| Data-Race | 438 | 25.6% |
| Incorrect-Synchronization | 262 | 15.3% |
| Null-Pointer-Dereference | 16 | 0.9% |
| Other | 4 | 0.2% |
| Resource-Leak | 3 | 0.2% |
| Double-Free | 3 | 0.2% |

## Label Confidence

| Confidence | Count | Percentage |
|------------|-------|------------|
| high | 1439 | 84.0% |
| med | 244 | 14.2% |
| low | 30 | 1.8% |