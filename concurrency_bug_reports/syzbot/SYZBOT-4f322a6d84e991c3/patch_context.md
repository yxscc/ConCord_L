# Patch Context: SYZBOT-4f322a6d84e991c3

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ff57e98fb78ad94edafbdc7435f2d745e9e6bb5

### Commit Message
```
[PATCH] net/smc: Use a mutex for locking "struct smc_pnettable"

smc_pnetid_by_table_ib() uses read_lock() and then it calls smc_pnet_apply_ib()
which, in turn, calls mutex_lock(&smc_ib_devices.mutex).

read_lock() disables preemption. Therefore, the code acquires a mutex while in
atomic context and it leads to a SAC bug.

Fix this bug by replacing the rwlock with a mutex.

Reported-and-tested-by: syzbot+4f322a6d84e991c38775@syzkaller.appspotmail.com
Fixes: 64e28b52c7a6 ("net/smc: add pnet table namespace support")
Confirmed-by: Tony Lu <tonylu@linux.alibaba.com>
Signed-off-by: Fabio M. De Francesco <fmdefrancesco@gmail.com>
Acked-by: Karsten Graul <kgraul@linux.ibm.com>
Link: https://lore.kernel.org/r/20220223100252.22562-1-fmdefrancesco@gmail.com
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 net/smc/smc_pnet.c | 42 +++++++++++++++++++++---------------------
 net/smc/smc_pnet.h |  2 +-
 2 files changed, 22 insertions(+), 22 deletions(-)
```

### File: `net/smc/smc_pnet.c`

**Changed lines:**
```diff
-	write_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	write_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
-	write_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	write_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
-	write_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	write_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
-	write_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-		write_unlock(&pnettable->lock);
+		mutex_unlock(&pnettable->lock);
-		write_unlock(&pnettable->lock);
+		mutex_unlock(&pnettable->lock);
-	write_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-		write_unlock(&pnettable->lock);
+		mutex_unlock(&pnettable->lock);
-		write_unlock(&pnettable->lock);
+		mutex_unlock(&pnettable->lock);
-	read_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	read_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
-	rwlock_init(&pnettable->lock);
+	mutex_init(&pnettable->lock);
-	read_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	read_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
-	read_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	read_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
-	read_lock(&pnettable->lock);
+	mutex_lock(&pnettable->lock);
-	read_unlock(&pnettable->lock);
+	mutex_unlock(&pnettable->lock);
```

### File: `net/smc/smc_pnet.h`

**Changed lines:**
```diff
-	rwlock_t lock;
+	struct mutex lock;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5c1ee569660d4a205dced9cb4d0306b907fb7599

### Commit Message
```
[PATCH 1/4] cgroup/cpuset: Fix a race between cpuset_attach() and cpu
 hotplug
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

As previously discussed(https://lkml.org/lkml/2022/1/20/51),
cpuset_attach() is affected with similar cpu hotplug race,
as follow scenario:

     cpuset_attach()				cpu hotplug
    ---------------------------            ----------------------
    down_write(cpuset_rwsem)
    guarantee_online_cpus() // (load cpus_attach)
					sched_cpu_deactivate
					  set_cpu_active()
					  // will change cpu_active_mask
    set_cpus_allowed_ptr(cpus_attach)
      __set_cpus_allowed_ptr_locked()
       // (if the intersection of cpus_attach and
         cpu_active_mask is empty, will return -EINVAL)
    up_write(cpuset_rwsem)

To avoid races such as described above, protect cpuset_attach() call
with cpu_hotplug_lock.

Fixes: be367d099270 ("cgroups: let ss->can_attach and ss->attach do whole threadgroups at a time")
Cc: stable@vger.kernel.org # v2.6.32+
Reported-by: Zhao Gongyi <zhaogongyi@huawei.com>
Signed-off-by: Zhang Qiao <zhangqiao22@huawei.com>
Acked-by: Waiman Long <longman@redhat.com>
Reviewed-by: Michal Koutný <mkoutny@suse.com>
Signed-off-by: Tejun Heo <tj@kernel.org>
---
 kernel/cgroup/cpuset.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `kernel/cgroup/cpuset.c`

**Changed lines:**
```diff
+	cpus_read_lock();
+	cpus_read_unlock();
```

### File: `kernel/cgroup/cgroup.c`

**Changed lines:**
```diff
+	/*
+	 * Spawning a task directly into a cgroup works by passing a file
+	 * descriptor to the target cgroup directory. This can even be an O_PATH
+	 * file descriptor. But it can never be a cgroup.procs file descriptor.
+	 * This was done on purpose so spawning into a cgroup could be
+	 * conceptualized as an atomic
+	 *
+	 *   fd = openat(dfd_cgroup, "cgroup.procs", ...);
+	 *   write(fd, <child-pid>, ...);
+	 *
+	 * sequence, i.e. it's a shorthand for the caller opening and writing
+	 * cgroup.procs of the cgroup indicated by @dfd_cgroup. This allows us
+	 * to always use the caller's credentials.
+	 */
```

### File: `kernel/cgroup/cgroup-v1.c`

**Changed lines:**
```diff
+	struct cgroup_file_ctx *ctx;
-	if ((of->file->f_cred->user_ns != &init_user_ns) ||
-	    !capable(CAP_SYS_ADMIN))
+	ctx = of->priv;
+	if ((ctx->ns->user_ns != &init_user_ns) ||
+	    !file_ns_capable(of->file, &init_user_ns, CAP_SYS_ADMIN))
```

### File: `kernel/cgroup/cpuset.c`

**Changed lines:**
```diff
-/**
- * cpuset_node_allowed - Can we allocate on a memory node?
+/*
+ * __cpuset_node_allowed - Can we allocate on a memory node?
-/**
- * cpuset_memory_pressure_bump - keep stats of per-cpuset reclaims.
+/*
+ * __cpuset_memory_pressure_bump - keep stats of per-cpuset reclaims.
- **/
+ */
```
