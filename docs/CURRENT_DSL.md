# Current ConCord DSL Guide

Last updated: 2026-06-22

This document describes the DSL semantics that the current implementation
actually uses.  It is meant as the first reference when writing or reviewing
new `.concord` specs.  `docs/DSL_SPEC.md` remains the broader historical
specification, but this file records the latest binding and lock-matching
behavior.

## Design Model

The DSL has two responsibilities.

Topology describes which entry points may run in separate execution contexts
and which APIs impose ordering between them.  A topology should model kernel
mechanisms such as timers, workqueues, tasklets, RCU callbacks, joins, and
explicit ordering APIs.  It augments the CPG with `SPAWN` and `SYNC_BARRIER`
edges.

Patterns describe synchronization or lifetime mistakes over that augmented
graph.  A pattern should name observable events, bind the objects that connect
those events, and state the bug condition with predicates such as
`happens_before`, `may_concurrent`, or `not bracketed_by`.

Keep these roles separate.  Do not encode a bug by adding fake topology edges.
Do not encode thread creation by writing a large pattern.  Put possible
parallelism and ordering in `topology`; put missing synchronization or unsafe
state/lifetime access in `pattern`.

## File Shape

```concord
topology LinuxKernel {
    primitive Fork {
        trigger: call("queue_work", _, work);
        target: entry(work->func);
        data_flow: work;
    }

    primitive Join {
        trigger: call("cancel_work_sync", work);
        source: exit(work->func);
        data_flow: work;
    }
}

pattern ExampleMissingLock {
    use_topology: LinuxKernel;

    event Access matches read($obj->state)
                 or matches write($obj->state);

    event Lock matches call("mutex_lock", $obj->mutex);
    event Unlock matches call("mutex_unlock", $obj->mutex);

    check {
        not bracketed_by(Access, Lock, Unlock)
    }
}
```

A `.concord` file may contain multiple `topology` and `pattern` blocks.  The
runner merges all loaded specs before evaluation.

## Expressions

Supported expression forms:

| Form | Meaning |
| --- | --- |
| `$x` | Placeholder binding named `x`. |
| `name` | In call arguments, a named binding key. In entry/read/write contexts, usually a literal name. |
| `arg[N]` | The Nth call argument, mostly useful in topology data flow. |
| `$obj->field`, `$obj.field` | Member placeholder. Matches a member access and binds `obj` to the base expression. |
| `obj->field`, `obj.field` | Member expression using a named binding key or literal expression, depending on selector context. |
| `"literal"` | String literal in call function names and binding constraints such as `equal(lock, "global_lock")`. |

Important call-argument rule: bare names in `call(...)` are binders, not
literal constants.  For example:

```concord
event U matches call("mutex_unlock", iowarrior_open_disc_lock);
```

This matches any first argument and binds the key
`iowarrior_open_disc_lock` to the actual argument.  To require the literal
global lock, add a constraint:

```concord
check {
    equal(iowarrior_open_disc_lock, "iowarrior_open_disc_lock")
}
```

## Event Selectors

### `call`

```concord
event Free matches call("kfree", $obj)
              or matches call("*_free", $obj);
```

`call("name", ...)` matches call expressions whose textual signature contains
that function call.  The function name supports `*` wildcards.

Arguments:

| Argument form | Effect |
| --- | --- |
| `_` | Wildcard, does not bind. |
| `$obj` | Binds `obj` to the actual argument. |
| `$obj->field` | Matches only arguments ending in `->field`, and binds `obj` to the base. |
| `$obj.field` | Matches only arguments ending in `.field`, and binds `obj` to the base. |
| `name` | Binds key `name` to the actual argument. |
| `arg[N]` | Binds key `arg[N]` to the actual argument. |

The latest implementation is object-sensitive for member placeholders in call
arguments.  For example, `call("mutex_lock", $dev->mutex)` will not match
`mutex_lock(&global_lock)`, and it will bind `dev` when it matches
`mutex_lock(dev->mutex)`.

### `read`, `write`, and `access`

```concord
event ReadFlag matches read($dev->present);
event WriteFlag matches write($dev->present);
event AnyFlagAccess matches access($dev->present);
```

These selectors are heuristic statement matchers over CPG node signatures.

`write` checks the left side of an assignment.  `read` checks the right side of
an assignment when an assignment exists, and otherwise checks the whole
statement.  `access` checks the whole statement.

Member placeholders such as `$dev->present` bind the base object (`dev`) and
the field name constrains the match.  Plain placeholders such as `$x` match
member expressions first and identifiers otherwise.

There is no full pointer analysis.  A binding such as `dev` is a normalized
source expression, not a proven alias class.

### `entry` and `exit`

