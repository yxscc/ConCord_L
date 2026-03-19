# Patch Context: SYZBOT-78b902c73c69102c

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=430ac66eb4c5b5c4eb846b78ebf65747510b30f1

### Commit Message
```
[PATCH] net/9p/trans_fd.c: fix race-condition by flushing workqueue
 before the kfree()

The patch adds the flush in p9_mux_poll_stop() as it the function used by
p9_conn_destroy(), in turn called by p9_fd_close() to stop the async
polling associated with the data regarding the connection.

Link: http://lkml.kernel.org/r/20180720092730.27104-1-tomasbortoli@gmail.com
Signed-off-by: Tomas Bortoli <tomasbortoli@gmail.com>
Reported-by: syzbot+39749ed7d9ef6dfb23f6@syzkaller.appspotmail.com
To: Eric Van Hensbergen <ericvh@gmail.com>
To: Ron Minnich <rminnich@sandia.gov>
To: Latchesar Ionkov <lucho@ionkov.net>
Cc: Yiwen Jiang <jiangyiwen@huwei.com>
Cc: stable@vger.kernel.org
Signed-off-by: Dominique Martinet <dominique.martinet@cea.fr>
---
 net/9p/trans_fd.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `net/9p/trans_fd.c`

**Changed lines:**
```diff
+
+	flush_work(&p9_poll_work);
```
