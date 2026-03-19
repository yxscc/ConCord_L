# Patch Context: SYZBOT-c12e2f941af1feb5

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8d8d276ba2fb5f9ac4984f5c10ae60858090babc

### Commit Message
```
[PATCH 1/2] tracing/osnoise: Fix build when timerlat is not enabled

To fix some critical section races, the interface_lock was added to a few
locations. One of those locations was above where the interface_lock was
declared, so the declaration was moved up before that usage.
Unfortunately, where it was placed was inside a CONFIG_TIMERLAT_TRACER
ifdef block. As the interface_lock is used outside that config, this broke
the build when CONFIG_OSNOISE_TRACER was enabled but
CONFIG_TIMERLAT_TRACER was not.

Cc: Masami Hiramatsu <mhiramat@kernel.org>
Cc: Mathieu Desnoyers <mathieu.desnoyers@efficios.com>
Cc: "Helena Anna" <helena.anna.dubel@intel.com>
Cc: "Luis Claudio R. Goncalves" <lgoncalv@redhat.com>
Cc: Tomas Glozar <tglozar@redhat.com>
Link: https://lore.kernel.org/20240909103231.23a289e2@gandalf.local.home
Fixes: e6a53481da29 ("tracing/timerlat: Only clear timer if a kthread exists")
Reported-by: "Bityutskiy, Artem" <artem.bityutskiy@intel.com>
Signed-off-by: Steven Rostedt (Google) <rostedt@goodmis.org>
---
 kernel/trace/trace_osnoise.c | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
```

### File: `kernel/trace/trace_osnoise.c`

**Changed lines:**
```diff
+/*
+ * Protect the interface.
+ */
+static struct mutex interface_lock;
+
-/*
- * Protect the interface.
- */
-static struct mutex interface_lock;
-
```

### File: `kernel/trace/trace.c`

**Changed lines:**
```diff
-static inline int run_tracer_selftest(struct tracer *type)
-{
-	return 0;
-}
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=77f587896757708780a7e8792efe62939f25a5ab

### Commit Message
```
[PATCH 1/9] arm64: dts: rockchip: Remove broken tsadc pinctrl binding
 for rk356x

There is no pinctrl "init" handling in the tsadc driver.
Let's remove this binding.

Signed-off-by: Alexander Shiyan <eagle.alexander923@gmail.com>
Link: https://lore.kernel.org/r/20240709182029.1318214-1-eagle.alexander923@gmail.com
Signed-off-by: Heiko Stuebner <heiko@sntech.de>
---
 arch/arm64/boot/dts/rockchip/rk356x.dtsi | 7 +++----
 1 file changed, 3 insertions(+), 4 deletions(-)
