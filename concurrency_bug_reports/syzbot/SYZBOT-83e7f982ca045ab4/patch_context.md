# Patch Context: SYZBOT-83e7f982ca045ab4

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=02b670c1f88e78f42a6c5aee155c7b26960ca054

### Commit Message
```
[PATCH] x86/mm: Remove broken vsyscall emulation code from the page
 fault code

The syzbot-reported stack trace from hell in this discussion thread
actually has three nested page faults:

  https://lore.kernel.org/r/000000000000d5f4fc0616e816d4@google.com

... and I think that's actually the important thing here:

 - the first page fault is from user space, and triggers the vsyscall
   emulation.

 - the second page fault is from __do_sys_gettimeofday(), and that should
   just have caused the exception that then sets the return value to
   -EFAULT

 - the third nested page fault is due to _raw_spin_unlock_irqrestore() ->
   preempt_schedule() -> trace_sched_switch(), which then causes a BPF
   trace program to run, which does that bpf_probe_read_compat(), which
   causes that page fault under pagefault_disable().

It's quite the nasty backtrace, and there's a lot going on.

The problem is literally the vsyscall emulation, which sets

        current->thread.sig_on_uaccess_err = 1;

and that causes the fixup_exception() code to send the signal *despite* the
exception being caught.

And I think that is in fact completely bogus.  It's completely bogus
exactly because it sends that signal even when it *shouldn't* be sent -
like for the BPF user mode trace gathering.

In other words, I think the whole "sig_on_uaccess_err" thing is entirely
broken, because it makes any nested page-faults do all the wrong things.

Now, arguably, I don't think anybody should enable vsyscall emulation any
more, but this test case clearly does.

I think we should just make the "send SIGSEGV" be something that the
vsyscall emulation does on its own, not this broken per-thread state for
something that isn't actually per thread.

The x86 page fault code actually tried to deal with the "incorrect nesting"
by having that:

                if (in_interrupt())
                        return;

which ignores the sig_on_uaccess_err case when it happens in interrupts,
but as shown by this example, the
```

### File: `arch/x86/entry/vsyscall/vsyscall_64.c`

**Changed lines:**
```diff
-	/*
-	 * XXX: if access_ok, get_user, and put_user handled
-	 * sig_on_uaccess_err, this could go away.
-	 */
-
-	struct task_struct *tsk;
-	int prev_sig_on_uaccess_err;
-	tsk = current;
-
-	 * With a real vsyscall, page faults cause SIGSEGV.  We want to
-	 * preserve that behavior to make writing exploits harder.
+	 * With a real vsyscall, page faults cause SIGSEGV.
-	prev_sig_on_uaccess_err = current->thread.sig_on_uaccess_err;
-	current->thread.sig_on_uaccess_err = 1;
-
-	current->thread.sig_on_uaccess_err = prev_sig_on_uaccess_err;
-
-
-		/*
-		 * If we failed to generate a signal for any reason,
-		 * generate one here.  (This should be impossible.)
-		 */
-		if (WARN_ON_ONCE(!sigismember(&tsk->pending.signal, SIGBUS) &&
-				 !sigismember(&tsk->pending.signal, SIGSEGV)))
-			goto sigsegv;
-
-		return true;  /* Don't emulate the ret. */
+		goto sigsegv;
```

### File: `arch/x86/include/asm/processor.h`

**Changed lines:**
```diff
-	unsigned int		sig_on_uaccess_err:1;
```

### File: `arch/x86/mm/fault.c`

