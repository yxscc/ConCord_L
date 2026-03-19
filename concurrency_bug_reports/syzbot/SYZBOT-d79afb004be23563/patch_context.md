# Patch Context: SYZBOT-d79afb004be23563

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2ccbdf43d5e758f8493a95252073cf9078a5fea5

### Commit Message
```
[PATCH 1/2] clkdev: don't fail clkdev_alloc() if over-sized

Don't fail clkdev_alloc() if the strings are over-sized. In this case,
the entry will not match during lookup, so its useless. However, since
code fails if we return NULL leading to boot failure, return a dummy
entry with the connection and device IDs set to "bad".

Leave the warning so these problems can be found, and the useless
wasteful clkdev registrations removed.

Reported-by: Ron Economos <re@w6rz.net>
Reported-by: Guenter Roeck <linux@roeck-us.net>
Fixes: 8d532528ff6a ("clkdev: report over-sized strings when creating clkdev entries")
Closes: https://lore.kernel.org/linux-clk/7eda7621-0dde-4153-89e4-172e4c095d01@roeck-us.net.
Link: https://lore.kernel.org/r/28114882-f8d7-21bf-4536-a186e8d7a22a@w6rz.net
Tested-by: Ron Economos <re@w6rz.net>
Signed-off-by: Russell King (Oracle) <rmk+kernel@armlinux.org.uk>
---
 drivers/clk/clkdev.c | 11 +++++++++--
 1 file changed, 9 insertions(+), 2 deletions(-)
```

### File: `drivers/clk/clkdev.c`

**Changed lines:**
```diff
-	kfree(cla);
-	return NULL;
+
+	/*
+	 * Don't fail in this case, but as the entry won't ever match just
+	 * fill it with something that also won't match.
+	 */
+	strscpy(cla->con_id, "bad", sizeof(cla->con_id));
+	strscpy(cla->dev_id, "bad", sizeof(cla->dev_id));
+
+	return &cla->cl;
```

### File: `arch/arm/kernel/ftrace.c`

**Changed lines:**
```diff
+err_out:
-		/* FP points one word below parent's top of stack */
-		frame_pointer += 4;
+		/*
+		 * Usually, the stack frames are contiguous in memory but cases
+		 * have been observed where the next stack frame does not live
+		 * at 'frame_pointer + 4' as this code used to assume.
+		 *
+		 * Instead, dereference the field in the stack frame that
+		 * stores the SP of the calling frame: to avoid unbounded
+		 * recursion, this cannot involve any ftrace instrumented
+		 * functions, so use the __get_kernel_nofault() primitive
+		 * directly.
+		 */
+		__get_kernel_nofault(&frame_pointer,
+				     (unsigned long *)(frame_pointer - 8),
+				     unsigned long, err_out);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=632483ea8004edfadd035de36e1ab2c7c4f53158

### Commit Message
```
[PATCH] Add linux-next specific files for 20240520

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  375 +++
 Next/Trees        |  377 +++
 Next/merge.log    | 7363 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 8116 insertions(+)
 create mode 100644 Next/SHA1s
 create mode 100644 Next/Trees
 create mode 100644 Next/merge.log
 create mode 100644 localversion-next