```

### File: `arch/arm64/boot/dts/rockchip/rk356x.dtsi`

**Changed lines:**
```diff
-		pinctrl-names = "init", "default", "sleep";
-		pinctrl-0 = <&tsadc_pin>;
-		pinctrl-1 = <&tsadc_shutorg>;
-		pinctrl-2 = <&tsadc_pin>;
+		pinctrl-names = "default", "sleep";
+		pinctrl-0 = <&tsadc_shutorg>;
+		pinctrl-1 = <&tsadc_pin>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3328-rock-pi-e.dts`

**Changed lines:**
```diff
-			rockchip,pins = <2 RK_PA6 RK_FUNC_GPIO &pcfg_pull_up>;
+			rockchip,pins = <0 RK_PA2 RK_FUNC_GPIO &pcfg_pull_up>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
+	pinctrl-1 = <&i2s0_2ch_bus_bclk_off>;
- * Therefore we have to redefine the i2s0_2ch_bus definition to prevent
- * conflicts.
+ * Therefore we have to redefine the i2s0_2ch_bus and i2s0_2ch_bus_bclk_off
+ * definitions to prevent conflicts.
+&i2s0_2ch_bus_bclk_off {
+	rockchip,pins =
+		<3 RK_PD0 RK_FUNC_GPIO &pcfg_pull_none>,
+		<3 RK_PD2 1 &pcfg_pull_none>,
+		<3 RK_PD3 1 &pcfg_pull_none>,
+		<3 RK_PD7 1 &pcfg_pull_none>;
+};
+
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
+&gpio3 {
+	/*
+	 * The Qseven BIOS_DISABLE signal on the RK3399-Q7 keeps the on-module
+	 * eMMC and SPI flash powered-down initially (in fact it keeps the
+	 * reset signal asserted). BIOS_DISABLE_OVERRIDE pin allows to override
+	 * that signal so that eMMC and SPI can be used regardless of the state
+	 * of the signal.
+	 */
+	bios-disable-override-hog {
+		gpios = <RK_PD5 GPIO_ACTIVE_LOW>;
+		gpio-hog;
+		line-name = "bios_disable_override";
+		output-high;
+	};
+};
+
-	pinctrl-0 = <&q7_thermal_pin>;
+	pinctrl-0 = <&q7_thermal_pin &bios_disable_override_hog_pin>;
+		bios_disable_override_hog_pin: bios-disable-override-hog-pin {
+			rockchip,pins =
+				<3 RK_PD5 RK_FUNC_GPIO &pcfg_pull_down>;
+		};
+
```

### File: `Documentation/devicetree/bindings/soc/rockchip/grf.yaml`

**Changed lines:**
```diff
-              - rockchip,rk3588-vo-grf
+              - rockchip,rk3588-vo0-grf
+              - rockchip,rk3588-vo1-grf
+      - items:
+          - const: rockchip,rk3588-vo-grf
+          - const: syscon
+        deprecated: true
+        description: Use rockchip,rk3588-vo{0,1}-grf instead.
+              - rockchip,rk3588-vo0-grf
+              - rockchip,rk3588-vo1-grf
```

### File: `arch/arm64/boot/dts/rockchip/rk3588-base.dtsi`

**Changed lines:**
```diff
-		compatible = "rockchip,rk3588-vo-grf", "syscon";
+		compatible = "rockchip,rk3588-vo0-grf", "syscon";
-		compatible = "rockchip,rk3588-vo-grf", "syscon";
-		reg = <0x0 0xfd5a8000 0x0 0x100>;
+		compatible = "rockchip,rk3588-vo1-grf", "syscon";
+		reg = <0x0 0xfd5a8000 0x0 0x4000>;
```

### File: `drivers/firmware/qcom/qcom_qseecom_uefisecapp.c`

**Changed lines:**
```diff
+	if (!__qcuefi) {
+		mutex_unlock(&__qcuefi_lock);
+		return NULL;
+	}
```

### File: `arch/riscv/boot/dts/starfive/jh7110-common.dtsi`

**Changed lines:**
```diff
+&syscrg {
+	assigned-clocks = <&syscrg JH7110_SYSCLK_CPU_CORE>,
+			  <&pllclk JH7110_PLLCLK_PLL0_OUT>;
+	assigned-clock-rates = <500000000>, <1500000000>;
+};
+
```

### File: `drivers/platform/cznic/Kconfig`

**Changed lines:**
```diff
-	depends on HW_RANDOM
+	depends on HW_RANDOM=y || HW_RANDOM=TURRIS_OMNIA_MCU
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de5cb0dcb74c294ec527eddfe5094acfdb21ff21

