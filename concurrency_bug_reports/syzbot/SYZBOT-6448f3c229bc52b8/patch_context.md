# Patch Context: SYZBOT-6448f3c229bc52b8

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cddae808aeb77e5c29d22a8e0dfbdaed413f9e04

### Commit Message
```
[PATCH] block: pass a hd_struct to delete_partition

All callers have the hd_struct at hand, so pass it instead of performing
another lookup.

Signed-off-by: Christoph Hellwig <hch@lst.de>
Reviewed-by: Johannes Thumshirn <johannes.thumshirn@wdc.com>
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/blk.h             |  2 +-
 block/genhd.c           |  2 +-
 block/partitions/core.c | 22 ++++++++--------------
 3 files changed, 10 insertions(+), 16 deletions(-)
```

### File: `block/blk.h`

**Changed lines:**
```diff
-void delete_partition(struct gendisk *disk, int partno);
+void delete_partition(struct gendisk *disk, struct hd_struct *part);
```

### File: `block/genhd.c`

**Changed lines:**
```diff
-		delete_partition(disk, part->partno);
+		delete_partition(disk, part);
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
-void delete_partition(struct gendisk *disk, int partno)
+void delete_partition(struct gendisk *disk, struct hd_struct *part)
-	struct hd_struct *part;
-
-	if (partno >= ptbl->len)
-		return;
-	part = rcu_dereference_protected(ptbl->part[partno], 1);
-	if (!part)
-		return;
-
-	rcu_assign_pointer(ptbl->part[partno], NULL);
+	rcu_assign_pointer(ptbl->part[part->partno], NULL);
+	ret = -ENOMEM;
-	disk_put_part(part);
-		return -ENOMEM;
+		goto out_put_part;
-	delete_partition(bdev->bd_disk, partno);
+	delete_partition(bdev->bd_disk, part);
+out_put_part:
+	disk_put_part(part);
-		delete_partition(disk, part->partno);
+		delete_partition(disk, part);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9c7d619be5a002ea29c172df5e3c1227c22cbb41

### Commit Message
```
[PATCH 01/17] perf test: Fix basic bpf filtering test

BPF basic filtering test fails on s390x (when vmlinux debuginfo is
utilized instead of /proc/kallsyms)

Info:
- bpf_probe_load installs the bpf code at do_epoll_wait.
- For s390x, do_epoll_wait resolves to 3 functions including inlines.
  found inline addr: 0x43769e
  Probe point found: __s390_sys_epoll_wait+6
  found inline addr: 0x437290
  Probe point found: do_epoll_wait+0
  found inline addr: 0x4375d6
  Probe point found: __se_sys_epoll_wait+6
- add_bpf_event  creates evsel for every probe in a BPF object. This
  results in 3 evsels.

Solution:
- Expected result = 50% of the samples to be collected from epoll_wait *
  number of entries present in the evlist.

Committer testing:

  # perf test 42
  42: BPF filter                                            :
  42.1: Basic BPF filtering                                 : Ok
  42.2: BPF pinning                                         : Ok
  42.3: BPF prologue generation                             : Ok
  42.4: BPF relocation checker                              : Ok
  #

Signed-off-by: Sumanth Korikkar <sumanthk@linux.ibm.com>
Reviewed-by: Thomas Richter <tmricht@linux.ibm.com>
Tested-by: Arnaldo Carvalho de Melo <acme@redhat.com>
Cc: bpf@vger.kernel.org
Cc: Heiko Carstens <hca@linux.ibm.com>
Cc: Jiri Olsa <jolsa@redhat.com>
Cc: Sven Schnelle <svens@linux.ibm.com>
LPU-Reference: 20200817072754.58344-1-sumanthk@linux.ibm.com
Signed-off-by: Arnaldo Carvalho de Melo <acme@redhat.com>
---
 tools/perf/tests/bpf.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `tools/perf/tests/bpf.c`

**Changed lines:**
```diff
-	if (count != expect) {
+	if (count != expect * evlist->core.nr_entries) {
```

