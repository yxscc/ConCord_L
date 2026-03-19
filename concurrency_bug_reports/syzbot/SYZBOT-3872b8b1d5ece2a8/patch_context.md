# Patch Context: SYZBOT-3872b8b1d5ece2a8

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=314eeb43e5f22856b281c91c966e51e5782a3498

### Commit Message
```
[PATCH] rcu: Add *_ONCE() and data_race() to rcu_node ->exp_tasks
 plus locking

There are lockless loads from the rcu_node structure's ->exp_tasks field,
so this commit causes all stores to use WRITE_ONCE() and all lockless
loads to use READ_ONCE() or data_race(), with the latter for debug
prints.  This code also did a unprotected traversal of the linked list
pointed into by ->exp_tasks, so this commit also acquires the rcu_node
structure's ->lock to properly protect this traversal.  This list was
traversed unprotected only when printing an RCU CPU stall warning for
an expedited grace period, so the odds of seeing this in production are
not all that high.

This data race was reported by KCSAN.

Signed-off-by: Paul E. McKenney <paulmck@kernel.org>
---
 kernel/rcu/tree_exp.h    | 19 +++++++++++--------
 kernel/rcu/tree_plugin.h |  8 ++++----
 2 files changed, 15 insertions(+), 12 deletions(-)
```

### File: `kernel/rcu/tree_exp.h`

**Changed lines:**
```diff
-	return rnp->exp_tasks == NULL &&
+	return READ_ONCE(rnp->exp_tasks) == NULL &&
-		rnp->exp_tasks = rnp->blkd_tasks.next;
+		WRITE_ONCE(rnp->exp_tasks, rnp->blkd_tasks.next);
-			READ_ONCE(rnp_root->expmask),
-			".T"[!!rnp_root->exp_tasks]);
+			data_race(rnp_root->expmask),
+			".T"[!!data_race(rnp_root->exp_tasks)]);
-					READ_ONCE(rnp->expmask),
-					".T"[!!rnp->exp_tasks]);
+					data_race(rnp->expmask),
+					".T"[!!data_race(rnp->exp_tasks)]);
-	struct task_struct *t;
+	unsigned long flags;
+	struct task_struct *t;
-	if (!rnp->exp_tasks)
+	if (!READ_ONCE(rnp->exp_tasks))
+	raw_spin_lock_irqsave_rcu_node(rnp, flags);
+	raw_spin_unlock_irqrestore_rcu_node(rnp, flags);
```

### File: `kernel/rcu/tree_plugin.h`

**Changed lines:**
```diff
-		rnp->exp_tasks = &t->rcu_node_entry;
+		WRITE_ONCE(rnp->exp_tasks, &t->rcu_node_entry);
-			rnp->exp_tasks = np;
+			WRITE_ONCE(rnp->exp_tasks, np);
-		rnp->exp_tasks);
+		READ_ONCE(rnp->exp_tasks));
-		rcu_wait(rnp->boost_tasks || rnp->exp_tasks);
+		rcu_wait(rnp->boost_tasks || READ_ONCE(rnp->exp_tasks));
```