### Commit Message
```
[PATCH 1/3] x86: support user address masking instead of
 non-speculative conditional

The Spectre-v1 mitigations made "access_ok()" much more expensive, since
it has to serialize execution with the test for a valid user address.

All the normal user copy routines avoid this by just masking the user
address with a data-dependent mask instead, but the fast
"unsafe_user_read()" kind of patterms that were supposed to be a fast
case got slowed down.

This introduces a notion of using

	src = masked_user_access_begin(src);

to do the user address sanity using a data-dependent mask instead of the
more traditional conditional

	if (user_read_access_begin(src, len)) {

model.

This model only works for dense accesses that start at 'src' and on
architectures that have a guard region that is guaranteed to fault in
between the user space and the kernel space area.

With this, the user access doesn't need to be manually checked, because
a bad address is guaranteed to fault (by some architecture masking
trick: on x86-64 this involves just turning an invalid user address into
all ones, since we don't map the top of address space).

This only converts a couple of examples for now.  Example x86-64 code
generation for loading two words from user space:

        stac
        mov    %rax,%rcx
        sar    $0x3f,%rcx
        or     %rax,%rcx
        mov    (%rcx),%r13
        mov    0x8(%rcx),%r14
        clac

where all the error handling and -EFAULT is now purely handled out of
line by the exception path.

Of course, if the micro-architecture does badly at 'clac' and 'stac',
the above is still pitifully slow.  But at least we did as well as we
could.

Signed-off-by: Linus Torvalds <torvalds@linux-foundation.org>
---
 arch/x86/include/asm/uaccess_64.h | 8 ++++++++
 fs/select.c                       | 4 +++-
 include/linux/uaccess.h           | 7 +++++++
 lib/strncpy_from_user.c           | 9 +++++++++
 lib/strnlen_user.c                | 9 +++++++++
 5 files changed, 36 insertions(+
```

### File: `arch/x86/include/asm/uaccess_64.h`

**Changed lines:**
```diff
+/*
+ * Masking the user address is an alternative to a conditional
+ * user_access_begin that can avoid the fencing. This only works
+ * for dense accesses starting at the address.
+ */
+#define mask_user_address(x) ((typeof(x))((long)(x)|((long)(x)>>63)))
+#define masked_user_access_begin(x) ({ __uaccess_begin(); mask_user_address(x); })
+
```

### File: `fs/select.c`

**Changed lines:**
```diff
-		if (!user_read_access_begin(from, sizeof(*from)))
+		if (can_do_masked_user_access())
+			from = masked_user_access_begin(from);
+		else if (!user_read_access_begin(from, sizeof(*from)))
```

### File: `include/linux/uaccess.h`

**Changed lines:**
```diff
+#ifdef masked_user_access_begin
+ #define can_do_masked_user_access() 1
+#else
+ #define can_do_masked_user_access() 0
+ #define masked_user_access_begin(src) NULL
+#endif
+
```

### File: `lib/strncpy_from_user.c`

**Changed lines:**
```diff
+	if (can_do_masked_user_access()) {
+		long retval;
+
+		src = masked_user_access_begin(src);
+		retval = do_strncpy_from_user(dst, src, count, count);
+		user_read_access_end();
+		return retval;
+	}
+
```

### File: `lib/strnlen_user.c`

**Changed lines:**
```diff
+	if (can_do_masked_user_access()) {
+		long retval;
+
+		str = masked_user_access_begin(str);
+		retval = do_strnlen_user(str, count, count);
+		user_read_access_end();
+		return retval;
+	}
+
```

### File: `arch/x86/include/asm/uaccess_64.h`

**Changed lines:**
```diff
-#define masked_user_access_begin(x) ({ __uaccess_begin(); mask_user_address(x); })
+#define masked_user_access_begin(x) ({ \
+	__auto_type __masked_ptr = mask_user_address(x); \
+	__uaccess_begin(); __masked_ptr; })
```

### File: `arch/x86/include/asm/uaccess_64.h`

**Changed lines:**
```diff
-#define masked_user_access_begin(x) ({ \
-	__auto_type __masked_ptr = mask_user_address(x); \
+#define masked_user_access_begin(x) ({				\
+	__auto_type __masked_ptr = (x);				\
+	__masked_ptr = mask_user_address(__masked_ptr);		\
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=da3ea35007d0af457a0afc87e84fddaebc4e0b63

### Commit Message
```
[PATCH] Linux 6.11-rc7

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

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5af1f84ed13a416297ab9ced7537f4d5ae7f329a

