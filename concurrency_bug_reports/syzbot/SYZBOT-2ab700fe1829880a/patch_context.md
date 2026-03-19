# Patch Context: SYZBOT-2ab700fe1829880a

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=eb1d969203eb8212741751f88dcf5cb56bb11830

### Commit Message
```
[PATCH] media: vivid: fix control handler mutex deadlock

vivid_update_format_cap() can be called from an s_ctrl callback.
In that case (keep_controls == true) no control framework functions
can be called that take the control handler mutex.

The new call to v4l2_ctrl_modify_dimensions() did exactly that.

Signed-off-by: Hans Verkuil <hverkuil-cisco@xs4all.nl>
Fixes: 6bc7643d1b9c (media: vivid: add pixel_array test control)
Signed-off-by: Mauro Carvalho Chehab <mchehab@kernel.org>
---
 drivers/media/test-drivers/vivid/vivid-vid-cap.c | 8 ++++++++
 1 file changed, 8 insertions(+)
```

### File: `drivers/media/test-drivers/vivid/vivid-vid-cap.c`

**Changed lines:**
```diff
+
+	/*
+	 * We can be called from within s_ctrl, in that case we can't
+	 * modify controls. Luckily we don't need to in that case.
+	 */
+	if (keep_controls)
+		return;
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f0cc749254d12c78e93dae3b27b21dc9546843d0

### Commit Message
```
[PATCH] cgroup,freezer: hold cpu_hotplug_lock before freezer_mutex in
 freezer_css_{online,offline}()

syzbot is again reporting circular locking dependency between
cpu_hotplug_lock and freezer_mutex. Do like what we did with
commit 57dcd64c7e036299 ("cgroup,freezer: hold cpu_hotplug_lock
before freezer_mutex").

Reported-by: syzbot <syzbot+2ab700fe1829880a2ec6@syzkaller.appspotmail.com>
Closes: https://syzkaller.appspot.com/bug?extid=2ab700fe1829880a2ec6
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Tested-by: syzbot <syzbot+2ab700fe1829880a2ec6@syzkaller.appspotmail.com>
Fixes: f5d39b020809 ("freezer,sched: Rewrite core freezer logic")
Cc: stable@vger.kernel.org # v6.1+
Signed-off-by: Tejun Heo <tj@kernel.org>
---
 kernel/cgroup/legacy_freezer.c | 8 ++++++--
 1 file changed, 6 insertions(+), 2 deletions(-)
```

### File: `kernel/cgroup/legacy_freezer.c`

**Changed lines:**
```diff
+	cpus_read_lock();
-		static_branch_inc(&freezer_active);
+		static_branch_inc_cpuslocked(&freezer_active);
+	cpus_read_unlock();
+	cpus_read_lock();
-		static_branch_dec(&freezer_active);
+		static_branch_dec_cpuslocked(&freezer_active);
+	cpus_read_unlock();
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=022ce8862dff83c859089cd14bc4dca0733e2f90

### Commit Message
```
[PATCH 1/8] MAINTAINERS: Add myself as I2C host drivers maintainer

I will help Wolfram out with the i2c controllers patches.

Signed-off-by: Andi Shyti <andi.shyti@kernel.org>
Acked-by: Krzysztof Kozlowski <krzysztof.kozlowski@linaro.org>
Signed-off-by: Wolfram Sang <wsa@kernel.org>
---
 MAINTAINERS | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+M:	Andi Shyti <andi.shyti@kernel.org>
-S:	Odd Fixes
+S:	Maintained
```

### File: `drivers/i2c/busses/i2c-img-scb.c`

**Changed lines:**
```diff
- * Worst incs are 1 (innacurate) and 16*256 (irregular).
+ * Worst incs are 1 (inaccurate) and 16*256 (irregular).
```

### File: `drivers/i2c/busses/i2c-mchp-pci1xxxx.c`

**Changed lines:**
```diff
-static void pci1xxxx_i2c_shutdown(struct pci1xxxx_i2c *i2c)
+static void pci1xxxx_i2c_shutdown(void *data)
+	struct pci1xxxx_i2c *i2c = data;
+
-	ret = devm_add_action(dev, (void (*)(void *))pci1xxxx_i2c_shutdown, i2c);
+	ret = devm_add_action(dev, pci1xxxx_i2c_shutdown, i2c);
```

### File: `drivers/i2c/busses/i2c-designware-core.h`

**Changed lines:**
```diff
+#define DW_IC_DATA_CMD_FIRST_DATA_BYTE		BIT(11)
```

### File: `drivers/i2c/busses/i2c-designware-slave.c`

**Changed lines:**
```diff
+			if (tmp & DW_IC_DATA_CMD_FIRST_DATA_BYTE)
+				i2c_slave_event(dev->slave,
+						I2C_SLAVE_WRITE_REQUESTED,
+						&val);
- first sets the IFLG in control register
- then updates the status register
- then raises an interrupt
```

### File: `drivers/i2c/busses/i2c-mv64xxx.c`

**Changed lines:**
```diff
+		/*
+		 * It seems that sometime the controller updates the status
+		 * register only after it asserts IFLG in control register.
+		 * This may result in weird bugs when in atomic mode. A delay
+		 * of 100 ns before reading the status register solves this
+		 * issue. This bug does not seem to appear when using
+		 * interrupts.
+		 */
+		if (drv_data->atomic)
+			ndelay(100);
+
```

### File: `drivers/i2c/busses/i2c-sprd.c`

**Changed lines:**
```diff
-	ret = pm_runtime_resume_and_get(i2c_dev->dev);
+	ret = pm_runtime_get_sync(i2c_dev->dev);
-		return ret;
+		dev_err(&pdev->dev, "Failed to resume device (%pe)\n", ERR_PTR(ret));
-	clk_disable_unprepare(i2c_dev->clk);
+
+	if (ret >= 0)
+		clk_disable_unprepare(i2c_dev->clk);
```

### File: `drivers/misc/eeprom/Kconfig`

**Changed lines:**
```diff
+	select REGMAP
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+RENESAS RZ/V2M I2C DRIVER
+M:	Fabrizio Castro <fabrizio.castro.jz@renesas.com>
+L:	linux-i2c@vger.kernel.org
+L:	linux-renesas-soc@vger.kernel.org
+S:	Supported
+F:	Documentation/devicetree/bindings/i2c/renesas,rzv2m.yaml
+F:	drivers/i2c/busses/i2c-rzv2m.c
+
```