**Changed lines:**
```diff
-	if (fixup_exception(regs, X86_TRAP_PF, error_code, address)) {
-		/*
-		 * Any interrupt that takes a fault gets the fixup. This makes
-		 * the below recursive fault logic only apply to a faults from
-		 * task context.
-		 */
-		if (in_interrupt())
-			return;
-
-		/*
-		 * Per the above we're !in_interrupt(), aka. task context.
-		 *
-		 * In this case we need to make sure we're not recursively
-		 * faulting through the emulate_vsyscall() logic.
-		 */
-		if (current->thread.sig_on_uaccess_err && signal) {
-			sanitize_error_code(address, &error_code);
-
-			set_signal_archinfo(address, error_code);
-
-			if (si_code == SEGV_PKUERR) {
-				force_sig_pkuerr((void __user *)address, pkey);
-			} else {
-				/* XXX: hwpoison faults will set the wrong code. */
-				force_sig_fault(signal, si_code, (void __user *)address);
-			}
-		}
-
-		/*
-		 * Barring that, we can do the fixup and be happy.
-		 */
+	if (fixup_exception(regs, X86_TRAP_PF, error_code, address))
-	}
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5eb4573ea63d0c83bf58fb7c243fc2c2b6966c02

### Commit Message
```
[PATCH 01/50] arm64: dts: rockchip: set PHY address of MT7531 switch
 to 0x1f
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

The MT7531 switch listens on PHY address 0x1f on an MDIO bus. I've got two
findings that support this. There's no bootstrapping option to change the
PHY address of the switch. The Linux driver hardcodes 0x1f as the PHY
address of the switch. So the reg property on the device tree is currently
ignored by the Linux driver.

Therefore, describe the correct PHY address on Banana Pi BPI-R2 Pro that
has this switch.

Signed-off-by: Arınç ÜNAL <arinc.unal@arinc9.com>
Fixes: c1804463e5c6 ("arm64: dts: rockchip: Add mt7531 dsa node to BPI-R2-Pro board")
Link: https://lore.kernel.org/r/20240314-for-rockchip-mt7531-phy-address-v1-1-743b5873358f@arinc9.com
Signed-off-by: Heiko Stuebner <heiko@sntech.de>
---
 arch/arm64/boot/dts/rockchip/rk3568-bpi-r2-pro.dts | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `arch/arm64/boot/dts/rockchip/rk3568-bpi-r2-pro.dts`

**Changed lines:**
```diff
-	switch@0 {
+	switch@1f {
-		reg = <0>;
+		reg = <0x1f>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
+	pinctrl-names = "default";
+	pinctrl-0 = <&q7_thermal_pin>;
+
+	gpios {
+		q7_thermal_pin: q7-thermal-pin {
+			rockchip,pins =
+				<0 RK_PA3 RK_FUNC_GPIO &pcfg_pull_up>;
+		};
+	};
+
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
-&pmu_io_domains {
-	status = "okay";
-	pmu1830-supply = <&vcc_1v8>;
-};
-
-&pwm2 {
-	status = "okay";
-};
-
+&pmu_io_domains {
+	status = "okay";
+	pmu1830-supply = <&vcc_1v8>;
+};
+
+&pwm2 {
+	status = "okay";
+};
+
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
-			  <1 RK_PC2 RK_FUNC_GPIO &pcfg_pull_none>;
+			  <1 RK_PC2 RK_FUNC_GPIO &pcfg_pull_up>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
+&pcie_clkreqn_cpm {
+	rockchip,pins =
+		<2 RK_PD2 RK_FUNC_GPIO &pcfg_pull_up>;
+};
+
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma-haikou.dts`

**Changed lines:**
```diff
+	vpcie3v3-supply = <&vcc3v3_baseboard>;
+	vpcie12v-supply = <&dc_12v>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-puma.dtsi`

**Changed lines:**
```diff
+	vcca_0v9: vcca-0v9-regulator {
+		compatible = "regulator-fixed";
+		regulator-name = "vcca_0v9";
+		regulator-always-on;
+		regulator-boot-on;
+		regulator-min-microvolt = <900000>;
+		regulator-max-microvolt = <900000>;
+		vin-supply = <&vcc_1v8>;
+	};
+
+	vcca_1v8: vcca-1v8-regulator {
+		compatible = "regulator-fixed";
+		regulator-name = "vcca_1v8";
+		regulator-always-on;
+		regulator-boot-on;
+		regulator-min-microvolt = <1800000>;
+		regulator-max-microvolt = <1800000>;
+		vin-supply = <&vcc3v3_sys>;
+	};
+
+&pcie0 {
+	/* PCIe PHY supplies */
+	vpcie0v9-supply = <&vcca_0v9>;
+	vpcie1v8-supply = <&vcca_1v8>;
+};
+
```