### Commit Message
```
[PATCH] Bluetooth: hci_sync: Fix UAF on hci_abort_conn_sync

Connections may be cleanup while waiting for the commands to complete so
this attempts to check if the connection handle remains valid in case of
errors that would lead to call hci_conn_failed:

BUG: KASAN: slab-use-after-free in hci_conn_failed+0x1f/0x160
Read of size 8 at addr ffff888001376958 by task kworker/u3:0/52

CPU: 0 PID: 52 Comm: kworker/u3:0 Not tainted
6.5.0-rc1-00527-g2dfe76d58d3a #5615
Hardware name: QEMU Standard PC (Q35 + ICH9, 2009), BIOS
1.16.2-1.fc38 04/01/2014
Workqueue: hci0 hci_cmd_sync_work
Call Trace:
 <TASK>
 dump_stack_lvl+0x1d/0x70
 print_report+0xce/0x620
 ? __virt_addr_valid+0xd4/0x150
 ? hci_conn_failed+0x1f/0x160
 kasan_report+0xd1/0x100
 ? hci_conn_failed+0x1f/0x160
 hci_conn_failed+0x1f/0x160
 hci_abort_conn_sync+0x237/0x360

Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 net/bluetooth/hci_sync.c | 45 ++++++++++++++++++++++++++--------------
 1 file changed, 29 insertions(+), 16 deletions(-)
```

### File: `net/bluetooth/hci_sync.c`

**Changed lines:**
```diff
-	int err;
+	int err = 0;
+	u16 handle = conn->handle;
-		return hci_disconnect_sync(hdev, conn, reason);
+		err = hci_disconnect_sync(hdev, conn, reason);
+		break;
-		/* Cleanup hci_conn object if it cannot be cancelled as it
-		 * likelly means the controller and host stack are out of sync
-		 * or in case of LE it was still scanning so it can be cleanup
-		 * safely.
-		 */
-		if (err) {
-			hci_dev_lock(hdev);
-			hci_conn_failed(conn, err);
-			hci_dev_unlock(hdev);
-		}
-		return err;
+		break;
-		return hci_reject_conn_sync(hdev, conn, reason);
+		err = hci_reject_conn_sync(hdev, conn, reason);
+		break;
-		break;
+		return 0;
-	return 0;
+	/* Cleanup hci_conn object if it cannot be cancelled as it
+	 * likelly means the controller and host stack are out of sync
+	 * or in case of LE it was still scanning so it can be cleanup
+	 * safely.
+	 */
+	if (err) {
+		struct hci_conn *c;
+
+		/* Check if the connection hasn't been cleanup while waiting
+		 * commands to complete.
+		 */
+		c = hci_conn_hash_lookup_handle(hdev, handle);
+		if (!c || c != conn)
+			return 0;
+
+		hci_dev_lock(hdev);
+		hci_conn_failed(conn, err);
+		hci_dev_unlock(hdev);
+	}
+
+	return err;
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d1f2d51b711a3b7f1ae1b46701c769c1d580fa7f

### Commit Message
```
[PATCH 01/12] clk: qcom: clk-alpha-pll: Fix the pll post div mask

The PLL_POST_DIV_MASK should be 0 to (width - 1) bits. Fix it.

Fixes: 1c3541145cbf ("clk: qcom: support for 2 bit PLL post divider")
Cc: stable@vger.kernel.org
Reviewed-by: Konrad Dybcio <konrad.dybcio@linaro.org>
Signed-off-by: Satya Priya Kakitapalli <quic_skakitap@quicinc.com>
Link: https://lore.kernel.org/r/20240731062916.2680823-2-quic_skakitap@quicinc.com
Signed-off-by: Bjorn Andersson <andersson@kernel.org>
---
 drivers/clk/qcom/clk-alpha-pll.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `drivers/clk/qcom/clk-alpha-pll.c`

**Changed lines:**
```diff
-# define PLL_POST_DIV_MASK(p)	GENMASK((p)->width, 0)
+# define PLL_POST_DIV_MASK(p)	GENMASK((p)->width - 1, 0)
```

### File: `drivers/clk/qcom/clk-alpha-pll.c`