```concord
event OpenEntry matches entry(iowarrior_open);
event CallbackEntry matches entry($callback);
event CallbackExit matches exit(worker_fn);
```

`entry(func)` matches a function entry.  Boundary selector names are preferably
written without quotes, for example `entry(iowarrior_open)`.  The current
implementation also accepts quoted boundary names such as
`entry("iowarrior_open")` for compatibility with older focused specs.  Function
names in `call(...)` are still the ones that require quotes.

Some C2Graph outputs store function entries only as a function-like signature
such as `sctp_assoc_migrate(sctp_association *, sock *)`, without a
`functionDefName` property.  The matcher treats these signature nodes as
entries when the signature looks like a function definition, while avoiding
ordinary call sites such as `sctp_assoc_migrate(assoc, newsk)`.

`entry($callback)` matches targets of `SPAWN` edges after topology application.
It also records a spawn kind when one can be inferred, such as `timer`,
`workqueue`, `tasklet`, `kthread`, `pthread`, `rcu`, or `srcu`.

`exit(func)` matches return/exit-like nodes for a function.

## Topology Primitives

### `Fork`

```concord
primitive Fork {
    trigger: call("add_timer", timer);
    target: entry(timer->function);
    data_flow: timer;
}
```

`Fork` injects a `SPAWN` edge from the trigger call to the target entry.
The target can be a literal function, an argument-derived function, or a
handler resolved through `data_flow` and the work table.

Common sources for the work table include timer setup, work initialization,
function-pointer assignments, and callback registration patterns recognized by
the resolver.

### `Join`

```concord
primitive Join {
    trigger: call("del_timer_sync", timer);
    source: exit(timer->function);
    data_flow: timer;
}
```

`Join` injects a `SYNC_BARRIER` edge from the async source exit to the trigger
call.  This lets `joined` and `may_concurrent` distinguish synchronized teardown
from unsynchronized teardown.

### `Ordering`

```concord
primitive Ordering {
    pre: call("wake_up", wq);
    post: call("wait_event", wq, _);
}
```

`Ordering` injects `SYNC_BARRIER` edges from `pre` to `post`.  When the `pre`
and `post` calls share named parameters, the implementation checks whether the
bound argument values may refer to the same object before adding the edge.

## Pattern Checks

`check` blocks are conjunctive.  Every predicate in the block must be satisfied
for a report to be emitted.  You may separate predicates with newlines or
`and`.

Use `or matches` inside an `event` declaration for alternatives.  Do not rely
on `or` inside a `check` block as a real disjunction; the current parser does
not preserve branch semantics for check-level OR.

Negation forms:

```concord
not bracketed_by(Access, Lock, Unlock)
!happens_before(Cleanup, Use)
unless happens_before(SafePath, Use)
```

All three are parsed as negated predicates.

## Predicates

| Predicate | Current meaning |
| --- | --- |
| `may_reach(A, B)` | There is a graph path from `A` to `B`. |
| `happens_before(A, B)` | There is a candidate path from `A` to `B` over CFG, CG, SPAWN, and SYNC edges, with some fast rejection for obviously reversed order. |
| `happens_after(A, B)` | Equivalent to checking whether `B` can happen before `A`. |
| `ordered(A, B)` | The predicate engine considers `A` and `B` ordered in either direction. |
| `unordered(A, B)` | The predicate engine does not find an order between `A` and `B`. |
| `cross_spawn(A, B)` | The events cross a spawned execution context. |
| `joined(A, B)` | A join/sync path orders the spawned context and the other event. |
| `may_concurrent(A, B)` / `is_concurrent(A, B)` | `A` and `B` are unordered, cross a spawn relation, and are not joined. |
| `same_context(A, B)` | Predicate-engine same-context check. |
| `same_function(A, B)` | Both nodes have the same nonempty inferred function name. |
| `guarded_by(A, B)` | `B` dominates/protects `A` in the same function or through a caller path. |
| `lexically_before(A, B)` | Same file, same inferred function, positive line numbers, and `A.line < B.line`. |
| `bracketed_by(A, Lock, Unlock)` | There exists a compatible lock/unlock pair that surrounds `A` on CFG/CG paths. |
| `not_between(A, B, C)` | `A` and `C` are in the same file/function with `A.line < C.line`, and no compatible `B` event appears on a source line between them. |

Use `lexically_before` sparingly.  It is useful for same-function repair
patterns where the graph cannot connect simple sequential statements but the
source order is the mechanism, as in the iowarrior opened-check rule.  It does
not imply cross-thread concurrency.