### File: `arch/arm64/boot/dts/rockchip/rk3588-coolpi-cm5.dtsi`

**Changed lines:**
```diff
-	es8316: audio-codec@11 {
+	es8316: audio-codec@10 {
-		reg = <0x11>;
+		reg = <0x10>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-pinebook-pro.dts`

**Changed lines:**
```diff
-	bus-scan-delay-ms = <1000>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-gru-scarlet.dtsi`

**Changed lines:**
```diff
-				mipi1_in_panel: endpoint@1 {
+				mipi1_in_panel: endpoint {
```

### File: `arch/arm64/boot/dts/mediatek/mt8183.dtsi`

**Changed lines:**
```diff
+			power-domains = <&spm MT8183_POWER_DOMAIN_MFG_ASYNC>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8192.dtsi`

**Changed lines:**
```diff
+			mediatek,gce-client-reg = <&gce SUBSYS_1400XXXX 0x1000 0x1000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8195.dtsi`

**Changed lines:**
```diff
+			mediatek,gce-client-reg = <&gce1 SUBSYS_1400XXXX 0 0x1000>;
+			mediatek,gce-client-reg = <&gce1 SUBSYS_14f0XXXX 0 0x1000>;
+			mediatek,gce-client-reg = <&gce0 SUBSYS_1c01XXXX 0xa000 0x1000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8195.dtsi`

**Changed lines:**
```diff
+			mediatek,gce-client-reg = <&gce0 SUBSYS_1c01XXXX 0x6000 0x1000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8195.dtsi`

**Changed lines:**
```diff
+			mediatek,gce-client-reg = <&gce0 SUBSYS_1c10XXXX 0x1000 0x1000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8195-cherry.dtsi`

**Changed lines:**
```diff
+&cpu0 {
+	cpu-supply = <&mt6359_vcore_buck_reg>;
+};
+
+&cpu1 {
+	cpu-supply = <&mt6359_vcore_buck_reg>;
+};
+
+&cpu2 {
+	cpu-supply = <&mt6359_vcore_buck_reg>;
+};
+
+&cpu3 {
+	cpu-supply = <&mt6359_vcore_buck_reg>;
+};
+
+&cpu4 {
+	cpu-supply = <&mt6315_6_vbuck1>;
+};
+
+&cpu5 {
+	cpu-supply = <&mt6315_6_vbuck1>;
+};
+
+&cpu6 {
+	cpu-supply = <&mt6315_6_vbuck1>;
+};
+
+&cpu7 {
+	cpu-supply = <&mt6315_6_vbuck1>;
+};
+
```

### File: `arch/arm64/boot/dts/mediatek/mt8192-asurada.dtsi`

**Changed lines:**
```diff
-				regulator-min-microvolt = <300000>;
+				regulator-min-microvolt = <400000>;
-				regulator-min-microvolt = <300000>;
+				regulator-min-microvolt = <400000>;
-				regulator-min-microvolt = <606250>;
+				regulator-min-microvolt = <400000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8195-cherry.dtsi`

**Changed lines:**
```diff
-				regulator-min-microvolt = <300000>;
+				regulator-min-microvolt = <400000>;
-				regulator-min-microvolt = <625000>;
+				regulator-min-microvolt = <400000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8183-kukui.dtsi`

**Changed lines:**
```diff
-	regulator-min-microvolt = <625000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt8186-corsola.dtsi`

**Changed lines:**
```diff
-				regulator-min-microvolt = <600000>;
+				regulator-min-microvolt = <500000>;
```

### File: `arch/arm64/boot/dts/mediatek/mt7622.dtsi`