**Changed lines:**
```diff
-				  PLL_POST_DIV_MASK(pll) << PLL_POST_DIV_SHIFT,
-				  val << PLL_POST_DIV_SHIFT);
+				  PLL_POST_DIV_MASK(pll) << pll->post_div_shift,
+				  val << pll->post_div_shift);
```

### File: `drivers/clk/qcom/clk-alpha-pll.c`

**Changed lines:**
```diff
+	if (!clk_hw_is_enabled(hw))
+		return 0;
+
```

### File: `drivers/clk/qcom/clk-alpha-pll.c`

**Changed lines:**
```diff
+# define PLL_ALPHA_MSB		BIT(15)
+static void zonda_pll_adjust_l_val(unsigned long rate, unsigned long prate, u32 *l)
+{
+	u64 remainder, quotient;
+
+	quotient = rate;
+	remainder = do_div(quotient, prate);
+	*l = quotient;
+
+	if ((remainder * 2) / prate)
+		*l = *l + 1;
+}
+
+	if (a & PLL_ALPHA_MSB)
+		zonda_pll_adjust_l_val(rate, prate, &l);
+
```

### File: `drivers/clk/qcom/gcc-x1e80100.c`

**Changed lines:**
```diff
-	.pwrsts = PWRSTS_OFF_ON,
+	.pwrsts = PWRSTS_RET_ON,
-	.pwrsts = PWRSTS_OFF_ON,
+	.pwrsts = PWRSTS_RET_ON,
```

### File: `drivers/clk/qcom/gcc-ipq9574.c`

**Changed lines:**
```diff
-	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT],
+	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT_EVO],
-	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT],
+	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT_EVO],
-	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT],
+	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT_EVO],
-	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT],
+	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT_EVO],
-	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT],
+	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT_EVO],
-	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT],
+	.regs = clk_alpha_pll_regs[CLK_ALPHA_PLL_TYPE_DEFAULT_EVO],
```

### File: `drivers/clk/qcom/gcc-x1e80100.c`

**Changed lines:**
```diff
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
```

### File: `drivers/clk/qcom/gcc-sm8550.c`

**Changed lines:**
```diff
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
... (truncated)
```

### File: `drivers/clk/qcom/clk-rcg.h`

**Changed lines:**
```diff
+extern const struct clk_ops clk_rcg2_shared_no_init_park_ops;
```

### File: `drivers/clk/qcom/clk-rcg2.c`

**Changed lines:**
```diff
+static int clk_rcg2_shared_no_init_park(struct clk_hw *hw)
+{
+	struct clk_rcg2 *rcg = to_clk_rcg2(hw);
+
+	/*
+	 * Read the config register so that the parent is properly mapped at
+	 * registration time.
+	 */
+	regmap_read(rcg->clkr.regmap, rcg->cmd_rcgr + CFG_REG, &rcg->parked_cfg);
+
+	return 0;
+}
+
+/*
+ * Like clk_rcg2_shared_ops but skip the init so that the clk frequency is left
+ * unchanged at registration time.
+ */
+const struct clk_ops clk_rcg2_shared_no_init_park_ops = {
+	.init = clk_rcg2_shared_no_init_park,
+	.enable = clk_rcg2_shared_enable,
+	.disable = clk_rcg2_shared_disable,
+	.get_parent = clk_rcg2_shared_get_parent,
+	.set_parent = clk_rcg2_shared_set_parent,
+	.recalc_rate = clk_rcg2_shared_recalc_rate,
+	.determine_rate = clk_rcg2_determine_rate,
+	.set_rate = clk_rcg2_shared_set_rate,
+	.set_rate_and_parent = clk_rcg2_shared_set_rate_and_parent,
+};
+EXPORT_SYMBOL_GPL(clk_rcg2_shared_no_init_park_ops);
+
```

### File: `drivers/clk/qcom/gcc-sm8550.c`

**Changed lines:**
```diff
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_shared_no_init_park_ops,
```

### File: `drivers/clk/qcom/gcc-sm8650.c`