Use `not_between` for local missing-cleanup or missing-synchronization shapes
where the bug is the absence of a required event in a source interval.  For
example, `not_between(InstallSources, FlushSources, DestroyPort)` means source
entries are installed before port destruction and no matching source flush
appears between those two statements in the same inferred function.  This is a
source-order predicate; it does not prove path feasibility or aliasing.

## `bracketed_by`

```concord
event Access matches read($dev->opened);
event Lock matches call("mutex_lock", $dev->mutex);
event Unlock matches call("mutex_unlock", $dev->mutex);

check {
    not bracketed_by(Access, Lock, Unlock)
}
```

`bracketed_by(Action, Lock, Unlock)` is true when all of these hold:

1. `Lock` can reach `Action` and `Action` can reach `Unlock` through CFG/CG.
2. The lock and unlock are in the same function as the action, or in a caller
   function recognized by the call-chain fallback.
3. Explicit user bindings are compatible across action, lock, and unlock.
4. If both lock and unlock have user bindings, they must share at least one
   binding key with the same value.  This prevents a lock on one object from
   pairing with an unlock on another object.
5. Binding constraints in the `check` block also apply to the matched group.

This is the current object-sensitive lock check.  It is still lightweight: it
does not prove aliases.  It uses normalized source expressions and binding
compatibility.

## Binding Compatibility

The matcher produces two binding maps.

`binding` includes automatic argument bindings such as `arg[0]`.
`user_binding` includes bindings that the DSL author explicitly named, such as
`dev`, `lock`, or `dev->mutex`.

Cross-event compatibility mainly uses `user_binding`.

Rules to remember:

1. The same binding key must have the same value across events.
2. Different binding keys do not imply equality unless a constraint says so.
3. Same-function events with the same key and same value are allowed, including
   ordinary local variables.
4. Globals and recognized spawn-entry parameters are allowed by the binding
   filter.
5. Member placeholders bind both the member key and, for call arguments, the
   base placeholder.  `call("mutex_lock", $dev->mutex)` can therefore be
   compatible with `read($dev->opened)`.

## Binding Constraints

Constraints live in `check` blocks and are evaluated over merged bindings.

| Constraint | Meaning |
| --- | --- |
| `equal(a, b)` | The resolved values are equal. |
| `not_equal(a, b)` | The resolved values are different. |
| `same_obj(a, b)` | Lightweight normalized-object equality. |
| `not_same_obj(a, b)` | Negated lightweight object equality. |
| `contains(container, member)` | `member` appears to be a field of `container`. |
| `member_of(member, container)` | Reverse spelling of `contains`. |
| `spawn_kind_is(callback, "timer")` | The spawn target came from the expected primitive kind. |

If a constraint cannot resolve one side, the current implementation skips that
constraint rather than failing the match.  Write events so important bindings
are explicit.

## Guard Declarations

```concord
guard WithLock protects Access when Lock on $dev;
```

Guards are evaluated and emitted as report evidence.  A satisfied guard means
the implementation found a guard node protecting the action by dominance or
call-chain reasoning.  An unsatisfied guard is a strong explanation signal.

Guards do not currently filter findings by themselves.  To require protection
or missing protection, use predicates such as `guarded_by` or
`not bracketed_by` in `check`.

## Current Limitations

1. No full alias analysis or points-to analysis.  Object identity is based on
   normalized source expressions and simple member/base relations.
2. Cross-entry concurrency exists only when topology creates it.  If there is no
   `SPAWN` or other topology edge, `may_concurrent` cannot infer a new thread by
   itself.
3. `read` and `write` are statement heuristics.  Complex macros and nested
   expressions may need source review.
4. Check-level OR should be avoided.  Split disjunctive mechanisms into
   separate patterns or separate event alternatives.
5. Constants in call arguments need explicit constraints because bare call
   arguments are binders.

## Writing Guidelines

Use the smallest event set that describes the mechanism.  Prefer state fields,
lifetime operations, and synchronization APIs over incidental line numbers.

Bind the object that carries the bug.  For Linux structs, patterns like
`$dev->present`, `$q->timer`, and `$runtime->lock` are usually better than
unbound `present` or `lock` names.

Use topology for parallelism.  If the bug needs two entries to run concurrently,
first make sure a topology primitive creates that relation.  If the topology is
missing, add or refine topology instead of overfitting the pattern.

Use `bracketed_by` for critical sections when the object/lock relationship is
visible in source expressions.  If the correct lock is not syntactically tied to
the object, add explicit constraints or keep the pattern focused until a better
abstraction exists.

Use `lexically_before` only for same-function source-order mechanisms where the
line order itself is the repair signal.

Keep focused and generalized specs separate.  A focused spec may use concrete
function names from a seed mechanism.  A generalized spec should be measured on
additional modules before it is merged into the main library.