**Changed lines:**
```diff
-	apmixedsys: apmixedsys@10209000 {
-		compatible = "mediatek,mt7622-apmixedsys",
-			     "syscon";
+	apmixedsys: clock-controller@10209000 {
+		compatible = "mediatek,mt7622-apmixedsys";
-	topckgen: topckgen@10210000 {
-		compatible = "mediatek,mt7622-topckgen",
-			     "syscon";
+	topckgen: clock-controller@10210000 {
+		compatible = "mediatek,mt7622-topckgen";
-	ssusbsys: ssusbsys@1a000000 {
-		compatible = "mediatek,mt7622-ssusbsys",
-			     "syscon";
+	ssusbsys: clock-controller@1a000000 {
+		compatible = "mediatek,mt7622-ssusbsys";
-	pciesys: pciesys@1a100800 {
-		compatible = "mediatek,mt7622-pciesys",
-			     "syscon";
+	pciesys: clock-controller@1a100800 {
+		compatible = "mediatek,mt7622-pciesys";
-	hifsys: syscon@1af00000 {
-		compatible = "mediatek,mt7622-hifsys", "syscon";
+	hifsys: clock-controller@1af00000 {
+		compatible = "mediatek,mt7622-hifsys";
+		#clock-cells = <1>;
-	ethsys: syscon@1b000000 {
+	ethsys: clock-controller@1b000000 {
```

### File: `arch/arm64/boot/dts/mediatek/mt7622.dtsi`

**Changed lines:**
```diff
-	cir: cir@10009000 {
+	cir: ir-receiver@10009000 {
```

### File: `arch/arm64/boot/dts/mediatek/mt7622.dtsi`

**Changed lines:**
```diff
-		compatible = "mediatek,mt7622-eth",
-			     "mediatek,mt2701-eth",
-			     "syscon";
+		compatible = "mediatek,mt7622-eth";
```

### File: `arch/arm64/boot/dts/mediatek/mt7622.dtsi`

**Changed lines:**
```diff
-		reset-names = "therm";
```

### File: `arch/arm64/boot/dts/mediatek/mt7986a.dtsi`

**Changed lines:**
```diff
-			 #address-cells = <1>;
-			 #size-cells = <1>;
```

### File: `arch/arm64/boot/dts/mediatek/mt7986a.dtsi`

**Changed lines:**
```diff
-			#reset-cells = <1>;
```

### File: `arch/arm64/boot/dts/mediatek/mt7986a.dtsi`

**Changed lines:**
```diff
-				 <&infracfg CLK_INFRA_ADC_26M_CK>,
-				 <&infracfg CLK_INFRA_ADC_FRC_CK>;
-			clock-names = "therm", "auxadc", "adc_32k";
+				 <&infracfg CLK_INFRA_ADC_26M_CK>;
+			clock-names = "therm", "auxadc";
```

### File: `arch/arm64/boot/dts/mediatek/mt7986a-bananapi-bpi-r3.dts`

**Changed lines:**
```diff
-		cpu-active-high {
+		map-cpu-active-high {
-		cpu-active-med {
+		map-cpu-active-med {
-		cpu-active-low {
+		map-cpu-active-low {
```

### File: `arch/arm64/boot/dts/mediatek/mt2712-evb.dts`

**Changed lines:**
```diff
-	eth_default: eth_default {
+	eth_default: eth-default-pins {
-	eth_sleep: eth_sleep {
+	eth_sleep: eth-sleep-pins {
-	usb0_id_pins_float: usb0_iddig {
+	usb0_id_pins_float: usb0-iddig-pins {
-	usb1_id_pins_float: usb1_iddig {
+	usb1_id_pins_float: usb1-iddig-pins {
```

### File: `arch/arm64/boot/dts/mediatek/mt2712e.dtsi`

**Changed lines:**
```diff
-	infracfg: syscon@10001000 {
+	infracfg: clock-controller@10001000 {
+		#reset-cells = <1>;
```

### File: `drivers/firmware/qcom/qcom_qseecom_uefisecapp.c`