**Changed lines:**
```diff
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-		.ops = &clk_rcg2_shared_ops,
+		.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
... (truncated)
```

### File: `drivers/clk/starfive/clk-starfive-jh7110-sys.c`

**Changed lines:**
```diff
+/*
+ * This clock notifier is called when the rate of PLL0 clock is to be changed.
+ * The cpu_root clock should save the curent parent clock and switch its parent
+ * clock to osc before PLL0 rate will be changed. Then switch its parent clock
+ * back after the PLL0 rate is completed.
+ */
+static int jh7110_pll0_clk_notifier_cb(struct notifier_block *nb,
+				       unsigned long action, void *data)
+{
+	struct jh71x0_clk_priv *priv = container_of(nb, struct jh71x0_clk_priv, pll_clk_nb);
+	struct clk *cpu_root = priv->reg[JH7110_SYSCLK_CPU_ROOT].hw.clk;
+	int ret = 0;
+
+	if (action == PRE_RATE_CHANGE) {
+		struct clk *osc = clk_get(priv->dev, "osc");
+
+		priv->original_clk = clk_get_parent(cpu_root);
+		ret = clk_set_parent(cpu_root, osc);
+		clk_put(osc);
+	} else if (action == POST_RATE_CHANGE) {
+		ret = clk_set_parent(cpu_root, priv->original_clk);
+	}
+
+	return notifier_from_errno(ret);
+}
+
-		clk_put(pllclk);
+		priv->pll_clk_nb.notifier_call = jh7110_pll0_clk_notifier_cb;
+		ret = clk_notifier_register(pllclk, &priv->pll_clk_nb);
+		if (ret)
+			return ret;
```

### File: `drivers/clk/starfive/clk-starfive-jh71x0.h`

**Changed lines:**
```diff
+	struct clk *original_clk;
+	struct notifier_block pll_clk_nb;
```

### File: `drivers/clk/qcom/gcc-sc8280xp.c`

**Changed lines:**
```diff
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
-	.ops = &clk_rcg2_shared_ops,
+	.ops = &clk_rcg2_ops,
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=333b4fd11e89b29c84c269123f871883a30be586

### Commit Message
```
[PATCH] Bluetooth: L2CAP: Fix uaf in l2cap_connect

[Syzbot reported]
BUG: KASAN: slab-use-after-free in l2cap_connect.constprop.0+0x10d8/0x1270 net/bluetooth/l2cap_core.c:3949
Read of size 8 at addr ffff8880241e9800 by task kworker/u9:0/54

CPU: 0 UID: 0 PID: 54 Comm: kworker/u9:0 Not tainted 6.11.0-rc6-syzkaller-00268-g788220eee30d #0
Hardware name: Google Google Compute Engine/Google Compute Engine, BIOS Google 08/06/2024
Workqueue: hci2 hci_rx_work
Call Trace:
 <TASK>
 __dump_stack lib/dump_stack.c:93 [inline]
 dump_stack_lvl+0x116/0x1f0 lib/dump_stack.c:119
 print_address_description mm/kasan/report.c:377 [inline]
 print_report+0xc3/0x620 mm/kasan/report.c:488
 kasan_report+0xd9/0x110 mm/kasan/report.c:601
 l2cap_connect.constprop.0+0x10d8/0x1270 net/bluetooth/l2cap_core.c:3949
 l2cap_connect_req net/bluetooth/l2cap_core.c:4080 [inline]
 l2cap_bredr_sig_cmd net/bluetooth/l2cap_core.c:4772 [inline]
 l2cap_sig_channel net/bluetooth/l2cap_core.c:5543 [inline]
 l2cap_recv_frame+0xf0b/0x8eb0 net/bluetooth/l2cap_core.c:6825
 l2cap_recv_acldata+0x9b4/0xb70 net/bluetooth/l2cap_core.c:7514
 hci_acldata_packet net/bluetooth/hci_core.c:3791 [inline]
 hci_rx_work+0xaab/0x1610 net/bluetooth/hci_core.c:4028
 process_one_work+0x9c5/0x1b40 kernel/workqueue.c:3231
 process_scheduled_works kernel/workqueue.c:3312 [inline]
 worker_thread+0x6c8/0xed0 kernel/workqueue.c:3389
 kthread+0x2c1/0x3a0 kernel/kthread.c:389
 ret_from_fork+0x45/0x80 arch/x86/kernel/process.c:147
 ret_from_fork_asm+0x1a/0x30 arch/x86/entry/entry_64.S:244