### File: `tools/perf/builtin-sched.c`

**Changed lines:**
```diff
-		timehist_update_runtime_stats(tr, t, tprev);
+		if (!cpu_list || test_bit(sample->cpu, cpu_bitmap))
+			timehist_update_runtime_stats(tr, t, tprev);
+		if (cpu_list && !test_bit(i, cpu_bitmap))
+			continue;
+
```

### File: `tools/perf/builtin-top.c`

**Changed lines:**
```diff
+#ifdef HAVE_LIBBPF_SUPPORT
+#endif
```

### File: `tools/perf/util/symbol.c`

**Changed lines:**
```diff
+		"mwait_idle_with_hints.constprop.0",
```

### File: `tools/perf/util/arm-spe-decoder/arm-spe-decoder.c`

**Changed lines:**
```diff
-			if ((idx == 1 || idx == 2 || idx == 3) &&
+			if ((idx == 2 || idx == 4 || idx == 8) &&
-			if ((idx == 1 || idx == 2 || idx == 3) &&
+			if ((idx == 2 || idx == 4 || idx == 8) &&
-			if ((idx == 1 || idx == 2 || idx == 3) &&
+			if ((idx == 2 || idx == 4 || idx == 8) &&
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-PERFORMANCE EVENTS SUBSYSTEM ARM64 PMU EVENTS
+PERFORMANCE EVENTS TOOLING ARM64
+R:	Mathieu Poirier <mathieu.poirier@linaro.org>
+R:	Leo Yan <leo.yan@linaro.org>
+F:	tools/build/feature/test-libopencsd.c
+F:	tools/perf/arch/arm*/
+F:	tools/perf/util/arm-spe*
+F:	tools/perf/util/cs-etm*
```

### File: `tools/perf/util/session.c`

**Changed lines:**
```diff
-	pr_debug("decomp (B): %ld to %ld\n", src_size, decomp_size);
+	pr_debug("decomp (B): %zd to %zd\n", src_size, decomp_size);
```

### File: `tools/perf/util/zstd.c`

**Changed lines:**
```diff
-			pr_err("failed to decompress (B): %ld -> %ld, dst_size %ld : %s\n",
+			pr_err("failed to decompress (B): %zd -> %zd, dst_size %zd : %s\n",
```

### File: `tools/perf/builtin-record.c`

**Changed lines:**
```diff
-	OPT_BOOLEAN(0, "no-bpf-event", &record.opts.no_bpf_event, "record bpf events"),
+	OPT_BOOLEAN(0, "no-bpf-event", &record.opts.no_bpf_event, "do not record bpf events"),
```

### File: `tools/perf/tests/parse-events.c`

**Changed lines:**
```diff
-	TEST_ASSERT_VAL("wrong exclude guest", !evsel->core.attr.exclude_guest);
+	TEST_ASSERT_VAL("wrong exclude guest", evsel->core.attr.exclude_guest);
-	TEST_ASSERT_VAL("wrong exclude guest", !evsel->core.attr.exclude_guest);
+	TEST_ASSERT_VAL("wrong exclude guest", evsel->core.attr.exclude_guest);
```

### File: `tools/perf/util/parse-events.c`

**Changed lines:**
```diff
+#include "perf.h"
+			if (!exclude_GH && !perf_guest)
+				eG = 1;
```

### File: `tools/perf/tests/parse-metric.c`

**Changed lines:**
```diff
+},
+{
+	.name	= NULL,
-D_FORTIFY_SOURCE=2 (which are omitted with DEBUG=Y).
```

### File: `tools/perf/util/stat-display.c`

**Changed lines:**
```diff
-		} else {
+		} else if (id > -1) {
```

### File: `tools/perf/util/parse-events.c`