**Changed lines:**
```diff
+ *
+ * Note: It looks like uefisecapp is quite picky about how the memory passed to
+ * it is structured and aligned. In particular the request/response setup used
+ * for QSEE_CMD_UEFI_GET_VARIABLE. While qcom_qseecom_app_send(), in theory,
+ * accepts separate buffers/addresses for the request and response parts, in
+ * practice, however, it seems to expect them to be both part of a larger
+ * contiguous block. We initially allocated separate buffers for the request
+ * and response but this caused the QSEE_CMD_UEFI_GET_VARIABLE command to
+ * either not write any response to the response buffer or outright crash the
+ * device. Therefore, we now allocate a single contiguous block of DMA memory
+ * for both and properly align the data using the macros below. In particular,
+ * request and response structs are aligned at 8 byte (via __reqdata_offs()),
+ * following the driver that this has been reverse-engineered from.
+#define __array_offs_aligned(type, count, align, offset)			\
+	__field_impl(sizeof(type) * (count), align, offset)
+
+#define __reqdata_offs(size, offset)						\
+	__array_offs_aligned(u8, size, 8, offset)
+
+	dma_addr_t cmd_buf_dma;
+	size_t cmd_buf_size;
+	void *cmd_buf;
+	size_t req_offs;
+	size_t rsp_offs;
-	req_data = kzalloc(req_size, GFP_KERNEL);
-	if (!req_data) {
+	cmd_buf_size = qcuefi_buf_align_fields(
+		__reqdata_offs(req_size, &req_offs)
+		__reqdata_offs(rsp_size, &rsp_offs)
+	);
+
+	cmd_buf = qseecom_dma_alloc(qcuefi->client, cmd_buf_size, &cmd_buf_dma, GFP_KERNEL);
+	if (!cmd_buf) {
-	rsp_data = kzalloc(rsp_size, GFP_KERNEL);
-	if (!rsp_data) {
-		efi_status = EFI_OUT_OF_RESOURCES;
-		goto out_free_req;
-	}
+	req_data = cmd_buf + req_offs;
+	rsp_data = cmd_buf + rsp_offs;
-	status = qcom_qseecom_app_send(qcuefi->client, req_data, req_size, rsp_data, rsp_size);
+	status = qcom_qseecom_app_send(qcuefi->client,
+				       cmd_buf_dma + req_offs, req_size,
+				       cmd_buf_dma + rsp_offs, rsp_size);
-	kfree(rsp_data);
-out_free_req:
-	kfree(req_data);
+	qseecom_dma_free(qcuefi->client, cmd_buf_size, cmd_buf, cmd_buf_dma);
+	dma_addr_t cmd_buf_dma;
+	size_t cmd_buf_size;
... (truncated)
```

### File: `drivers/firmware/qcom/qcom_scm.c`

**Changed lines:**
```diff
- * @req:      Request buffer sent to the app (must be DMA-mappable).
+ * @req:      DMA address of the request buffer sent to the app.
- * @rsp:      Response buffer, written to by the app (must be DMA-mappable).
+ * @rsp:      DMA address of the response buffer, written to by the app.
-int qcom_scm_qseecom_app_send(u32 app_id, void *req, size_t req_size, void *rsp,
-			      size_t rsp_size)
+int qcom_scm_qseecom_app_send(u32 app_id, dma_addr_t req, size_t req_size,
+			      dma_addr_t rsp, size_t rsp_size)
-	dma_addr_t req_phys;
-	dma_addr_t rsp_phys;
-	/* Map request buffer */
-	req_phys = dma_map_single(__scm->dev, req, req_size, DMA_TO_DEVICE);
-	status = dma_mapping_error(__scm->dev, req_phys);
-	if (status) {
-		dev_err(__scm->dev, "qseecom: failed to map request buffer\n");
-		return status;
-	}
-
-	/* Map response buffer */
-	rsp_phys = dma_map_single(__scm->dev, rsp, rsp_size, DMA_FROM_DEVICE);
-	status = dma_mapping_error(__scm->dev, rsp_phys);
-	if (status) {
-		dma_unmap_single(__scm->dev, req_phys, req_size, DMA_TO_DEVICE);
-		dev_err(__scm->dev, "qseecom: failed to map response buffer\n");
-		return status;
-	}
-
-	/* Set up SCM call data */
-	desc.args[1] = req_phys;
+	desc.args[1] = req;
-	desc.args[3] = rsp_phys;
+	desc.args[3] = rsp;
-	/* Perform call */
-	/* Unmap buffers */
-	dma_unmap_single(__scm->dev, rsp_phys, rsp_size, DMA_FROM_DEVICE);
-	dma_unmap_single(__scm->dev, req_phys, req_size, DMA_TO_DEVICE);
-
```