...

Freed by task 5245:
 kasan_save_stack+0x33/0x60 mm/kasan/common.c:47
 kasan_save_track+0x14/0x30 mm/kasan/common.c:68
 kasan_save_free_info+0x3b/0x60 mm/kasan/generic.c:579
 poison_slab_object+0xf7/0x160 mm/kasan/common.c:240
 __kasan_slab_free+0x32/0x50 mm/kasan/common.c:256
 kasan_slab_free include/linux/kasan.h:184 [inline]
 slab_free_hook mm/slub.c:2256 [inline]
 slab_free mm/slub.c:4477 [inline]
 kfree+0x12a/0x3b0 mm/slub.c:4598
 l2cap_conn_free ne
```

### File: `net/bluetooth/hci_core.c`

**Changed lines:**
```diff
+	if (conn && hci_dev_test_flag(hdev, HCI_MGMT))
+		mgmt_device_connected(hdev, conn, NULL, 0);
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
-	if (!ev->status && !test_bit(HCI_CONN_MGMT_CONNECTED, &conn->flags)) {
+	if (!ev->status) {
```

### File: `net/bluetooth/l2cap_core.c`

**Changed lines:**
```diff
-	struct hci_dev *hdev = conn->hcon->hdev;
-	struct hci_conn *hcon = conn->hcon;
-
-	hci_dev_lock(hdev);
-	if (hci_dev_test_flag(hdev, HCI_MGMT))
-		mgmt_device_connected(hdev, hcon, NULL, 0);
-	hci_dev_unlock(hdev);
-
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1868f9d0260e9afaf7c6436d14923ae12eaea465

### Commit Message
```
[PATCH] orangefs: Constify struct kobj_type

'struct kobj_type' is not modified. It is only used in kobject_init()
which takes a 'const struct kobj_type *ktype' parameter.

Constifying this structure moves some data to a read-only section,
so increase over all security.

On a x86_64, compiled with defconfig:
Before:
======
   text	   data	    bss	    dec	    hex	filename
   7036	   2136	     56	   9228	   240c	fs/orangefs/orangefs-sysfs.o

After:
======
   text	   data	    bss	    dec	    hex	filename
   7484	   1880	     56	   9420	   24cc	fs/orangefs/orangefs-sysfs.o

Signed-off-by: Huang Xiaojia <huangxiaojia2@huawei.com>
Signed-off-by: Mike Marshall <hubcap@omnibond.com>
---
 fs/orangefs/orangefs-sysfs.c | 14 +++++++-------
 1 file changed, 7 insertions(+), 7 deletions(-)
```

### File: `fs/orangefs/orangefs-sysfs.c`

**Changed lines:**
```diff
-static struct kobj_type orangefs_ktype = {
+static const struct kobj_type orangefs_ktype = {
-static struct kobj_type acache_orangefs_ktype = {
+static const struct kobj_type acache_orangefs_ktype = {
-static struct kobj_type capcache_orangefs_ktype = {
+static const struct kobj_type capcache_orangefs_ktype = {
-static struct kobj_type ccache_orangefs_ktype = {
+static const struct kobj_type ccache_orangefs_ktype = {
-static struct kobj_type ncache_orangefs_ktype = {
+static const struct kobj_type ncache_orangefs_ktype = {
-static struct kobj_type pc_orangefs_ktype = {
+static const struct kobj_type pc_orangefs_ktype = {
-static struct kobj_type stats_orangefs_ktype = {
+static const struct kobj_type stats_orangefs_ktype = {
```
