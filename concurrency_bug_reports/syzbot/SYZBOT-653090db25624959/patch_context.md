# Patch Context: SYZBOT-653090db25624959

## Section 1
- **Source**: https://github.com/congwang/linux/commit/2c19e526b6e13632395b1b60093c3100046f5409

### Commit Message
```
[PATCH] net_sched: hold rtnl lock for tcindex_partial_destroy_work()

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/sched/cls_tcindex.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `net/sched/cls_tcindex.c`

**Changed lines:**
```diff
+	rtnl_lock();
+	rtnl_unlock();
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b1be2e8cd290f620777bfdb8aa00890cd2fa02b5

### Commit Message
```
[PATCH] net_sched: hold rtnl lock in tcindex_partial_destroy_work()

syzbot reported a use-after-free in tcindex_dump(). This is due to
the lack of RTNL in the deferred rcu work. We queue this work with
RTNL in tcindex_change(), later, tcindex_dump() is called:

        fh = tp->ops->get(tp, t->tcm_handle);
	...
        err = tp->ops->change(..., &fh, ...);
        tfilter_notify(..., fh, ...);

but there is nothing to serialize the pending
tcindex_partial_destroy_work() with tcindex_dump().

Fix this by simply holding RTNL in tcindex_partial_destroy_work(),
so that it won't be called until RTNL is released after
tc_new_tfilter() is completed.

Reported-and-tested-by: syzbot+653090db2562495901dc@syzkaller.appspotmail.com
Fixes: 3d210534cc93 ("net_sched: fix a race condition in tcindex_destroy()")
Cc: Jamal Hadi Salim <jhs@mojatatu.com>
Cc: Jiri Pirko <jiri@resnulli.us>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/sched/cls_tcindex.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `net/sched/cls_tcindex.c`

**Changed lines:**
```diff
+	rtnl_lock();
+	rtnl_unlock();
```