**Changed lines:**
```diff
-	if (evsel) {
-		evsel->unit = info.unit;
-		evsel->scale = info.scale;
-		evsel->per_pkg = info.per_pkg;
-		evsel->snapshot = info.snapshot;
-		evsel->metric_expr = info.metric_expr;
-		evsel->metric_name = info.metric_name;
-		evsel->pmu_name = name ? strdup(name) : NULL;
-		evsel->use_uncore_alias = use_uncore_alias;
-		evsel->percore = config_term_percore(&evsel->config_terms);
-	}
-
-	return evsel ? 0 : -ENOMEM;
+	if (!evsel)
+		return -ENOMEM;
+
+	evsel->pmu_name = name ? strdup(name) : NULL;
+	evsel->use_uncore_alias = use_uncore_alias;
+	evsel->percore = config_term_percore(&evsel->config_terms);
+
+	if (parse_state->fake_pmu)
+		return 0;
+
+	evsel->unit = info.unit;
+	evsel->scale = info.scale;
+	evsel->per_pkg = info.per_pkg;
+	evsel->snapshot = info.snapshot;
+	evsel->metric_expr = info.metric_expr;
+	evsel->metric_name = info.metric_name;
+	return 0;
```

### File: `tools/perf/ui/browsers/hists.c`

**Changed lines:**
```diff
-single_entry:
+single_entry: {
+	}
```

### File: `tools/perf/util/cs-etm.c`

**Changed lines:**
```diff
-	if (etm->synth_opts.last_branch)
+	if (etm->synth_opts.last_branch) {
+		/*
+		 * We don't use the hardware index, but the sample generation
+		 * code uses the new format branch_stack with this field,
+		 * so the event attributes must indicate that it's present.
+		 */
+		attr.branch_sample_type |= PERF_SAMPLE_BRANCH_HW_INDEX;
+	}
```

### File: `tools/perf/util/intel-pt.c`

**Changed lines:**
```diff
-	if (pt->synth_opts.last_branch)
+	if (pt->synth_opts.last_branch) {
+		/*
+		 * We don't use the hardware index, but the sample generation
+		 * code uses the new format branch_stack with this field,
+		 * so the event attributes must indicate that it's present.
+		 */
+		attr.branch_sample_type |= PERF_SAMPLE_BRANCH_HW_INDEX;
+	}
```

### File: `tools/include/uapi/linux/perf_event.h`

**Changed lines:**
```diff
-#define PERF_MEM_SNOOPX_SHIFT	37
+#define PERF_MEM_SNOOPX_SHIFT	38
```

### File: `tools/perf/builtin-report.c`

**Changed lines:**
```diff
+	if (dump_trace)
+		report.tool.ordered_events = false;
+
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=08fc1ab6d748ab1a690fd483f41e2938984ce353

### Commit Message
```
[PATCH] block: fix locking in bdev_del_partition

We need to hold the whole device bd_mutex to protect against
other thread concurrently deleting out partition before we get
to it, and thus causing a use after free.

Fixes: cddae808aeb7 ("block: pass a hd_struct to delete_partition")
Reported-by: syzbot+6448f3c229bc52b82f69@syzkaller.appspotmail.com
Signed-off-by: Christoph Hellwig <hch@lst.de>
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/partitions/core.c | 27 +++++++++++++--------------
 1 file changed, 13 insertions(+), 14 deletions(-)
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
-	struct hd_struct *part;
-	int ret = 0;
-
-	part = disk_get_part(bdev->bd_disk, partno);
-	if (!part)
-		return -ENXIO;
+	struct hd_struct *part = NULL;
+	int ret;
-	ret = -ENOMEM;
-	bdevp = bdget(part_devt(part));
+	bdevp = bdget_disk(bdev->bd_disk, partno);
-		goto out_put_part;
+		return -ENOMEM;
+	mutex_lock_nested(&bdev->bd_mutex, 1);
+
+	ret = -ENXIO;
+	part = disk_get_part(bdev->bd_disk, partno);
+	if (!part)
+		goto out_unlock;
-	mutex_lock_nested(&bdev->bd_mutex, 1);
-	mutex_unlock(&bdev->bd_mutex);
-
+	mutex_unlock(&bdev->bd_mutex);
-out_put_part:
-	disk_put_part(part);
+	if (part)
+		disk_put_part(part);
```
