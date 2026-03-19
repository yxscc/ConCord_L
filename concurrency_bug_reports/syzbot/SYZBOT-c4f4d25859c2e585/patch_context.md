# Patch Context: SYZBOT-c4f4d25859c2e585

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=ee042be16cb455116d0fe99b77c6bc8baf87c8c6

### Commit Message
```
[PATCH] locking: Apply contention tracepoints in the slow path

Adding the lock contention tracepoints in various lock function slow
paths.  Note that each arch can define spinlock differently, I only
added it only to the generic qspinlock for now.

Signed-off-by: Namhyung Kim <namhyung@kernel.org>
Signed-off-by: Peter Zijlstra (Intel) <peterz@infradead.org>
Tested-by: Hyeonggon Yoo <42.hyeyoo@gmail.com>
Link: https://lkml.kernel.org/r/20220322185709.141236-3-namhyung@kernel.org
---
 kernel/locking/mutex.c        |  3 +++
 kernel/locking/percpu-rwsem.c |  5 +++++
 kernel/locking/qrwlock.c      |  9 +++++++++
 kernel/locking/qspinlock.c    |  5 +++++
 kernel/locking/rtmutex.c      | 11 +++++++++++
 kernel/locking/rwbase_rt.c    |  7 +++++++
 kernel/locking/rwsem.c        |  9 +++++++++
 kernel/locking/semaphore.c    | 15 ++++++++++++++-
 8 files changed, 63 insertions(+), 1 deletion(-)
```

### File: `kernel/locking/mutex.c`

**Changed lines:**
```diff
+	trace_contention_begin(lock, 0);
+	trace_contention_end(lock, 0);
+	trace_contention_end(lock, ret);
```

### File: `kernel/locking/percpu-rwsem.c`

**Changed lines:**
```diff
+#include <trace/events/lock.h>
+	trace_contention_begin(sem, LCB_F_PERCPU | LCB_F_READ);
+	trace_contention_end(sem, 0);
+	trace_contention_begin(sem, LCB_F_PERCPU | LCB_F_WRITE);
+	trace_contention_end(sem, 0);
```

### File: `kernel/locking/qrwlock.c`

**Changed lines:**
```diff
+#include <trace/events/lock.h>
+	trace_contention_begin(lock, LCB_F_SPIN | LCB_F_READ);
+
+
+	trace_contention_end(lock, 0);
+	trace_contention_begin(lock, LCB_F_SPIN | LCB_F_WRITE);
+
+
+	trace_contention_end(lock, 0);
```

### File: `kernel/locking/qspinlock.c`

**Changed lines:**
```diff
+#include <trace/events/lock.h>
+	trace_contention_begin(lock, LCB_F_SPIN);
+
+	trace_contention_end(lock, 0);
+
```

### File: `kernel/locking/rtmutex.c`

**Changed lines:**
```diff
+#include <trace/events/lock.h>
+
+	trace_contention_begin(lock, LCB_F_RT);
+
+
+	trace_contention_end(lock, ret);
+
+	trace_contention_begin(lock, LCB_F_RT);
+
+
+	trace_contention_end(lock, 0);
```

### File: `kernel/locking/rwbase_rt.c`

**Changed lines:**
```diff
+	trace_contention_begin(rwb, LCB_F_RT | LCB_F_READ);
+
+
+	trace_contention_end(rwb, ret);
+	trace_contention_begin(rwb, LCB_F_RT | LCB_F_WRITE);
+			trace_contention_end(rwb, -EINTR);
+	trace_contention_end(rwb, 0);
```

### File: `kernel/locking/rwsem.c`

**Changed lines:**
```diff
+#include <trace/events/lock.h>
+	trace_contention_begin(sem, LCB_F_READ);
+
+	trace_contention_end(sem, 0);
+	trace_contention_end(sem, -EINTR);
+	trace_contention_begin(sem, LCB_F_WRITE);
+
+	trace_contention_end(sem, 0);
+	trace_contention_end(sem, -EINTR);
```

### File: `kernel/locking/semaphore.c`

**Changed lines:**
```diff
+#include <trace/events/lock.h>
-static inline int __sched __down_common(struct semaphore *sem, long state,
+static inline int __sched ___down_common(struct semaphore *sem, long state,
+static inline int __sched __down_common(struct semaphore *sem, long state,
+					long timeout)
+{
+	int ret;
+
+	trace_contention_begin(sem, 0);
+	ret = ___down_common(sem, state, timeout);
+	trace_contention_end(sem, ret);
+
+	return ret;
+}
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ff91059932401894e6c86341915615c5eb0eca48

### Commit Message
```
[PATCH] bpf, sockmap: Prevent lock inversion deadlock in map delete
 elem

syzkaller started using corpuses where a BPF tracing program deletes
elements from a sockmap/sockhash map. Because BPF tracing programs can be
invoked from any interrupt context, locks taken during a map_delete_elem
operation must be hardirq-safe. Otherwise a deadlock due to lock inversion
is possible, as reported by lockdep:

       CPU0                    CPU1
       ----                    ----
  lock(&htab->buckets[i].lock);
                               local_irq_disable();
                               lock(&host->lock);
                               lock(&htab->buckets[i].lock);
  <Interrupt>
    lock(&host->lock);

Locks in sockmap are hardirq-unsafe by design. We expects elements to be
deleted from sockmap/sockhash only in task (normal) context with interrupts
enabled, or in softirq context.