### File: `include/linux/firmware/qcom/qcom_qseecom.h`

**Changed lines:**
```diff
+#include <linux/dma-mapping.h>
+/**
+ * qseecom_scm_dev() - Get the SCM device associated with the QSEECOM client.
+ * @client: The QSEECOM client device.
+ *
+ * Returns the SCM device under which the provided QSEECOM client device
+ * operates. This function is intended to be used for DMA allocations.
+ */
+static inline struct device *qseecom_scm_dev(struct qseecom_client *client)
+{
+	return client->aux_dev.dev.parent->parent;
+}
+
+/**
+ * qseecom_dma_alloc() - Allocate DMA memory for a QSEECOM client.
+ * @client:     The QSEECOM client to allocate the memory for.
+ * @size:       The number of bytes to allocate.
+ * @dma_handle: Pointer to where the DMA address should be stored.
+ * @gfp:        Allocation flags.
+ *
+ * Wrapper function for dma_alloc_coherent(), allocating DMA memory usable for
+ * TZ/QSEECOM communication. Refer to dma_alloc_coherent() for details.
+ */
+static inline void *qseecom_dma_alloc(struct qseecom_client *client, size_t size,
+				      dma_addr_t *dma_handle, gfp_t gfp)
+{
+	return dma_alloc_coherent(qseecom_scm_dev(client), size, dma_handle, gfp);
+}
+
+/**
+ * dma_free_coherent() - Free QSEECOM DMA memory.
+ * @client:     The QSEECOM client for which the memory has been allocated.
+ * @size:       The number of bytes allocated.
+ * @cpu_addr:   Virtual memory address to free.
+ * @dma_handle: DMA memory address to free.
+ *
+ * Wrapper function for dma_free_coherent(), freeing memory previously
+ * allocated with qseecom_dma_alloc(). Refer to dma_free_coherent() for
+ * details.
+ */
+static inline void qseecom_dma_free(struct qseecom_client *client, size_t size,
+				    void *cpu_addr, dma_addr_t dma_handle)
+{
+	return dma_free_coherent(qseecom_scm_dev(client), size, cpu_addr, dma_handle);
+}
+
- * @req:      Request buffer sent to the app (must be DMA-mappable).
+ * @req:      DMA address of the request buffer sent to the app.
- * @rsp:      Response buffer, written to by the app (must be DMA-mappable).
+ * @rsp:      DMA address of the response buffer, written to by the app.
... (truncated)
```

### File: `include/linux/firmware/qcom/qcom_scm.h`

**Changed lines:**
```diff
-int qcom_scm_qseecom_app_send(u32 app_id, void *req, size_t req_size, void *rsp,
-			      size_t rsp_size);
+int qcom_scm_qseecom_app_send(u32 app_id, dma_addr_t req, size_t req_size,
+			      dma_addr_t rsp, size_t rsp_size);
-static inline int qcom_scm_qseecom_app_send(u32 app_id, void *req,
-					    size_t req_size, void *rsp,
-					    size_t rsp_size)
+static inline int qcom_scm_qseecom_app_send(u32 app_id,
+					    dma_addr_t req, size_t req_size,
+					    dma_addr_t rsp, size_t rsp_size)
```

### File: `arch/arm64/boot/dts/rockchip/rk3588-quartzpro64.dts`

**Changed lines:**
```diff
+		system-power-controller;
```

### File: `arch/arm64/boot/dts/rockchip/rk3588-orangepi-5-plus.dts`

**Changed lines:**
```diff
+		system-power-controller;
-			pins = "gpio_pwrctrl2";
+			pins = "gpio_pwrctrl1";
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-gru-scarlet.dtsi`

**Changed lines:**
```diff
-	pcie-reset-suspend = <1>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3566-lubancat-1.dts`

**Changed lines:**
```diff
-	disable-gpios = <&gpio0 RK_PA6 GPIO_ACTIVE_HIGH>;
```

### File: `arch/arm64/boot/dts/rockchip/rk3568-lubancat-2.dts`

**Changed lines:**
```diff
-	disable-gpios = <&gpio3 RK_PC2 GPIO_ACTIVE_HIGH>;
```