```

### File: `Next/SHA1s`

**Changed lines:**
```diff
+Name		SHA1
+----		----
+origin		eb6a9339efeb6f3d2b5c86fdf2382cdc293eca2c
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	9ff3ffc369ed398f45a88673b81b2866c62c516f
+kbuild-current	89e5462bb5aee1e634a3d5bd41125809a929a486
+arc-current	e67572cd2204894179d89bd7b984072f19313b03
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	50449ca66cc5a8cbc64749cf4b9f3d3fc5f4b457
+arm-soc-fixes	5549d1e39989e2ba86c4775546d0bd8055746cfa
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	4cece764965020c22cff7665b18a012006359095
+sophgo-fixes	4cece764965020c22cff7665b18a012006359095
+m68k-current	ec8c8266373f6283a3e99b036aea7b9428480625
+powerpc-fixes	49a940dbdc3107fecd5e6d3063dc07128177e058
+s390-fixes	d65e1a0f305ba3e7aabf6261a37bb871790d9f93
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+net		4b377b4868ef17b040065bd468668c707d2477a5
+bpf		4b377b4868ef17b040065bd468668c707d2477a5
+ipsec		b6d2e438e16c7d4dbde08cfb2b95b0f3f325ba40
+netfilter	621cde16e49b3ecf7d59a8106a20aaebfb4a59a9
+ipvs		a26ff37e624d12e28077e5b24d2b264f62764ad6
+wireless	838c7b8f1f278404d9d684c34a8cb26dc41aaaa1
+wpan		07aa33988ad92fef79056f5ec30b9a0e4364b616
+rdma-fixes	ed30a4a51bb196781c8058073ea720133a65596f
+sound-current	5005ccd91b9e8a1faad54d13628588825ed031af
+sound-asoc-fixes	225468b9f96fe171a4210ce0da454d379e811625
+regmap-fixes	7ba822189e6060a8a2833b721d430f833bf0db43
+regulator-fixes	9bc443ee2d2d9a68fffe7d3ccca009b844dc07fd
+spi-fixes	ef13561d2b163ac0ae6befa53bca58a26dc3320b
+pci-current	f3d049b35b01fff656d720606fcbab0b819f26d1
+driver-core.current	ed30a4a51bb196781c8058073ea720133a65596f
+tty.current	8492bd91aa055907c67ef04f2b56f6dadd1f44bf
+usb.current	dd5a440a31fae6e459c0d6271dddd62825505361
+usb-serial-fixes	dd5a440a31fae6e459c0d6271dddd62825505361
+phy		bf6e4ee5c43690e4c5a8a057bbcd4ff986bed052
+staging.current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+iio-fixes	bb198e29fe75158990b7384fe3d30fe898da19cd
+counter-current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+char-misc.current	008ab3c53bc4f0b2f20013c8f6c204a3203d0b8b
+soundwire-fixes	e67572cd2204894179d89bd7b984072f19313b03
+thunderbolt-fixes	a38297e3fb012ddfa7ce0321a7e5a8daeb1872b6
+input-current	0537c8eef4f699aacdeb67c6181c66cccd63c7f5
+crypto-current	c6ab5c915da460c0397960af3c308386c3f3247b
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	72d7cb5c190befbb095bae7737e71560ec0fcaa6
+dmaengine-fixes	e67572cd2204894179d89bd7b984072f19313b03
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+mtd-fixes	d2d73a6dd17365c43e109263841f7c26da55cfb0
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	Url
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/rmk/linux.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#main
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/netfilter/nf.git#main
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#main
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+wpan		git	git://git.kernel.org/pub/scm/linux/kernel/git/wpan/wpan.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/pci/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 20 May 2024 08:35:33 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  94% (4681/4936)
+HEAD is now at ea5f6ad9ad96 Merge tag 'platform-drivers-x86-v6.10-1' of git://git.kernel.org/pub/scm/linux/kernel/git/pdx86/platform-drivers-x86
+Merging origin/master (eb6a9339efeb Merge tag 'mm-nonmm-stable-2024-05-19-11-56' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating ea5f6ad9ad96..eb6a9339efeb
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-devices-system-cpu |   14 +-
+ .../ABI/testing/sysfs-firmware-opal-powercap       |    4 +-
+ Documentation/ABI/testing/sysfs-firmware-opal-psr  |    4 +-
+ .../ABI/testing/sysfs-firmware-opal-sensor-groups  |    4 +-
+ .../testing/sysfs-firmware-papr-energy-scale-info  |   10 +-
+ Documentation/ABI/testing/sysfs-kernel-fadump      |   18 +
+ Documentation/ABI/testing/sysfs-kernel-mm-damon    |    6 +-
+ .../testing/sysfs-kernel-mm-transparent-hugepage   |   18 +
+ Documentation/Makefile                             |    8 +-
+ Documentation/admin-guide/blockdev/zram.rst        |    5 +
+ Documentation/admin-guide/cgroup-v1/cpusets.rst    |    7 +-
+ Documentation/admin-guide/cgroup-v1/memory.rst     |    8 +-
+ Documentation/admin-guide/cgroup-v2.rst            |    2 +-
+ Documentation/admin-guide/kdump/kdump.rst          |    8 +-
+ Documentation/admin-guide/kernel-parameters.txt    |   11 +-
+ Documentation/admin-guide/mm/damon/usage.rst       |   32 +-
+ Documentation/admin-guide/mm/hugetlbpage.rst       |    7 +
+ Documentation/admin-guide/mm/transhuge.rst         |   35 +-
+ Documentation/admin-guide/mm/zswap.rst             |   29 -
+ Documentation/admin-guide/sysctl/vm.rst            |   16 +
+ Documentation/arch/powerpc/dexcr.rst               |  141 +-
+ .../arch/powerpc/firmware-assisted-dump.rst        |   91 +-
+ .../bpf/standardization/instruction-set.rst        |    5 +-
+ Documentation/dev-tools/checkpatch.rst             |   14 +
+ Documentation/devicetree/bindings/Makefile         |   36 +-
+ .../bindings/clock/airoha,en7523-scu.yaml          |   31 +-
+ .../devicetree/bindings/clock/fixed-clock.yaml     |    9 +
+ .../bindings/clock/fixed-factor-clock.yaml         |    9 +
+ .../bindings/clock/loongson,ls2k-clk.yaml          |    4 +-
+ .../bindings/clock/nxp,imx95-blk-ctl.yaml          |   56 +
+ .../clock/nxp,imx95-display-master-csr.yaml        |   64 +
+ .../devicetree/bindings/clock/qcom,hfpll.txt       |   63 -
+ .../devicetree/bindings/clock/qcom,hfpll.yaml      |   69 +
+ .../bindings/clock/renesas,rzg2l-cpg.yaml          |   18 +-
+ .../bindings/clock/samsung,s3c6400-clock.yaml      |   57 +
+ .../bindings/clock/samsung,s3c64xx-clock.txt       |   76 -
+ .../bindings/clock/sophgo,cv1800-clk.yaml          |    3 +-
+ .../bindings/clock/st,stm32mp25-rcc.yaml           |  172 +-
+ .../bindings/display/atmel,lcdc-display.yaml       |  103 ++
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240520
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2ef5971ff345d3c000873725db555085e0131961

### Commit Message
```
[PATCH 01/19] debugfs: continue to ignore unknown mount options

Wolfram reported that debugfs remained empty on some of his boards
triggering the message "debugfs: Unknown parameter 'auto'".

The root of the issue is that we ignored unknown mount options in the
old mount api but we started rejecting unknown mount options in the new
mount api. Continue to ignore unknown mount options to not regress
userspace.

Fixes: a20971c18752 ("vfs: Convert debugfs to use the new mount API")
Link: https://lore.kernel.org/r/20240527100618.np2wqiw5mz7as3vk@ninjato
Reported-by: Wolfram Sang <wsa+renesas@sang-engineering.com>
Tested-by: Wolfram Sang <wsa+renesas@sang-engineering.com>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 fs/debugfs/inode.c | 10 +++++++++-
 1 file changed, 9 insertions(+), 1 deletion(-)
```

### File: `fs/debugfs/inode.c`

**Changed lines:**
```diff
-	if (opt < 0)
+	if (opt < 0) {
+		/*
+                * We might like to report bad mount options here; but
+                * traditionally debugfs has ignored all mount options
+                */
+		if (opt == -ENOPARAM)
+			return 0;
+
+	}
```

### File: `include/linux/netfs.h`

**Changed lines:**
```diff
- * @ctx: The netfs inode to wait on
+ * @inode: The netfs inode to wait on
```

### File: `include/uapi/linux/stat.h`

**Changed lines:**
```diff
-	__u64	stx_subvol;	/* Subvolume identifier */
+	__u64	stx_subvol;	/* Subvolume identifier */
```

### File: `include/trace/events/cachefiles.h`

**Changed lines:**
```diff
-	E_(cachefiles_obj_see_withdrawal,	"SEE withdrawal")
+	EM(cachefiles_obj_see_withdrawal,	"SEE withdrawal")	\
+	EM(cachefiles_obj_get_ondemand_fd,      "GET ondemand_fd")	\
+	E_(cachefiles_obj_put_ondemand_fd,      "PUT ondemand_fd")
```

### File: `fs/cachefiles/daemon.c`

**Changed lines:**
```diff
+		__xa_erase(xa, index);
```

### File: `fs/cachefiles/internal.h`

**Changed lines:**
```diff
+	refcount_t ref;
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
+static inline void cachefiles_req_put(struct cachefiles_req *req)
+{
+	if (refcount_dec_and_test(&req->ref))
+		kfree(req);
+}
+
+	refcount_inc(&req->ref);
+	cachefiles_req_put(req);
-	xa_erase(&cache->reqs, id);
-	req->error = ret;
-	complete(&req->done);
+	xas_reset(&xas);
+	xas_lock(&xas);
+	if (xas_load(&xas) == req) {
+		req->error = ret;
+		complete(&req->done);
+		xas_store(&xas, NULL);
+	}
+	xas_unlock(&xas);
+	cachefiles_req_put(req);
+	refcount_set(&req->ref, 1);
-	kfree(req);
+	cachefiles_req_put(req);
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
+	cachefiles_grab_object(req->object, cachefiles_obj_get_read_req);
+	cachefiles_put_object(req->object, cachefiles_obj_put_read_req);
+	cachefiles_put_object(req->object, cachefiles_obj_put_read_req);
```

### File: `include/trace/events/cachefiles.h`

**Changed lines:**
```diff
+	cachefiles_obj_get_read_req,
+	cachefiles_obj_put_read_req,
-	E_(cachefiles_obj_put_ondemand_fd,      "PUT ondemand_fd")
+	EM(cachefiles_obj_put_ondemand_fd,      "PUT ondemand_fd")	\
+	EM(cachefiles_obj_get_read_req,		"GET read_req")		\
+	E_(cachefiles_obj_put_read_req,		"PUT read_req")
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
-	unsigned long id = 0;
-	id = xas.xa_index;
-
-			goto error;
+			goto out;
-	msg->msg_id = id;
+	msg->msg_id = xas.xa_index;
-		goto err_put_fd;
-	}
-
-	cachefiles_put_object(req->object, cachefiles_obj_put_read_req);
-	/* CLOSE request has no reply */
-	if (msg->opcode == CACHEFILES_OP_CLOSE) {
-		xa_erase(&cache->reqs, id);
-		complete(&req->done);
+		if (msg->opcode == CACHEFILES_OP_OPEN)
+			close_fd(((struct cachefiles_open *)msg->data)->fd);
-
-	cachefiles_req_put(req);
-	return n;
-
-err_put_fd:
-	if (msg->opcode == CACHEFILES_OP_OPEN)
-		close_fd(((struct cachefiles_open *)msg->data)->fd);
-error:
+out:
-	xas_reset(&xas);
-	xas_lock(&xas);
-	if (xas_load(&xas) == req) {
-		req->error = ret;
-		complete(&req->done);
-		xas_store(&xas, NULL);
+	/* Remove error request and CLOSE request has no reply */
+	if (ret || msg->opcode == CACHEFILES_OP_CLOSE) {
+		xas_reset(&xas);
+		xas_lock(&xas);
+		if (xas_load(&xas) == req) {
+			req->error = ret;
+			complete(&req->done);
+			xas_store(&xas, NULL);
+		}
+		xas_unlock(&xas);
-	xas_unlock(&xas);
-	return ret;
+	return ret ? ret : n;
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
-					 unsigned long arg)
+					 unsigned long id)
-	unsigned long id;
+	XA_STATE(xas, &cache->reqs, id);
-	id = arg;
-	req = xa_erase(&cache->reqs, id);
-	if (!req)
+	xa_lock(&cache->reqs);
+	req = xas_load(&xas);
+	if (!req || req->msg.opcode != CACHEFILES_OP_READ ||
+	    req->object != object) {
+		xa_unlock(&cache->reqs);
+	}
+	xas_store(&xas, NULL);
+	xa_unlock(&cache->reqs);
+	XA_STATE(xas, &cache->reqs, 0);
-	req = xa_erase(&cache->reqs, id);
-	if (!req)
+	xa_lock(&cache->reqs);
+	xas.xa_index = id;
+	req = xas_load(&xas);
+	if (!req || req->msg.opcode != CACHEFILES_OP_OPEN ||
+	    !req->object->ondemand->ondemand_id) {
+		xa_unlock(&cache->reqs);
+	}
+	xas_store(&xas, NULL);
+	xa_unlock(&cache->reqs);
```

### File: `fs/cachefiles/internal.h`

**Changed lines:**
```diff
+	spinlock_t			lock;
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
-	int object_id = info->ondemand_id;
+	int object_id;
+	spin_lock(&info->lock);
+	object_id = info->ondemand_id;
+	spin_unlock(&info->lock);
+	struct cachefiles_ondemand_info *info;
+	info = req->object->ondemand;
+	spin_lock(&info->lock);
+	/*
+	 * The anonymous fd was closed before copen ? Fail the request.
+	 *
+	 *             t1             |             t2
+	 * ---------------------------------------------------------
+	 *                             cachefiles_ondemand_copen
+	 *                             req = xa_erase(&cache->reqs, id)
+	 * // Anon fd is maliciously closed.
+	 * cachefiles_ondemand_fd_release
+	 * xa_lock(&cache->reqs)
+	 * cachefiles_ondemand_set_object_close(object)
+	 * xa_unlock(&cache->reqs)
+	 *                             cachefiles_ondemand_set_object_open
+	 *                             // No one will ever close it again.
+	 * cachefiles_ondemand_daemon_read
+	 * cachefiles_ondemand_select_req
+	 *
+	 * Get a read req but its fd is already closed. The daemon can't
+	 * issue a cread ioctl with an closed fd, then hung.
+	 */
+	if (info->ondemand_id == CACHEFILES_ONDEMAND_ID_CLOSED) {
+		spin_unlock(&info->lock);
+		req->error = -EBADFD;
+		goto out;
+	}
+	spin_unlock(&info->lock);
+	spin_lock_init(&object->ondemand->lock);
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
-	struct cachefiles_cache *cache = object->volume->cache;
-	struct cachefiles_ondemand_info *info = object->ondemand;
+	struct cachefiles_cache *cache;
+	struct cachefiles_ondemand_info *info;
-	XA_STATE(xas, &cache->reqs, 0);
+	XA_STATE(xas, NULL, 0);
+
+	if (!object)
+		return 0;
+
+	info = object->ondemand;
+	cache = object->volume->cache;
+	xas.xa = &cache->reqs;
+	spin_lock(&object->ondemand->lock);
+	if (object->ondemand->ondemand_id > 0) {
+		spin_unlock(&object->ondemand->lock);
+		/* Pair with check in cachefiles_ondemand_fd_release(). */
+		file->private_data = NULL;
+		ret = -EEXIST;
+		goto err_put_file;
+	}
+
+	spin_unlock(&object->ondemand->lock);
+err_put_file:
+	fput(file);
+	spin_lock(&object->ondemand->lock);
+	/* Avoid marking an opened object as closed. */
+	if (object->ondemand->ondemand_id <= 0)
+		cachefiles_ondemand_set_object_close(object);
+	spin_unlock(&object->ondemand->lock);
-		if (ret) {
-			cachefiles_ondemand_set_object_close(req->object);
+		if (ret)
-		}
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
+struct ondemand_anon_file {
+	struct file *file;
+	int fd;
+};
+
-static int cachefiles_ondemand_get_fd(struct cachefiles_req *req)
+static int cachefiles_ondemand_get_fd(struct cachefiles_req *req,
+				      struct ondemand_anon_file *anon_file)
-	struct file *file;
-	int ret, fd;
+	int ret;
-	fd = get_unused_fd_flags(O_WRONLY);
-	if (fd < 0) {
-		ret = fd;
+	anon_file->fd = get_unused_fd_flags(O_WRONLY);
+	if (anon_file->fd < 0) {
+		ret = anon_file->fd;
-	file = anon_inode_getfile("[cachefiles]", &cachefiles_ondemand_fd_fops,
-				  object, O_WRONLY);
-	if (IS_ERR(file)) {
-		ret = PTR_ERR(file);
+	anon_file->file = anon_inode_getfile("[cachefiles]",
+				&cachefiles_ondemand_fd_fops, object, O_WRONLY);
+	if (IS_ERR(anon_file->file)) {
+		ret = PTR_ERR(anon_file->file);
-		file->private_data = NULL;
+		anon_file->file->private_data = NULL;
-	file->f_mode |= FMODE_PWRITE | FMODE_LSEEK;
-	fd_install(fd, file);
+	anon_file->file->f_mode |= FMODE_PWRITE | FMODE_LSEEK;
-	load->fd = fd;
+	load->fd = anon_file->fd;
-	fput(file);
+	fput(anon_file->file);
+	anon_file->file = NULL;
-	put_unused_fd(fd);
+	put_unused_fd(anon_file->fd);
+	anon_file->fd = ret;
+	struct ondemand_anon_file anon_file;
-		ret = cachefiles_ondemand_get_fd(req);
+		ret = cachefiles_ondemand_get_fd(req, &anon_file);
-	if (copy_to_user(_buffer, msg, n) != 0) {
+	if (copy_to_user(_buffer, msg, n) != 0)
-		if (msg->opcode == CACHEFILES_OP_OPEN)
-			close_fd(((struct cachefiles_open *)msg->data)->fd);
+
+	if (msg->opcode == CACHEFILES_OP_OPEN) {
+		if (ret < 0) {
+			fput(anon_file.file);
+			put_unused_fd(anon_file.fd);
... (truncated)
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
+	info = req->object->ondemand;
-	info = req->object->ondemand;
+	spin_lock(&info->lock);
+	/* Need to set object close to avoid reopen status continuing */
+	if (info->ondemand_id == CACHEFILES_ONDEMAND_ID_CLOSED)
+		cachefiles_ondemand_set_object_close(req->object);
+	spin_unlock(&info->lock);
```

### File: `fs/cachefiles/daemon.c`

**Changed lines:**
```diff
-static void cachefiles_flush_reqs(struct cachefiles_cache *cache)
+void cachefiles_flush_reqs(struct cachefiles_cache *cache)
```

### File: `fs/cachefiles/internal.h`

**Changed lines:**
```diff
+extern void cachefiles_flush_reqs(struct cachefiles_cache *cache);
+	if (cachefiles_in_ondemand_mode(___cache))	\
+		cachefiles_flush_reqs(___cache);	\
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
+static inline bool cachefiles_ondemand_finish_req(struct cachefiles_req *req,
+						  struct xa_state *xas, int err)
+{
+	if (unlikely(!xas || !req))
+		return false;
+
+	if (xa_cmpxchg(xas->xa, xas->xa_index, req, NULL, 0) != req)
+		return false;
+
+	req->error = err;
+	complete(&req->done);
+	return true;
+}
+
-	if (ret || msg->opcode == CACHEFILES_OP_CLOSE) {
-		xas_reset(&xas);
-		xas_lock(&xas);
-		if (xas_load(&xas) == req) {
-			req->error = ret;
-			complete(&req->done);
-			xas_store(&xas, NULL);
-		}
-		xas_unlock(&xas);
-	}
+	if (ret || msg->opcode == CACHEFILES_OP_CLOSE)
+		cachefiles_ondemand_finish_req(req, &xas, ret);
-	wait_for_completion(&req->done);
-	ret = req->error;
+wait:
+	ret = wait_for_completion_killable(&req->done);
+	if (!ret) {
+		ret = req->error;
+	} else {
+		ret = -EINTR;
+		if (!cachefiles_ondemand_finish_req(req, &xas, ret)) {
+			/* Someone will complete it soon. */
+			cpu_relax();
+			goto wait;
+		}
+	}
```

### File: `fs/file.c`

**Changed lines:**
```diff
-	unsigned int maxfd = fdt->max_fds;
+	unsigned int maxfd = fdt->max_fds; /* always multiple of BITS_PER_LONG */
-	if (bitbit > maxfd)
+	if (bitbit >= maxfd)
```

### File: `fs/cachefiles/ondemand.c`

**Changed lines:**
```diff
-#include <linux/fdtable.h>
```

### File: `fs/iomap/buffered-io.c`

**Changed lines:**
```diff
+	loff_t old_size = iter->inode->i_size;
+	size_t written;
-		return true;
+		written = copied;
+	} else if (srcmap->flags & IOMAP_F_BUFFER_HEAD) {
+		written = block_write_end(NULL, iter->inode->i_mapping, pos,
+					len, copied, &folio->page, NULL);
+		WARN_ON_ONCE(written != copied && written != 0);
+	} else {
+		written = __iomap_write_end(iter->inode, pos, len, copied,
+					    folio) ? copied : 0;
-	if (srcmap->flags & IOMAP_F_BUFFER_HEAD) {
-		size_t bh_written;
-
-		bh_written = block_write_end(NULL, iter->inode->i_mapping, pos,
-					len, copied, &folio->page, NULL);
-		WARN_ON_ONCE(bh_written != copied && bh_written != 0);
-		return bh_written == copied;
+	/*
+	 * Update the in-memory inode size after copying the data into the page
+	 * cache.  It's up to the file system to write the updated size to disk,
+	 * preferably after I/O completion so that no stale data is exposed.
+	 * Only once that's done can we unlock and release the folio.
+	 */
+	if (pos + written > old_size) {
+		i_size_write(iter->inode, pos + written);
+		iter->iomap.flags |= IOMAP_F_SIZE_CHANGED;
+	__iomap_put_folio(iter, pos, written, folio);
-	return __iomap_write_end(iter->inode, pos, len, copied, folio);
+	if (old_size < pos)
+		pagecache_isize_extended(iter->inode, old_size, pos);
+
+	return written == copied;
-		loff_t old_size;
-		/*
-		 * Update the in-memory inode size after copying the data into
-		 * the page cache.  It's up to the file system to write the
-		 * updated size to disk, preferably after I/O completion so that
-		 * no stale data is exposed.  Only once that's done can we
-		 * unlock and release the folio.
-		 */
-		old_size = iter->inode->i_size;
-		if (pos + written > old_size) {
-			i_size_write(iter->inode, pos + written);
-			iter->iomap.flags |= IOMAP_F_SIZE_CHANGED;
-		}
-		__iomap_put_folio(iter, pos, written, folio);
-
-		if (old_size < pos)
-			pagecache_isize_extended(iter->inode, old_size, pos);
... (truncated)
```

### File: `fs/iomap/buffered-io.c`

**Changed lines:**
```diff
+	size_t orig_plen = plen;
-	if (orig_pos <= isize && orig_pos + length > isize) {
+	if (orig_pos <= isize && orig_pos + orig_plen > isize) {
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=861a3cb5a2a8480d361fa6708da24747d6fa72fe

### Commit Message
```
[PATCH] Add linux-next specific files for 20240603

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  377 ++++
 Next/Trees        |  379 ++++
 Next/merge.log    | 5280 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 6037 insertions(+)
 create mode 100644 Next/SHA1s
 create mode 100644 Next/Trees
 create mode 100644 Next/merge.log
 create mode 100644 localversion-next
```

### File: `Next/SHA1s`

**Changed lines:**
```diff
+Name		SHA1
+----		----
+origin		a693b9c95abd4947c2d06e05733de5d470ab6586
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	07a7fae658d49050ad40c905ede6c1ff861c66b8
+vfs-brauner-fixes	a82c13d29985a4d99dacd700b497f0c062fe3625
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+btrfs-fixes	150e675638f2134b65f0aa17ab739b2db305ddd2
+vfs-fixes	bba1f6758a9ec90c1adac5dcf78f8a15f1bad65b
+erofs-fixes	7af2ae1b1531feab5d38ec9c8f472dc6cceb4606
+nfsd-fixes	8d915bbf39266bb66082c1e4980e123883f19830
+v9fs-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+fs-current	41a988827390a064c09c9a0c60f117414dc7f2c5
+kbuild-current	1b1c9f0fd3fb70adf1f3b0aec58ab037d6e595d0
+arc-current	e67572cd2204894179d89bd7b984072f19313b03
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	50449ca66cc5a8cbc64749cf4b9f3d3fc5f4b457
+arm-soc-fixes	5549d1e39989e2ba86c4775546d0bd8055746cfa
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+sophgo-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+m68k-current	ec8c8266373f6283a3e99b036aea7b9428480625
+powerpc-fixes	be2fc65d66e0406cc9d39d40becaecdf4ee765f3
+s390-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+net		33700a0c9b562700c28d31360a5f04508f459a45
+bpf		7d0b3953f6d832daec10a0d76e2d4db405768a8b
+ipsec		96f887a612e4cda89efc3f54bc10c1997e3ab0e9
+netfilter	13c7c941e72908b8cce5a84b45a7b5e485ca12ed
+ipvs		13c7c941e72908b8cce5a84b45a7b5e485ca12ed
+wireless	819bda58e77bb67974f94dc1aa11b0556b6f6889
+wpan		07aa33988ad92fef79056f5ec30b9a0e4364b616
+rdma-fixes	05301cb42a556735dd834242e0c0e4b4a325abeb
+sound-current	55fac50ea46f46a22a92e2139b92afaa3822ad19
+sound-asoc-fixes	c85578e730135d47271ca874e4436dd87e87f252
+regmap-fixes	611b7eb19d0a305d4de00280e4a71a1b15c507fc
+regulator-fixes	72b6a2d6506843375c7b91197f49ef38ca0c6d0f
+spi-fixes	95d7c452a26564ef0c427f2806761b857106d8c4
+pci-current	e6d1cd96b33c40a10cec434193897a2cbc8ac09c
+driver-core.current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+tty.current	83814698cf48ce3aadc5d88a3f577f04482ff92a
+usb.current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+usb-serial-fixes	dd5a440a31fae6e459c0d6271dddd62825505361
+phy		1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+staging.current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+iio-fixes	0c9b60531f77e8c62978963438cb945173bf8172
+counter-current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+char-misc.current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+soundwire-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	Url
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+fs-current	git	linux-next
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/rmk/linux.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#main
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/netfilter/nf.git#main
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#main
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+wpan		git	git://git.kernel.org/pub/scm/linux/kernel/git/wpan/wpan.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/pci/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 03 Jun 2024 08:51:09 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 4a4be1ad3a6e Revert "vfs: Delete the associated dentry when deleting a file"
+Merging origin/master (a693b9c95abd Merge tag 'x86-urgent-2024-06-02' of git://git.kernel.org/pub/scm/linux/kernel/git/tip/tip)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 4a4be1ad3a6e..a693b9c95abd
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   9 +-
+ Documentation/admin-guide/kernel-parameters.txt    |  22 ++
+ Documentation/arch/riscv/uabi.rst                  |   4 +-
+ Documentation/core-api/swiotlb.rst                 |   2 +-
+ .../bindings/net/pse-pd/microchip,pd692x0.yaml     |  11 +-
+ .../bindings/net/pse-pd/ti,tps23881.yaml           |  18 ++
+ Documentation/netlink/specs/netdev.yaml            |   4 +
+ Documentation/process/maintainer-netdev.rst        |   2 +-
+ MAINTAINERS                                        |   4 +-
+ arch/arc/net/bpf_jit.h                             |   2 +-
+ arch/arc/net/bpf_jit_arcv2.c                       |  10 +-
+ arch/arc/net/bpf_jit_core.c                        |  22 +-
+ arch/powerpc/Kconfig                               |   2 +-
+ arch/powerpc/include/asm/uaccess.h                 |  27 ++
+ arch/powerpc/net/bpf_jit_comp32.c                  |  12 +
+ arch/powerpc/net/bpf_jit_comp64.c                  |  12 +
+ arch/powerpc/platforms/pseries/lparcfg.c           |   4 +-
+ arch/riscv/Kconfig                                 |   2 +-
+ arch/riscv/include/asm/cmpxchg.h                   |  22 +-
+ arch/riscv/kernel/cpu_ops_sbi.c                    |   2 +-
+ arch/riscv/kernel/cpu_ops_spinwait.c               |   3 +-
+ arch/x86/events/intel/cstate.c                     |   1 +
+ arch/x86/events/intel/uncore.c                     |   1 +
+ arch/x86/events/rapl.c                             |   1 +
+ arch/x86/kernel/cpu/aperfmperf.c                   |   1 +
+ arch/x86/kernel/cpu/common.c                       |   7 +-
+ arch/x86/kernel/cpu/cpu.h                          |   2 +
+ arch/x86/kernel/cpu/intel.c                        |  25 +-
+ arch/x86/kernel/cpu/topology_amd.c                 |   4 +-
+ block/blk-settings.c                               |  10 +-
+ block/blk-stat.h                                   |   1 -
+ block/blk-throttle.c                               |  24 +-
+ block/blk-throttle.h                               |   8 +-
+ block/blk-zoned.c                                  |  47 +++-
+ drivers/base/regmap/regmap-i2c.c                   |   3 +-
+ drivers/block/null_blk/main.c                      |   1 +
+ drivers/block/null_blk/zoned.c                     |  13 +-
+ drivers/dma-buf/st-dma-fence.c                     |   6 +
+ drivers/dma-buf/sync_debug.c                       |   4 +-
+ drivers/firewire/packet-serdes-test.c              |   1 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240603
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d20f6b3d747c36889b7ce75ee369182af3decb6b

### Commit Message
```
[PATCH 01/35] net: sfp: Always call `sfp_sm_mod_remove()` on remove
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

If the module is in SFP_MOD_ERROR, `sfp_sm_mod_remove()` will
not be run. As a consequence, `sfp_hwmon_remove()` is not getting
run either, leaving a stale `hwmon` device behind. `sfp_sm_mod_remove()`
itself checks `sfp->sm_mod_state` anyways, so this check was not
really needed in the first place.

Fixes: d2e816c0293f ("net: sfp: handle module remove outside state machine")
Signed-off-by: "Csókás, Bence" <csokas.bence@prolan.hu>
Reviewed-by: Andrew Lunn <andrew@lunn.ch>
Link: https://lore.kernel.org/r/20240605084251.63502-1-csokas.bence@prolan.hu
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 drivers/net/phy/sfp.c | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

### File: `drivers/net/phy/sfp.c`

**Changed lines:**
```diff
-		if (sfp->sm_mod_state > SFP_MOD_PROBE)
-			sfp_sm_mod_remove(sfp);
+		sfp_sm_mod_remove(sfp);
```

### File: `include/dt-bindings/net/ti-dp83867.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
+/* SPDX-License-Identifier: GPL-2.0-only OR MIT */
- * Copyright:   (C) 2015 Texas Instruments, Inc.
+ * Copyright (C) 2015-2024 Texas Instruments Incorporated - https://www.ti.com/
```

### File: `include/dt-bindings/net/ti-dp83869.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
+/* SPDX-License-Identifier: GPL-2.0-only OR MIT */
- * Copyright:   (C) 2019 Texas Instruments, Inc.
+ * Copyright (C) 2015-2024 Texas Instruments Incorporated - https://www.ti.com/
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3pf/hclge_main.c`

**Changed lines:**
```diff
-	struct hnae3_handle *rhandle = &hdev->vport[0].roce;
-	struct hnae3_client *rclient = hdev->roce_client;
-		if (rclient && rclient->ops->link_status_change)
-			rclient->ops->link_status_change(rhandle, state);
+
+		if (test_bit(HCLGE_STATE_ROCE_REGISTERED, &hdev->state)) {
+			struct hnae3_handle *rhandle = &hdev->vport[0].roce;
+			struct hnae3_client *rclient = hdev->roce_client;
+
+			if (rclient && rclient->ops->link_status_change)
+				rclient->ops->link_status_change(rhandle,
+								 state);
+		}
+static bool hclge_uninit_need_wait(struct hclge_dev *hdev)
+{
+	return test_bit(HCLGE_STATE_RST_HANDLING, &hdev->state) ||
+	       test_bit(HCLGE_STATE_LINK_UPDATING, &hdev->state);
+}
+
-		while (test_bit(HCLGE_STATE_RST_HANDLING, &hdev->state))
+		while (hclge_uninit_need_wait(hdev))
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3_enet.c`

**Changed lines:**
```diff
+
+		if (!(i % HNS3_RESCHED_BD_NUM))
+			cond_resched();
+		cond_resched();
```

### File: `drivers/net/ethernet/hisilicon/hns3/hns3_enet.h`

**Changed lines:**
```diff
+#define HNS3_RESCHED_BD_NUM			1024
+
```

### File: `drivers/net/ethernet/cavium/liquidio/lio_vf_rep.c`

**Changed lines:**
```diff
+			skb_add_rx_frag(skb, skb_shinfo(skb)->nr_frags,
+					pg_info->page,
+					pg_info->page_offset + MIN_SKB_SIZE,
+					len - MIN_SKB_SIZE,
+					LIO_RXBUFFER_SZ);
-
-		skb_add_rx_frag(skb, skb_shinfo(skb)->nr_frags,
-				pg_info->page,
-				pg_info->page_offset + MIN_SKB_SIZE,
-				len - MIN_SKB_SIZE,
-				LIO_RXBUFFER_SZ);
```

### File: `drivers/net/ethernet/stmicro/stmmac/dwmac-qcom-ethqos.c`

**Changed lines:**
```diff
+	u32 dma_addr_width;
+	.dma_addr_width = 36,
+	if (data->dma_addr_width)
+		plat_dat->host_dma_width = data->dma_addr_width;
```

### File: `drivers/net/netdevsim/netdev.c`

**Changed lines:**
```diff
-	iflink = peer ? READ_ONCE(peer->netdev->ifindex) : 0;
+	iflink = peer ? READ_ONCE(peer->netdev->ifindex) :
+			READ_ONCE(dev->ifindex);
```

### File: `net/ipv6/tcp_ipv6.c`

**Changed lines:**
```diff
-	ip6_dst_store(newsk, dst, NULL, NULL);
+	ip6_dst_store(newsk, dst, NULL, NULL);
+
```

### File: `drivers/net/dsa/qca/qca8k-leds.c`

**Changed lines:**
```diff
-		if (!init_data.devicename)
+		if (!init_data.devicename) {
+			fwnode_handle_put(led);
+			fwnode_handle_put(leds);
+		}
+	fwnode_handle_put(leds);
-		if (ret)
+		if (ret) {
+			fwnode_handle_put(port);
+			fwnode_handle_put(ports);
+		}
+	fwnode_handle_put(ports);
```

### File: `drivers/net/geneve.c`

**Changed lines:**
```diff
+	bool inner_proto_inherit = geneve->cfg.inner_proto_inherit;
-	if (!skb_vlan_inet_prepare(skb))
+	if (!skb_vlan_inet_prepare(skb, inner_proto_inherit))
-			       geneve->cfg.inner_proto_inherit);
+			       inner_proto_inherit);
+	bool inner_proto_inherit = geneve->cfg.inner_proto_inherit;
-	if (!skb_vlan_inet_prepare(skb))
+	if (!skb_vlan_inet_prepare(skb, inner_proto_inherit))
-			       geneve->cfg.inner_proto_inherit);
+			       inner_proto_inherit);
```

### File: `include/net/ip_tunnels.h`

**Changed lines:**
```diff
-static inline bool skb_vlan_inet_prepare(struct sk_buff *skb)
+static inline bool skb_vlan_inet_prepare(struct sk_buff *skb,
+					 bool inner_proto_inherit)
-	int nhlen = 0, maclen = ETH_HLEN;
+	int nhlen = 0, maclen = inner_proto_inherit ? 0 : ETH_HLEN;
```

### File: `drivers/net/ethernet/mellanox/mlx5/core/en_main.c`

**Changed lines:**
```diff
-			return features;
+			return vxlan_features_check(skb, features);
-	features = vxlan_features_check(skb, features);
```

### File: `net/bluetooth/hci_sync.c`

**Changed lines:**
```diff
-	cp.handle = instance;
+	cp.handle = adv ? adv->handle : instance;
```

### File: `include/net/bluetooth/hci_core.h`

**Changed lines:**
```diff
-	if (min > max || min < 6 || max > 3200)
+	if (min > max) {
+		BT_WARN("min %d > max %d", min, max);
+	}
+
+	if (min < 6) {
+		BT_WARN("min %d < 6", min);
+		return -EINVAL;
+	}
+
+	if (max > 3200) {
+		BT_WARN("max %d > 3200", max);
+		return -EINVAL;
+	}
+
+	if (to_multiplier < 10) {
+		BT_WARN("to_multiplier %d < 10", to_multiplier);
+		return -EINVAL;
+	}
-	if (to_multiplier < 10 || to_multiplier > 3200)
+	if (to_multiplier > 3200) {
+		BT_WARN("to_multiplier %d > 3200", to_multiplier);
+	}
-	if (max >= to_multiplier * 8)
+	if (max >= to_multiplier * 8) {
+		BT_WARN("max %d >= to_multiplier %d * 8", max, to_multiplier);
+	}
-	if (latency > 499 || latency > max_latency)
+	if (latency > 499) {
+		BT_WARN("latency %d > 499", latency);
+	}
+
+	if (latency > max_latency) {
+		BT_WARN("latency %d > max_latency %d", latency, max_latency);
+		return -EINVAL;
+	}
```

### File: `net/bluetooth/l2cap_core.c`

**Changed lines:**
```diff
-	if (max > hcon->le_conn_max_interval) {
-		BT_DBG("requested connection interval exceeds current bounds.");
-		err = -EINVAL;
-	} else {
-		err = hci_check_conn_params(min, max, latency, to_multiplier);
-	}
-
+	err = hci_check_conn_params(min, max, latency, to_multiplier);
```

### File: `net/bluetooth/l2cap_core.c`

**Changed lines:**
```diff
-				l2cap_state_change(chan, BT_CONNECT2);
-				result = L2CAP_CR_PEND;
+				l2cap_state_change(chan, BT_CONFIG);
+				result = L2CAP_CR_SUCCESS;
```

### File: `net/sched/sch_generic.c`

**Changed lines:**
```diff
+	.owner = -1,
```

### File: `net/mptcp/protocol.c`

**Changed lines:**
```diff
+	WRITE_ONCE(msk->snd_una, subflow->idsn);
```

### File: `net/mptcp/pm_netlink.c`

**Changed lines:**
```diff
-			__MPTCP_INC_STATS(sock_net(sk), rm_type);
+			if (rm_type == MPTCP_MIB_RMSUBFLOW)
+				__MPTCP_INC_STATS(sock_net(sk), rm_type);
+		else if (rm_type == MPTCP_MIB_RMADDR)
+			__MPTCP_INC_STATS(sock_net(sk), rm_type);
```

### File: `tools/testing/selftests/net/mptcp/mptcp_join.sh`

**Changed lines:**
```diff
-		pm_nl_add_endpoint $ns1 10.0.14.1 flags signal
+		# broadcast IP: no packet for this address will be received on ns1
+		pm_nl_add_endpoint $ns1 224.0.0.1 flags signal
- the broadcast address would have been accepted even if it was not
- the limit of 2 accepted ADD_ADDR would have then been reached.
```

### File: `net/mptcp/pm_netlink.c`

**Changed lines:**
```diff
+	bool sf_created = false;
-	msk->pm.add_addr_accepted++;
-	if (msk->pm.add_addr_accepted >= add_addr_accept_max ||
-	    msk->pm.subflows >= subflows_max)
-		WRITE_ONCE(msk->pm.accept_addr, false);
-
-		__mptcp_subflow_connect(sk, &addrs[i], &remote);
+		if (__mptcp_subflow_connect(sk, &addrs[i], &remote) == 0)
+			sf_created = true;
+
+	if (sf_created) {
+		msk->pm.add_addr_accepted++;
+		if (msk->pm.add_addr_accepted >= add_addr_accept_max ||
+		    msk->pm.subflows >= subflows_max)
+			WRITE_ONCE(msk->pm.accept_addr, false);
+	}
```

### File: `tools/testing/selftests/net/mptcp/mptcp_join.sh`

**Changed lines:**
```diff
-		pm_nl_add_endpoint $ns1 10.0.3.1 flags signal
-		pm_nl_set_limits $ns2 3 3
+		pm_nl_add_endpoint $ns1 10.0.3.1 flags signal
+		pm_nl_set_limits $ns2 2 2
```

### File: `.mailmap`

**Changed lines:**
```diff
+Geliang Tang <geliang@kernel.org> <tanggeliang@kylinos.cn>
```

### File: `net/ipv4/tcp_timer.c`

**Changed lines:**
```diff
-	u32 rcv_delta;
+	s32 rcv_delta;
+	/* Note: timer interrupt might have been delayed by at least one jiffy,
+	 * and tp->rcv_tstamp might very well have been written recently.
+	 * rcv_delta can thus be negative.
+	 */
```

### File: `net/netfilter/nft_meta.c`

**Changed lines:**
```diff
+	if (!tb[NFTA_META_KEY] || !tb[NFTA_META_DREG])
+		return -EINVAL;
+
```

### File: `net/netfilter/nft_payload.c`

**Changed lines:**
```diff
+	if (!tb[NFTA_PAYLOAD_BASE] || !tb[NFTA_PAYLOAD_OFFSET] ||
+	    !tb[NFTA_PAYLOAD_LEN] || !tb[NFTA_PAYLOAD_DREG])
+		return -EINVAL;
+
- When destroying all sets, first remove the garbage collectors, then wait
- Fix the badly ordered "wait then remove gc" for the destroy a single set
- Fix the missing rcu locking in the list:set type in the userspace test
- Use proper RCU list handlings in the list:set type.
```

### File: `net/netfilter/ipset/ip_set_core.c`

**Changed lines:**
```diff
+/* In order to return quickly when destroying a single set, it is split
+ * into two stages:
+ * - Cancel garbage collector
+ * - Destroy the set itself via call_rcu()
+ */
+
-ip_set_destroy_set(struct ip_set *set)
+ip_set_destroy_set_rcu(struct rcu_head *head)
-	pr_debug("set: %s\n",  set->name);
+	struct ip_set *set = container_of(head, struct ip_set, rcu);
-	/* Must call it without holding any lock */
-ip_set_destroy_set_rcu(struct rcu_head *head)
+_destroy_all_sets(struct ip_set_net *inst)
-	struct ip_set *set = container_of(head, struct ip_set, rcu);
+	struct ip_set *set;
+	ip_set_id_t i;
+	bool need_wait = false;
-	ip_set_destroy_set(set);
+	/* First cancel gc's: set:list sets are flushed as well */
+	for (i = 0; i < inst->ip_set_max; i++) {
+		set = ip_set(inst, i);
+		if (set) {
+			set->variant->cancel_gc(set);
+			if (set->type->features & IPSET_TYPE_NAME)
+				need_wait = true;
+		}
+	}
+	/* Must wait for flush to be really finished  */
+	if (need_wait)
+		rcu_barrier();
+	for (i = 0; i < inst->ip_set_max; i++) {
+		set = ip_set(inst, i);
+		if (set) {
+			ip_set(inst, i) = NULL;
+			set->variant->destroy(set);
+			module_put(set->type->me);
+			kfree(set);
+		}
+	}
-
-	 * ip_set_put|get_nfnl_* functions, that way we
+	 * ip_set_nfnl_get_* functions, that way we
-		/* Must wait for flush to be really finished in list:set */
-		rcu_barrier();
-		for (i = 0; i < inst->ip_set_max; i++) {
-			s = ip_set(inst, i);
-			if (s) {
-				ip_set(inst, i) = NULL;
-				/* Must cancel garbage collectors */
-				s->variant->cancel_gc(s);
... (truncated)
```

### File: `net/netfilter/ipset/ip_set_list_set.c`

**Changed lines:**
```diff
-	list_for_each_entry(e, &map->members, list) {
+	list_for_each_entry_rcu(e, &map->members, list) {
-	list_for_each_entry(e, &map->members, list) {
+	list_for_each_entry_rcu(e, &map->members, list) {
-	int ret;
+	int ret = 0;
-	list_for_each_entry(e, &map->members, list) {
+	rcu_read_lock();
+	list_for_each_entry_rcu(e, &map->members, list) {
+			goto out;
-		return ret;
+		goto out;
-	return 0;
+out:
+	rcu_read_unlock();
+	return ret;
-	list_for_each_entry(e, &map->members, list) {
+	list_for_each_entry_rcu(e, &map->members, list) {
-	struct set_elem *e, *next, *prev = NULL;
+	struct set_elem *e, *n, *next, *prev = NULL;
-	list_for_each_entry(e, &map->members, list) {
+	list_for_each_entry_safe(e, n, &map->members, list) {
-	struct set_elem *e, *n;
-	list_for_each_entry_safe(e, n, &map->members, list) {
-		list_del(&e->list);
-		ip_set_put_byindex(map->net, e->id);
-		ip_set_ext_destroy(set, e);
-		kfree(e);
-	}
+	WARN_ON_ONCE(!list_empty(&map->members));
```

### File: `net/ipv6/netfilter.c`

**Changed lines:**
```diff
+		.flowlabel = ip6_flowinfo(iph),
```

### File: `include/linux/pse-pd/pse.h`

**Changed lines:**
```diff
-	return -ENOTSUPP;
+	return -EOPNOTSUPP;
-	return -ENOTSUPP;
+	return -EOPNOTSUPP;
```

### File: `drivers/net/ethernet/google/gve/gve_tx_dqo.c`

**Changed lines:**
```diff
+	if (!(skb_shinfo(skb)->gso_type & (SKB_GSO_TCPV4 | SKB_GSO_TCPV6)))
+		return -EINVAL;
+
-
-	/* Remove payload length from checksum. */
-
-	switch (skb_shinfo(skb)->gso_type) {
-	case SKB_GSO_TCPV4:
-	case SKB_GSO_TCPV6:
-		csum_replace_by_diff(&tcp->check,
-				     (__force __wsum)htonl(paylen));
-
-		/* Compute length of segmentation header. */
-		header_len = skb_tcp_all_headers(skb);
-		break;
-	default:
-		return -EINVAL;
-	}
+	csum_replace_by_diff(&tcp->check, (__force __wsum)htonl(paylen));
+	header_len = skb_tcp_all_headers(skb);
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_tc.c`

**Changed lines:**
```diff
+	s64 port_transmit_rate_kbps;
-	u32 ptr, speed_div;
+	u32 ptr;
+	port_transmit_rate_kbps = qopt->idleslope - qopt->sendslope;
+
-	switch (priv->speed) {
+	switch (div_s64(port_transmit_rate_kbps, 1000)) {
-		ptr = 32;
-		speed_div = 10000000;
-		break;
-		speed_div = 5000000;
-		ptr = 8;
-		speed_div = 2500000;
-		break;
-		speed_div = 1000000;
-		speed_div = 100000;
-		return -EOPNOTSUPP;
+		netdev_err(priv->dev,
+			   "Invalid portTransmitRate %lld (idleSlope - sendSlope)\n",
+			   port_transmit_rate_kbps);
+		return -EINVAL;
-	value = div_s64(qopt->idleslope * 1024ll * ptr, speed_div);
+	value = div_s64(qopt->idleslope * 1024ll * ptr, port_transmit_rate_kbps);
-	value = div_s64(-qopt->sendslope * 1024ll * ptr, speed_div);
+	value = div_s64(-qopt->sendslope * 1024ll * ptr, port_transmit_rate_kbps);
```

### File: `net/ipv6/route.c`

**Changed lines:**
```diff
-	net = (struct net *)ctl->extra1;
-	delay = net->ipv6.sysctl.flush_delay;
+	net = (struct net *)ctl->extra1;
+	delay = net->ipv6.sysctl.flush_delay;
```

### File: `net/bridge/br_mst.c`

**Changed lines:**
```diff
-static void br_mst_vlan_set_state(struct net_bridge_port *p, struct net_bridge_vlan *v,
+static void br_mst_vlan_set_state(struct net_bridge_vlan_group *vg,
+				  struct net_bridge_vlan *v,
-	struct net_bridge_vlan_group *vg = nbp_vlan_group(p);
-
-		br_mst_vlan_set_state(p, v, state);
+		br_mst_vlan_set_state(vg, v, state);
-			br_mst_vlan_set_state(pv->port, pv, v->state);
+			br_mst_vlan_set_state(vg, pv, v->state);
-	return br_mst_vlan_set_state(pv->port, pv, BR_STATE_DISABLED);
+	return br_mst_vlan_set_state(vg, pv, BR_STATE_DISABLED);
```

### File: `net/bridge/br_mst.c`

**Changed lines:**
```diff
-	vg = nbp_vlan_group(p);
+	vg = nbp_vlan_group_rcu(p);
```

### File: `drivers/net/ethernet/intel/igc/igc_main.c`

**Changed lines:**
```diff
+	igc_ptp_init(adapter);
+
-	/* do hw tstamp init after resetting */
-	igc_ptp_init(adapter);
-
```

### File: `drivers/net/ethernet/pensando/ionic/ionic_lif.c`

**Changed lines:**
```diff
-	if (qcq->napi.poll)
-		napi_enable(&qcq->napi);
-
+		napi_enable(&qcq->napi);
```

### File: `drivers/net/ethernet/google/gve/gve_rx_dqo.c`

**Changed lines:**
```diff
-static void gve_rx_free_skb(struct gve_rx_ring *rx)
+static void gve_rx_free_skb(struct napi_struct *napi, struct gve_rx_ring *rx)
+	if (rx->ctx.skb_head == napi->skb)
+		napi->skb = NULL;
-			gve_rx_free_skb(rx);
+			gve_rx_free_skb(napi, rx);
-			gve_rx_free_skb(rx);
+			gve_rx_free_skb(napi, rx);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.h`

**Changed lines:**
```diff
+/* Compat version of hwrm_port_phy_qcfg_output capped at 96 bytes.  The
+ * first 95 bytes are identical to hwrm_port_phy_qcfg_output in bnxt_hsi.h.
+ * The last valid byte in the compat version is different.
+ */
+struct hwrm_port_phy_qcfg_output_compat {
+	__le16	error_code;
+	__le16	req_type;
+	__le16	seq_id;
+	__le16	resp_len;
+	u8	link;
+	u8	active_fec_signal_mode;
+	__le16	link_speed;
+	u8	duplex_cfg;
+	u8	pause;
+	__le16	support_speeds;
+	__le16	force_link_speed;
+	u8	auto_mode;
+	u8	auto_pause;
+	__le16	auto_link_speed;
+	__le16	auto_link_speed_mask;
+	u8	wirespeed;
+	u8	lpbk;
+	u8	force_pause;
+	u8	module_status;
+	__le32	preemphasis;
+	u8	phy_maj;
+	u8	phy_min;
+	u8	phy_bld;
+	u8	phy_type;
+	u8	media_type;
+	u8	xcvr_pkg_type;
+	u8	eee_config_phy_addr;
+	u8	parallel_detect;
+	__le16	link_partner_adv_speeds;
+	u8	link_partner_adv_auto_mode;
+	u8	link_partner_adv_pause;
+	__le16	adv_eee_link_speed_mask;
+	__le16	link_partner_adv_eee_link_speed_mask;
+	__le32	xcvr_identifier_type_tx_lpi_timer;
+	__le16	fec_cfg;
+	u8	duplex_state;
+	u8	option_flags;
+	char	phy_vendor_name[16];
+	char	phy_vendor_partnumber[16];
+	__le16	support_pam4_speeds;
+	__le16	force_pam4_link_speed;
+	__le16	auto_pam4_link_speed_mask;
+	u8	link_partner_pam4_adv_speeds;
+	u8	valid;
+};
... (truncated)
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_sriov.c`

**Changed lines:**
```diff
-	if (BNXT_FWD_RESP_SIZE_ERR(msg_size))
+	if (BNXT_FWD_RESP_SIZE_ERR(msg_size)) {
+		netdev_warn_once(bp->dev, "HWRM fwd response too big (%d bytes)\n",
+				 msg_size);
+	}
-		struct hwrm_port_phy_qcfg_output phy_qcfg_resp = {0};
+		struct hwrm_port_phy_qcfg_output_compat phy_qcfg_resp = {};
+		/* New SPEEDS2 fields are beyond the legacy structure, so
+		 * clear the SPEEDS2_SUPPORTED flag.
+		 */
+		phy_qcfg_resp.option_flags &=
+			~PORT_PHY_QCAPS_RESP_FLAGS2_SPEEDS2_SUPPORTED;
```

### File: `net/unix/af_unix.c`

**Changed lines:**
```diff
-			} else if (sock_flag(sk, SOCK_URGINLINE)) {
-				if (!(flags & MSG_PEEK)) {
+			} else if (!(flags & MSG_PEEK)) {
+				if (sock_flag(sk, SOCK_URGINLINE)) {
+				} else {
+					__skb_unlink(skb, &sk->sk_receive_queue);
+					WRITE_ONCE(u->oob_skb, NULL);
+					unlinked_skb = skb;
+					skb = skb_peek(&sk->sk_receive_queue);
-			} else if (flags & MSG_PEEK) {
-				skb = NULL;
-			} else {
-				__skb_unlink(skb, &sk->sk_receive_queue);
-				WRITE_ONCE(u->oob_skb, NULL);
-				unlinked_skb = skb;
-				skb = skb_peek(&sk->sk_receive_queue);
+			} else if (!sock_flag(sk, SOCK_URGINLINE)) {
+				skb = skb_peek_next(skb, &sk->sk_receive_queue);
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_hwrm.c`

**Changed lines:**
```diff
-			 req_type, token->seq_id, rc);
+			 req_type, le16_to_cpu(ctx->req->seq_id), rc);
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=49ae997f8f0d5e268bbd271c5fd66166ce8287fe

### Commit Message
```
[PATCH] nilfs2: add missing check for inode numbers on directory
 entries

Syzbot reported that mounting and unmounting a specific pattern of
corrupted nilfs2 filesystem images causes a use-after-free of metadata
file inodes, which triggers a kernel bug in lru_add_fn().

As Jan Kara pointed out, this is because the link count of a metadata file
gets corrupted to 0, and nilfs_evict_inode(), which is called from iput(),
tries to delete that inode (ifile inode in this case).

The inconsistency occurs because directories containing the inode numbers
of these metadata files that should not be visible in the namespace are
read without checking.

Fix this issue by treating the inode numbers of these internal files as
errors in the sanity check helper when reading directory folios/pages.

Also thanks to Hillf Danton and Matthew Wilcox for their initial mm-layer
analysis.

Link: https://lkml.kernel.org/r/20240623051135.4180-3-konishi.ryusuke@gmail.com
Signed-off-by: Ryusuke Konishi <konishi.ryusuke@gmail.com>
Reported-by: syzbot+d79afb004be235636ee8@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=d79afb004be235636ee8
Reported-by: Jan Kara <jack@suse.cz>
Closes: https://lkml.kernel.org/r/20240617075758.wewhukbrjod5fp5o@quack3
Tested-by: Ryusuke Konishi <konishi.ryusuke@gmail.com>
Cc: Hillf Danton <hdanton@sina.com>
Cc: Matthew Wilcox (Oracle) <willy@infradead.org>
Cc: <stable@vger.kernel.org>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 fs/nilfs2/dir.c   | 6 ++++++
 fs/nilfs2/nilfs.h | 5 +++++
 2 files changed, 11 insertions(+)
```

### File: `fs/nilfs2/dir.c`

**Changed lines:**
```diff
+		if (unlikely(p->inode &&
+			     NILFS_PRIVATE_INODE(le64_to_cpu(p->inode))))
+			goto Einumber;
+	goto bad_entry;
+Einumber:
+	error = "disallowed inode number";
```

### File: `fs/nilfs2/nilfs.h`

**Changed lines:**
```diff
+#define NILFS_PRIVATE_INODE(ino) ({					\
+	ino_t __ino = (ino);						\
+	((__ino) < NILFS_USER_INO && (__ino) != NILFS_ROOT_INO &&	\
+	 (__ino) != NILFS_SKETCH_INO); })
+
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=83a7eefedc9b56fe7bfeff13b6c7356688ffa670

### Commit Message
```
[PATCH] Linux 6.10-rc3

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc2
+EXTRAVERSION = -rc3
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cea2a26553ace13ee36b56dc09ad548b5e6907df

### Commit Message
```
[PATCH] mailmap: Add my outdated addresses to the map file

There is a couple of outdated addresses that are still visible
in the Git history, add them to .mailmap.

While at it, replace one in the comment.

Signed-off-by: Andy Shevchenko <andriy.shevchenko@linux.intel.com>
Signed-off-by: Linus Torvalds <torvalds@linux-foundation.org>
---
 .mailmap                                  | 2 ++
 drivers/media/pci/saa7134/saa7134-cards.c | 2 +-
 2 files changed, 3 insertions(+), 1 deletion(-)
```

### File: `.mailmap`

**Changed lines:**
```diff
+Andy Shevchenko <andy@kernel.org> <andy@smile.org.ua>
+Andy Shevchenko <andy@kernel.org> <ext-andriy.shevchenko@nokia.com>
```

### File: `drivers/media/pci/saa7134/saa7134-cards.c`

**Changed lines:**
```diff
-		/* Andy Shevchenko <andy@smile.org.ua> */
+		/* Andy Shevchenko <andy@kernel.org> */
```
