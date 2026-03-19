# Patch Context: SYZBOT-29ee8f76017ce6cf

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c11910783a1ea17e88777552ef146cace607b3c

### Commit Message
```
[PATCH] RDMA/ucma: Put a lock around every call to the rdma_cm layer

The rdma_cm must be used single threaded.

This appears to be a bug in the design, as it does have lots of locking
that seems like it should allow concurrency. However, when it is all said
and done every single place that uses the cma_exch() scheme is broken, and
all the unlocked reads from the ucma of the cm_id data are wrong too.

syzkaller has been finding endless bugs related to this.

Fixing this in any elegant way is some enormous amount of work. Take a
very big hammer and put a mutex around everything to do with the
ucma_context at the top of every syscall.

Fixes: 75216638572f ("RDMA/cma: Export rdma cm interface to userspace")
Link: https://lore.kernel.org/r/20200218210432.GA31966@ziepe.ca
Reported-by: syzbot+adb15cf8c2798e4e0db4@syzkaller.appspotmail.com
Reported-by: syzbot+e5579222b6a3edd96522@syzkaller.appspotmail.com
Reported-by: syzbot+4b628fcc748474003457@syzkaller.appspotmail.com
Reported-by: syzbot+29ee8f76017ce6cf03da@syzkaller.appspotmail.com
Reported-by: syzbot+6956235342b7317ec564@syzkaller.appspotmail.com
Reported-by: syzbot+b358909d8d01556b790b@syzkaller.appspotmail.com
Reported-by: syzbot+6b46b135602a3f3ac99e@syzkaller.appspotmail.com
Reported-by: syzbot+8458d13b13562abf6b77@syzkaller.appspotmail.com
Reported-by: syzbot+bd034f3fdc0402e942ed@syzkaller.appspotmail.com
Reported-by: syzbot+c92378b32760a4eef756@syzkaller.appspotmail.com
Reported-by: syzbot+68b44a1597636e0b342c@syzkaller.appspotmail.com
Signed-off-by: Jason Gunthorpe <jgg@mellanox.com>
---
 drivers/infiniband/core/ucma.c | 49 ++++++++++++++++++++++++++++++++--
 1 file changed, 47 insertions(+), 2 deletions(-)
```

### File: `drivers/infiniband/core/ucma.c`

**Changed lines:**
```diff
+	struct mutex		mutex;
+	mutex_init(&ctx->mutex);
+	mutex_destroy(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+		mutex_lock(&ctx->mutex);
+		mutex_unlock(&ctx->mutex);
-	} else
+	} else {
+		mutex_lock(&ctx->mutex);
-
+		mutex_unlock(&ctx->mutex);
+	}
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+		mutex_lock(&ctx->mutex);
+		mutex_unlock(&ctx->mutex);
+		mutex_lock(&ctx->mutex);
+		mutex_unlock(&ctx->mutex);
+		mutex_lock(&ctx->mutex);
+		mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&ctx->mutex);
+	mutex_unlock(&ctx->mutex);
+	mutex_lock(&mc->ctx->mutex);
+	mutex_unlock(&mc->ctx->mutex);
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cb6416592bc2a8b731dabcec0d63cda270764fc6

### Commit Message
```
[PATCH] dmaengine: stm32-dmamux: fix a potential buffer overflow

The bitfield dma_inuse is allocated of size dma_requests bits, thus a
valid bit address is from 0 to (dma_requests - 1).
When find_first_zero_bit() fails, it returns dma_requests as invalid
address.
Using such address for the following set_bit() is incorrect and, if
dma_requests is a multiple of BITS_PER_LONG, it will cause a buffer
overflow.
Currently this driver is only used in DT stm32h743.dtsi where a safe value
dma_requests=16 is not triggering the buffer overflow.

Fixed by checking the return value of find_first_zero_bit() _before_
using it.

Signed-off-by: Antonio Borneo <borneo.antonio@gmail.com>
Signed-off-by: Pierre-Yves MORDRET <pierre-yves.mordret@st.com>
Signed-off-by: Vinod Koul <vinod.koul@intel.com>
---
 drivers/dma/stm32-dmamux.c | 9 ++++++---
 1 file changed, 6 insertions(+), 3 deletions(-)
```

### File: `drivers/dma/stm32-dmamux.c`

**Changed lines:**
```diff
-	set_bit(mux->chan_id, dmamux->dma_inuse);
-	spin_unlock_irqrestore(&dmamux->lock, flags);
+		spin_unlock_irqrestore(&dmamux->lock, flags);
-		goto error;
+		goto error_chan_id;
+	set_bit(mux->chan_id, dmamux->dma_inuse);
+	spin_unlock_irqrestore(&dmamux->lock, flags);
+
+error_chan_id:
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3eb2ce825ea1ad89d20f7a3b5780df850e4be274

### Commit Message
```
[PATCH] Linux 4.16-rc7

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc6
+EXTRAVERSION = -rc7
```