### File: `Documentation/devicetree/bindings/soc/rockchip/grf.yaml`

**Changed lines:**
```diff
+          type: object
```

### File: `arch/arm64/boot/dts/rockchip/rk3568-bpi-r2-pro.dts`

**Changed lines:**
```diff
+				regulator-always-on;
+				regulator-boot-on;
```

### File: `arch/arm64/boot/dts/qcom/sc7280.dtsi`

**Changed lines:**
```diff
-			interrupts-extended = <&pdc 6 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&pdc 6 IRQ_TYPE_EDGE_RISING>,
-			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_EDGE_RISING>,
```

### File: `arch/arm64/boot/dts/qcom/sc8280xp.dtsi`

**Changed lines:**
```diff
-			interrupts-extended = <&intc GIC_SPI 162 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 162 IRQ_TYPE_EDGE_RISING>,
-			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_EDGE_RISING>,
-			interrupts-extended = <&intc GIC_SPI 887 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 887 IRQ_TYPE_EDGE_RISING>,
```

### File: `arch/arm64/boot/dts/qcom/sm6350.dtsi`

**Changed lines:**
```diff
-			interrupts-extended = <&pdc 6 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&pdc 6 IRQ_TYPE_EDGE_RISING>,
-			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_EDGE_RISING>,
```

### File: `arch/arm64/boot/dts/qcom/sm6375.dtsi`

**Changed lines:**
```diff
-			interrupts-extended = <&intc GIC_SPI 282 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 282 IRQ_TYPE_EDGE_RISING>,
```

### File: `arch/arm64/boot/dts/qcom/sm8250.dtsi`

**Changed lines:**
```diff
-			interrupts-extended = <&pdc 9 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&pdc 9 IRQ_TYPE_EDGE_RISING>,
-			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&intc GIC_SPI 578 IRQ_TYPE_EDGE_RISING>,
-			interrupts-extended = <&pdc 6 IRQ_TYPE_LEVEL_HIGH>,
+			interrupts-extended = <&pdc 6 IRQ_TYPE_EDGE_RISING>,
```

### File: `arch/arm64/boot/dts/qcom/x1e80100.dtsi`

**Changed lines:**
```diff
-				compatible = "arm,idle-state";
+				compatible = "domain-idle-state";
-				compatible = "arm,idle-state";
+				compatible = "domain-idle-state";
```

### File: `arch/arm64/boot/dts/qcom/sc8280xp.dtsi`

**Changed lines:**
```diff
+			required-opps = <&rpmhpd_opp_nom>;
+			required-opps = <&rpmhpd_opp_nom>;
+			required-opps = <&rpmhpd_opp_nom>;
+			required-opps = <&rpmhpd_opp_nom>;
+			required-opps = <&rpmhpd_opp_nom>;
```

### File: `arch/arm64/boot/dts/qcom/sm8450.dtsi`

**Changed lines:**
```diff
-			/*
-			 * MSIs for BDF (1:0.0) only works with Device ID 0x5980.
-			 * Hence, the IDs are swapped.
-			 */
-			msi-map = <0x0 &gic_its 0x5981 0x1>,
-				  <0x100 &gic_its 0x5980 0x1>;
+			msi-map = <0x0 &gic_its 0x5980 0x1>,
+				  <0x100 &gic_its 0x5981 0x1>;
-			/*
-			 * MSIs for BDF (1:0.0) only works with Device ID 0x5a00.
-			 * Hence, the IDs are swapped.
-			 */
-			msi-map = <0x0 &gic_its 0x5a01 0x1>,
-				  <0x100 &gic_its 0x5a00 0x1>;
+			msi-map = <0x0 &gic_its 0x5a00 0x1>,
+				  <0x100 &gic_its 0x5a01 0x1>;
```

### File: `arch/arm64/boot/dts/qcom/sm8550.dtsi`