Detect when map_delete_elem operation is invoked from a context which is
_not_ hardirq-unsafe, that is interrupts are disabled, and bail out with an
error.

Note that map updates are not affected by this issue. BPF verifier does not
allow updating sockmap/sockhash from a BPF tracing program today.

Fixes: 604326b41a6f ("bpf, sockmap: convert to generic sk_msg interface")
Reported-by: xingwei lee <xrivendell7@gmail.com>
Reported-by: yue sun <samsun1006219@gmail.com>
Reported-by: syzbot+bc922f476bd65abbd466@syzkaller.appspotmail.com
Reported-by: syzbot+d4066896495db380182e@syzkaller.appspotmail.com
Signed-off-by: Jakub Sitnicki <jakub@cloudflare.com>
Signed-off-by: Daniel Borkmann <daniel@iogearbox.net>
Tested-by: syzbot+d4066896495db380182e@syzkaller.appspotmail.com
Acked-by: John Fastabend <john.fastabend@gmail.com>
Closes: https://syzkaller.appspot.com/bug?extid=d4066896495db380182e
Closes: https://syzkaller.appspot.com/bug?extid=bc922f476bd65abbd466
Link: https://lore.kernel.org/bpf/20240402104621.1050319-1-jakub@cloudflare.com
---
 net/core/sock_map.c | 6 ++++++
 1 file changed, 6 insertio
```

### File: `net/core/sock_map.c`

**Changed lines:**
```diff
+	if (irqs_disabled())
+		return -EOPNOTSUPP; /* locks here are hardirq-unsafe */
+
+	if (irqs_disabled())
+		return -EOPNOTSUPP; /* locks here are hardirq-unsafe */
+
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=ddb2ffdc474a3000887dc776b971d04bde29decc

### Commit Message
```
[PATCH] libbpf: Define MFD_CLOEXEC if not available

Since its going directly to the syscall to avoid not having
memfd_create() available in some systems, do the same for its
MFD_CLOEXEC flags, defining it if not available.

This fixes the build in those systems, noticed while building perf on a
set of build containers.

Fixes: 9fa5e1a180aa639f ("libbpf: Call memfd_create() syscall directly")
Signed-off-by: Arnaldo Carvalho de Melo <acme@redhat.com>
Signed-off-by: Andrii Nakryiko <andrii@kernel.org>
Link: https://lore.kernel.org/bpf/ZfxZ9nCyKvwmpKkE@x1
---
 tools/lib/bpf/libbpf.c | 4 ++++
 1 file changed, 4 insertions(+)
```

### File: `tools/lib/bpf/libbpf.c`

**Changed lines:**
```diff
+#ifndef MFD_CLOEXEC
+#define MFD_CLOEXEC 0x0001U
+#endif
+
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=a51cd6bf8e10793103c5870ff9e4db295a843604

### Commit Message
```
[PATCH] arm64: bpf: fix 32bit unconditional bswap

In case when is64 == 1 in emit(A64_REV32(is64, dst, dst), ctx) the
generated insn reverses byte order for both high and low 32-bit words,
resuling in an incorrect swap as indicated by the jit test:

[ 9757.262607] test_bpf: #312 BSWAP 16: 0x0123456789abcdef -> 0xefcd jited:1 8 PASS
[ 9757.264435] test_bpf: #313 BSWAP 32: 0x0123456789abcdef -> 0xefcdab89 jited:1 ret 1460850314 != -271733879 (0x5712ce8a != 0xefcdab89)FAIL (1 times)
[ 9757.266260] test_bpf: #314 BSWAP 64: 0x0123456789abcdef -> 0x67452301 jited:1 8 PASS
[ 9757.268000] test_bpf: #315 BSWAP 64: 0x0123456789abcdef >> 32 -> 0xefcdab89 jited:1 8 PASS
[ 9757.269686] test_bpf: #316 BSWAP 16: 0xfedcba9876543210 -> 0x1032 jited:1 8 PASS
[ 9757.271380] test_bpf: #317 BSWAP 32: 0xfedcba9876543210 -> 0x10325476 jited:1 ret -1460850316 != 271733878 (0xa8ed3174 != 0x10325476)FAIL (1 times)
[ 9757.273022] test_bpf: #318 BSWAP 64: 0xfedcba9876543210 -> 0x98badcfe jited:1 7 PASS
[ 9757.274721] test_bpf: #319 BSWAP 64: 0xfedcba9876543210 >> 32 -> 0x10325476 jited:1 9 PASS

Fix this by forcing 32bit variant of rev32.

Fixes: 1104247f3f979 ("bpf, arm64: Support unconditional bswap")
Signed-off-by: Artem Savkov <asavkov@redhat.com>
Tested-by: Puranjay Mohan <puranjay12@gmail.com>
Acked-by: Puranjay Mohan <puranjay12@gmail.com>
Acked-by: Xu Kuohai <xukuohai@huawei.com>
Message-ID: <20240321081809.158803-1-asavkov@redhat.com>
Signed-off-by: Alexei Starovoitov <ast@kernel.org>
---
 arch/arm64/net/bpf_jit_comp.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `arch/arm64/net/bpf_jit_comp.c`

**Changed lines:**
```diff
-			emit(A64_REV32(is64, dst, dst), ctx);
+			emit(A64_REV32(0, dst, dst), ctx);
```