**Changed lines:**
```diff
-			/* Entries are reversed due to the unusual ITS DeviceID encoding */
-			msi-map = <0x0 &gic_its 0x1401 0x1>,
-				  <0x100 &gic_its 0x1400 0x1>;
+			msi-map = <0x0 &gic_its 0x1400 0x1>,
+				  <0x100 &gic_its 0x1401 0x1>;
-			/* Entries are reversed due to the unusual ITS DeviceID encoding */
-			msi-map = <0x0 &gic_its 0x1481 0x1>,
-				  <0x100 &gic_its 0x1480 0x1>;
+			msi-map = <0x0 &gic_its 0x1480 0x1>,
+				  <0x100 &gic_its 0x1481 0x1>;
```

### File: `arch/arm64/boot/dts/qcom/sm8650.dtsi`

**Changed lines:**
```diff
-			/* Entries are reversed due to the unusual ITS DeviceID encoding */
-			msi-map = <0x0 &gic_its 0x1401 0x1>,
-				  <0x100 &gic_its 0x1400 0x1>;
+			msi-map = <0x0 &gic_its 0x1400 0x1>,
+				  <0x100 &gic_its 0x1401 0x1>;
-			/* Entries are reversed due to the unusual ITS DeviceID encoding */
-			msi-map = <0x0 &gic_its 0x1481 0x1>,
-				  <0x100 &gic_its 0x1480 0x1>;
+			msi-map = <0x0 &gic_its 0x1480 0x1>,
+				  <0x100 &gic_its 0x1481 0x1>;
```

### File: `arch/arm64/boot/dts/qcom/sc8180x.dtsi`

**Changed lines:**
```diff
-					      <&pdc 7 IRQ_TYPE_LEVEL_HIGH>,
+					      <&pdc 40 IRQ_TYPE_LEVEL_HIGH>,
```

### File: `arch/arm64/boot/dts/rockchip/rk3399-kobol-helios64.dts`

**Changed lines:**
```diff
-					compatible = "usbbda,8156.config1.0";
+					compatible = "usbifbda,8156.config1.0";
```

### File: `arch/arm/boot/dts/microchip/at91-sama7g5ek.dts`

**Changed lines:**
```diff
-						regulator-suspend-voltage = <1150000>;
+						regulator-suspend-microvolt = <1150000>;
-						regulator-suspend-voltage = <1050000>;
+						regulator-suspend-microvolt = <1050000>;
-						regulator-suspend-voltage = <1800000>;
+						regulator-suspend-microvolt = <1800000>;
-						regulator-suspend-voltage = <1800000>;
+						regulator-suspend-microvolt = <1800000>;
```

### File: `arch/arm/boot/dts/microchip/at91-sama7g54_curiosity.dts`

**Changed lines:**
```diff
-						regulator-suspend-voltage = <1150000>;
+						regulator-suspend-microvolt = <1150000>;
-						regulator-suspend-voltage = <1050000>;
+						regulator-suspend-microvolt = <1050000>;
-						regulator-suspend-voltage = <1800000>;
+						regulator-suspend-microvolt = <1800000>;
-						regulator-suspend-voltage = <3300000>;
+						regulator-suspend-microvolt = <3300000>;
```

### File: `arch/arm64/boot/dts/freescale/imx8mp.dtsi`

**Changed lines:**
```diff
-				assigned-clocks = <&clk IMX8MP_CLK_MEDIA_CAM1_PIX>,
+				assigned-clocks = <&clk IMX8MP_CLK_MEDIA_CAM2_PIX>,
```

### File: `drivers/soc/mediatek/mtk-svs.c`

**Changed lines:**
```diff
+	char tz_name_buf[20];
-			svsb->tzd = thermal_zone_get_zone_by_name(bdata->tzone_name);
+			snprintf(tz_name_buf, ARRAY_SIZE(tz_name_buf),
+				 "%s-thermal", bdata->tzone_name);
+			svsb->tzd = thermal_zone_get_zone_by_name(tz_name_buf);
-					bdata->tzone_name);
+					tz_name_buf);
```

### File: `drivers/soc/mediatek/Kconfig`

**Changed lines:**
```diff
+	select SOC_BUS
```

### File: `arch/arm/boot/dts/nxp/imx/imx6ull-tarragon-common.dtsi`

**Changed lines:**
```diff
+	over-current-active-low;
```
