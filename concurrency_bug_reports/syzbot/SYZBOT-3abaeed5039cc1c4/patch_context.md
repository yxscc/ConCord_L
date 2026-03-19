# Patch Context: SYZBOT-3abaeed5039cc1c4

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ab57716449b3438c0136f6f412a2e59e0cf037a9

### Commit Message
```
[PATCH] Add linux-next specific files for 20231102

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   371 ++
 Next/Trees        |   373 ++
 Next/merge.log    | 15385 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 16130 insertions(+)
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
+origin		ca995ce438cc641c47d4b8e4abeb1878a3d07c5f
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	61d400771a4613be23e0946bb64ada660ac6d64a
+kbuild-current	8a749fd1a8720d4619c91c8b6e7528c0a355c0aa
+arc-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+arm-current	2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+arm64-fixes	4785aa8028536c2be656d22c74ec1995b97056f3
+arm-soc-fixes	736a4aad8a9fdcf577ffa33b33df240c67557af8
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	03191fb3db3d2585725bcffe0356d12fcfd27c4c
+powerpc-fixes	47b8def9358c5eb888e78b24b7e5b7f2e2e97b8e
+s390-fixes	c1ae1c59c8c6e0b66a718308c623e0cb394dab6b
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		55c900477f5b3897d9038446f72a281cae0efd86
+bpf		c17cda15cc86e65e9725641daddcd7a63cc9ad01
+ipsec		de5724ca38fd5e442bae9c1fab31942b6544012d
+netfilter	53798666648af3aa0dd512c2380576627237a800
+ipvs		a63b6622120cd03a304796dbccb80655b3a21798
+wireless	55c900477f5b3897d9038446f72a281cae0efd86
+wpan		2d1c882d4434a27a026b98b602f232c7919849c5
+rdma-fixes	94f6f0550c625fab1f373bb86a6669b45e9748b3
+sound-current	dc6e08b1a2ae262c23e14f5c259b4ca63a554e4f
+sound-asoc-fixes	ed2232d49187cebc007ecf4e6374069b11ab3219
+regmap-fixes	0ec7731655de196bc1e4af99e495b38778109d22
+regulator-fixes	bc00d9f3813a40bc2d854ae0edab14c6b43a3219
+spi-fixes	c3aa5cb264a38ae9bbcce32abca4c155af0456df
+pci-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+driver-core.current	8a749fd1a8720d4619c91c8b6e7528c0a355c0aa
+tty.current	58720809f52779dc0f08e53e54b014209d13eebb
+usb.current	05d3ef8bba77c1b5f98d941d8b2d4aeab8118ef1
+usb-serial-fixes	52480e1f1a259c93d749ba3961af0bffedfe7a7a
+phy		05d3ef8bba77c1b5f98d941d8b2d4aeab8118ef1
+staging.current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+iio-fixes	bce3ab29a6c0ce0071d06d99bd8dc943cd3d1e8e
+counter-current	58720809f52779dc0f08e53e54b014209d13eebb
+char-misc.current	2af9b20dbb39f6ebf9b9b6c090271594627d818e
+soundwire-fixes	58720809f52779dc0f08e53e54b014209d13eebb
+thunderbolt-fixes	ec4405ed92036f5bb487b5c2f9a28f9e36a3e3d5
+input-current	5c15c60e7be615f05a45cd905093a54b11f461bc
+crypto-current	a312e07a65fb598ed239b940434392721385c722
+vfio-fixes	c777b11d34e0f47dbbc4b018ef65ad030f2b283a
+kselftest-fixes	cf5a103c98a6fb9ee3164334cb5502df6360749b
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	58720809f52779dc0f08e53e54b014209d13eebb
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
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 02 Nov 2023 08:14:10 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  50% (5815/11434)
+HEAD is now at 5a6a09e97199 Merge tag 'cgroup-for-6.7' of git://git.kernel.org/pub/scm/linux/kernel/git/tj/cgroup
+Merging origin/master (ca995ce438cc Merge tag 'for-linus-6.7-rc1-tag' of git://git.kernel.org/pub/scm/linux/kernel/git/xen/tip)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 5a6a09e97199..ca995ce438cc
+Fast-forward (no commit created; -m option ignored)
+ .../ABI/testing/debugfs-driver-habanalabs          |    82 +-
+ .../ABI/testing/sysfs-class-firmware-attributes    |    30 +
+ Documentation/ABI/testing/sysfs-driver-habanalabs  |    64 +-
+ Documentation/accel/qaic/qaic.rst                  |    10 +
+ .../admin-guide/laptops/thinkpad-acpi.rst          |    20 +
+ Documentation/admin-guide/perf/ampere_cspmu.rst    |    29 +
+ Documentation/admin-guide/perf/index.rst           |     1 +
+ Documentation/admin-guide/sysctl/net.rst           |     1 +
+ Documentation/arch/arm64/cpu-feature-registers.rst |     2 +
+ Documentation/arch/arm64/elf_hwcaps.rst            |     9 +
+ Documentation/arch/x86/amd_hsmp.rst                |    18 +
+ Documentation/bpf/libbpf/program_types.rst         |    10 +
+ Documentation/bpf/prog_flow_dissector.rst          |     2 +-
+ .../bpf/standardization/instruction-set.rst        |     8 +
+ Documentation/devicetree/bindings/Makefile         |     2 +-
+ .../devicetree/bindings/arm/arm,coresight-cti.yaml |    34 +-
+ Documentation/devicetree/bindings/arm/cpus.yaml    |     1 +
+ .../bindings/arm/mediatek/mediatek,mt7622-wed.yaml |     1 +
+ Documentation/devicetree/bindings/arm/psci.yaml    |     1 +
+ .../clock/amlogic,s4-peripherals-clkc.yaml         |    96 +
+ .../bindings/clock/amlogic,s4-pll-clkc.yaml        |    49 +
+ .../devicetree/bindings/clock/qcom,hfpll.txt       |     3 +
+ .../devicetree/bindings/clock/qcom,rpmhcc.yaml     |     1 +
+ .../devicetree/bindings/clock/qcom,sm4450-gcc.yaml |    55 +
+ .../bindings/clock/qcom,sm8450-camcc.yaml          |     8 +-
+ .../bindings/clock/renesas,rzg2l-cpg.yaml          |     1 +
+ .../bindings/cpufreq/cpufreq-qcom-hw.yaml          |     4 +
+ .../bindings/cpufreq/qcom-cpufreq-nvmem.yaml       |     8 +-
+ .../bindings/devfreq/event/rockchip,dfi.yaml       |    74 +
+ .../bindings/devfreq/event/rockchip-dfi.txt        |    18 -
+ .../bindings/display/bridge/analogix,anx7814.yaml  |     1 +
+ .../display/bridge/fsl,imx93-mipi-dsi.yaml         |   115 +
+ .../bindings/display/ilitek,ili9486.yaml           |     4 -
+ .../bindings/display/lvds-data-mapping.yaml        |    84 +
+ .../devicetree/bindings/display/lvds.yaml          |    77 +-
+ .../bindings/display/mediatek/mediatek,dp.yaml     |     2 +
+ .../bindings/display/mediatek/mediatek,dsi.yaml    |     1 +
+ .../bindings/display/msm/dp-controller.yaml        |     1 +
+ .../devicetree/bindings/display/msm/gmu.yaml       |    47 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20231102
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2bca25eaeba6190efbfcb38ed169bd7ee43b5aaf

### Commit Message
```
[PATCH 01/73] dt-binding: spi: npcm-pspi: Add npcm845 compatible

Add a compatible string for Nuvoton BMC NPCM845 PSPI.

Signed-off-by: Tomer Maimon <tmaimon77@gmail.com>
Link: https://lore.kernel.org/r/20220722114136.251415-2-tmaimon77@gmail.com
Signed-off-by: Mark Brown <broonie@kernel.org>
---
 Documentation/devicetree/bindings/spi/nuvoton,npcm-pspi.txt | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `Documentation/devicetree/bindings/spi/nuvoton,npcm-pspi.txt`

**Changed lines:**
```diff
- - compatible : "nuvoton,npcm750-pspi" for NPCM7XX BMC
+ - compatible : "nuvoton,npcm750-pspi" for Poleg NPCM7XX.
+				"nuvoton,npcm845-pspi" for Arbel NPCM8XX.
```

### File: `drivers/spi/spi-npcm-pspi.c`

**Changed lines:**
```diff
+	{ .compatible = "nuvoton,npcm845-pspi", .data = NULL },
```

### File: `Documentation/devicetree/bindings/spi/microchip,mpfs-spi.yaml`

**Changed lines:**
```diff
-title: Microchip MPFS {Q,}SPI Controller Device Tree Bindings
+title: Microchip FPGA {Q,}SPI Controllers
+
+description:
+  SPI and QSPI controllers on Microchip PolarFire SoC and the "soft"/
+  fabric IP cores they are based on
+      - microchip,coreqspi-rtl-v2 # FPGA QSPI
```

### File: `Documentation/devicetree/bindings/spi/microchip,mpfs-spi.yaml`

**Changed lines:**
```diff
-    enum:
-      - microchip,mpfs-spi
-      - microchip,mpfs-qspi
-      - microchip,coreqspi-rtl-v2 # FPGA QSPI
+    oneOf:
+      - items:
+          - const: microchip,mpfs-qspi
+          - const: microchip,coreqspi-rtl-v2
+      - const: microchip,coreqspi-rtl-v2 #FPGA QSPI
+      - const: microchip,mpfs-spi
```

### File: `drivers/spi/Kconfig`

**Changed lines:**
```diff
+config SPI_MICROCHIP_CORE_QSPI
+	tristate "Microchip FPGA QSPI controllers"
+	depends on SPI_MASTER
+	help
+	  This enables the QSPI driver for Microchip FPGA QSPI controllers.
+	  Say Y or M here if you want to use the QSPI controllers on
+	  PolarFire SoC.
+	  If built as a module, it will be called spi-microchip-core-qspi.
+
```

### File: `drivers/spi/Makefile`

**Changed lines:**
```diff
+obj-$(CONFIG_SPI_MICROCHIP_CORE_QSPI)	+= spi-microchip-core-qspi.o
```

### File: `drivers/spi/spi-microchip-core-qspi.c`

**Changed lines:**
```diff
+// SPDX-License-Identifier: (GPL-2.0)
+/*
+ * Microchip coreQSPI QSPI controller driver
+ *
+ * Copyright (C) 2018-2022 Microchip Technology Inc. and its subsidiaries
+ *
+ * Author: Naga Sureshkumar Relli <nagasuresh.relli@microchip.com>
+ *
+ */
+
+#include <linux/clk.h>
+#include <linux/err.h>
+#include <linux/init.h>
+#include <linux/interrupt.h>
+#include <linux/io.h>
+#include <linux/iopoll.h>
+#include <linux/module.h>
+#include <linux/of.h>
+#include <linux/of_irq.h>
+#include <linux/platform_device.h>
+#include <linux/spi/spi.h>
+#include <linux/spi/spi-mem.h>
+
+/*
+ * QSPI Control register mask defines
+ */
+#define CONTROL_ENABLE		BIT(0)
+#define CONTROL_MASTER		BIT(1)
+#define CONTROL_XIP		BIT(2)
+#define CONTROL_XIPADDR		BIT(3)
+#define CONTROL_CLKIDLE		BIT(10)
+#define CONTROL_SAMPLE_MASK	GENMASK(12, 11)
+#define CONTROL_MODE0		BIT(13)
+#define CONTROL_MODE12_MASK	GENMASK(15, 14)
+#define CONTROL_MODE12_EX_RO	BIT(14)
+#define CONTROL_MODE12_EX_RW	BIT(15)
+#define CONTROL_MODE12_FULL	GENMASK(15, 14)
+#define CONTROL_FLAGSX4		BIT(16)
+#define CONTROL_CLKRATE_MASK	GENMASK(27, 24)
+#define CONTROL_CLKRATE_SHIFT	24
+
+/*
+ * QSPI Frames register mask defines
+ */
+#define FRAMES_TOTALBYTES_MASK	GENMASK(15, 0)
+#define FRAMES_CMDBYTES_MASK	GENMASK(24, 16)
+#define FRAMES_CMDBYTES_SHIFT	16
+#define FRAMES_SHIFT		25
+#define FRAMES_IDLE_MASK	GENMASK(29, 26)
+#define FRAMES_IDLE_SHIFT	26
... (truncated)
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+F:	drivers/spi/spi-microchip-core-qspi.c
```

### File: `Documentation/devicetree/bindings/spi/nvidia,tegra210-quad-peripheral-props.yaml`

**Changed lines:**
```diff
-unevaluatedProperties: true
-
+additionalProperties: true
```

### File: `Documentation/devicetree/bindings/spi/spi-fsl-lpspi.yaml`

**Changed lines:**
```diff
-          - const: fsl,imx8ulp-spi
+          - enum:
+              - fsl,imx8ulp-spi
+              - fsl,imx93-spi
```

### File: `Documentation/devicetree/bindings/spi/spi-fsl-lpspi.yaml`

**Changed lines:**
```diff
+  dmas:
+    items:
+      - description: TX DMA Channel
+      - description: RX DMA Channel
+
+  dma-names:
+    items:
+      - const: tx
+      - const: rx
+
```

### File: `drivers/spi/spi-s3c64xx.c`

**Changed lines:**
```diff
-		sdd->rx_dma.ch = 0;
-		sdd->tx_dma.ch = 0;
+		sdd->rx_dma.ch = NULL;
+		sdd->tx_dma.ch = NULL;
```

### File: `drivers/spi/spi-microchip-core.c`

**Changed lines:**
```diff
-				     "could not request irq: %d\n", ret);
+				     "could not request irq\n");
-				     "could not get clk: %d\n", ret);
+				     "could not get clk\n");
```

### File: `drivers/spi/spi-fsl-lpspi.c`

**Changed lines:**
```diff
-		dev_err_probe(&pdev->dev, ret, "spi_register_controller error: %i\n", ret);
+		dev_err_probe(&pdev->dev, ret, "spi_register_controller error\n");
```

### File: `Documentation/devicetree/bindings/display/panel/kingdisplay,kd035g6-54nt.yaml`

**Changed lines:**
```diff
+  spi-3wire: true
+
```

### File: `Documentation/devicetree/bindings/display/panel/leadtek,ltk035c5444t.yaml`

**Changed lines:**
```diff
+  spi-3wire: true
+
```

### File: `Documentation/devicetree/bindings/display/panel/samsung,s6e63m0.yaml`

**Changed lines:**
```diff
+  spi-3wire: true
+  spi-cpha: true
+  spi-cpol: true
+
```

### File: `Documentation/devicetree/bindings/spi/spi-controller.yaml`

**Changed lines:**
```diff
+      spi-3wire:
+        $ref: /schemas/types.yaml#/definitions/flag
+        description:
+          The device requires 3-wire mode.
+
```

### File: `Documentation/devicetree/bindings/spi/spi-peripheral-props.yaml`

**Changed lines:**
```diff
-  spi-3wire:
-    $ref: /schemas/types.yaml#/definitions/flag
-    description:
-      The device requires 3-wire mode.
-
```

### File: `drivers/spi/spi-amd.c`

**Changed lines:**
```diff
-/* M_CMD OP codes for SPI */
-#define AMD_SPI_XFER_TX		1
-#define AMD_SPI_XFER_RX		2
-
-	u8 cmd_opcode;
+	u8 cmd_opcode = 0, fifo_pos = AMD_SPI_FIFO_BASE;
-	u32 m_cmd = 0;
-		if (xfer->rx_buf)
-			m_cmd = AMD_SPI_XFER_RX;
-		if (xfer->tx_buf)
-			m_cmd = AMD_SPI_XFER_TX;
-
-		if (m_cmd & AMD_SPI_XFER_TX) {
+		if (xfer->tx_buf) {
-			tx_len = xfer->len - 1;
-			cmd_opcode = *(u8 *)xfer->tx_buf;
-			buf++;
-			amd_spi_set_opcode(amd_spi, cmd_opcode);
+			if (!tx_len) {
+				cmd_opcode = *(u8 *)xfer->tx_buf;
+				buf++;
+				xfer->len--;
+			}
+			tx_len += xfer->len;
-			for (i = 0; i < tx_len; i++) {
-				iowrite8(buf[i], ((u8 __iomem *)amd_spi->io_remap_addr +
-					 AMD_SPI_FIFO_BASE + i));
-			}
+			for (i = 0; i < xfer->len; i++)
+				amd_spi_writereg8(amd_spi, fifo_pos + i, buf[i]);
-			amd_spi_set_tx_count(amd_spi, tx_len);
-			amd_spi_clear_fifo_ptr(amd_spi);
-			/* Execute command */
-			amd_spi_execute_opcode(amd_spi);
-		}
-		if (m_cmd & AMD_SPI_XFER_RX) {
-			/*
-			 * Store no. of bytes to be received from
-			 * FIFO
-			 */
-			rx_len = xfer->len;
-			buf = (u8 *)xfer->rx_buf;
-			amd_spi_set_rx_count(amd_spi, rx_len);
-			amd_spi_clear_fifo_ptr(amd_spi);
-			/* Execute command */
-			amd_spi_execute_opcode(amd_spi);
-			amd_spi_busy_wait(amd_spi);
-			/* Read data from FIFO to receive buffer  */
-			for (i = 0; i < rx_len; i++)
-				buf[i] = amd_spi_readreg8(amd_spi, AMD_SPI_FIFO_BASE + tx_len + i);
... (truncated)
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
-	strlcpy(proxy->modalias, chip->modalias, sizeof(proxy->modalias));
+	strscpy(proxy->modalias, chip->modalias, sizeof(proxy->modalias));
-	strlcpy(ancillary->modalias, "dummy", sizeof(ancillary->modalias));
+	strscpy(ancillary->modalias, "dummy", sizeof(ancillary->modalias));
-		strlcpy(spi->modalias, name, sizeof(spi->modalias));
+		strscpy(spi->modalias, name, sizeof(spi->modalias));
```

### File: `drivers/spi/spi-intel.c`

**Changed lines:**
```diff
+/* Flash descriptor fields */
+#define FLVALSIG_MAGIC			0x0ff0a55a
+#define FLMAP0_NC_MASK			GENMASK(9, 8)
+#define FLMAP0_NC_SHIFT			8
+#define FLMAP0_FCBA_MASK		GENMASK(7, 0)
+
+#define FLCOMP_C0DEN_MASK		GENMASK(3, 0)
+#define FLCOMP_C0DEN_512K		0x00
+#define FLCOMP_C0DEN_1M			0x01
+#define FLCOMP_C0DEN_2M			0x02
+#define FLCOMP_C0DEN_4M			0x03
+#define FLCOMP_C0DEN_8M			0x04
+#define FLCOMP_C0DEN_16M		0x05
+#define FLCOMP_C0DEN_32M		0x06
+#define FLCOMP_C0DEN_64M		0x07
+
+ * @chip0_size: Size of the first flash chip in bytes
+	size_t chip0_size;
+		       const struct spi_mem *mem,
-static int intel_spi_read_reg(struct intel_spi *ispi,
+static u32 intel_spi_chip_addr(const struct intel_spi *ispi,
+			       const struct spi_mem *mem)
+{
+	/* Pick up the correct start address */
+	if (!mem)
+		return 0;
+	return mem->spi->chip_select == 1 ? ispi->chip0_size : 0;
+}
+
+static int intel_spi_read_reg(struct intel_spi *ispi, const struct spi_mem *mem,
-	/* Address of the first chip */
-	writel(0, ispi->base + FADDR);
+	writel(intel_spi_chip_addr(ispi, mem), ispi->base + FADDR);
-static int intel_spi_write_reg(struct intel_spi *ispi,
+static int intel_spi_write_reg(struct intel_spi *ispi, const struct spi_mem *mem,
-	writel(0, ispi->base + FADDR);
+	writel(intel_spi_chip_addr(ispi, mem), ispi->base + FADDR);
-static int intel_spi_read(struct intel_spi *ispi,
+static int intel_spi_read(struct intel_spi *ispi, const struct spi_mem *mem,
-	void *read_buf = op->data.buf.in;
+	u32 addr = intel_spi_chip_addr(ispi, mem) + op->addr.val;
-	u32 addr = op->addr.val;
+	void *read_buf = op->data.buf.in;
-static int intel_spi_write(struct intel_spi *ispi,
+static int intel_spi_write(struct intel_spi *ispi, const struct spi_mem *mem,
+	u32 addr = intel_spi_chip_addr(ispi, mem) + op->addr.val;
-	u32 addr = op->addr.val;
-static int intel_spi_erase(struct intel_spi *ispi,
+static int intel_spi_erase(struct intel_spi *ispi, const struct spi_mem *mem,
+	u32 addr = intel_spi_chip_addr(ispi, mem) + op->addr.val;
... (truncated)
```

### File: `drivers/spi/spi-intel.c`

**Changed lines:**
```diff
+		erase_64k = true;
```

### File: `drivers/spi/spi-stm32-qspi.c`

**Changed lines:**
```diff
+#include <linux/of_gpio.h>
-static int stm32_qspi_send(struct spi_mem *mem, const struct spi_mem_op *op)
+static int stm32_qspi_send(struct spi_device *spi, const struct spi_mem_op *op)
-	struct stm32_qspi *qspi = spi_controller_get_devdata(mem->spi->master);
-	struct stm32_qspi_flash *flash = &qspi->flash[mem->spi->chip_select];
+	struct stm32_qspi *qspi = spi_controller_get_devdata(spi->master);
+	struct stm32_qspi_flash *flash = &qspi->flash[spi->chip_select];
-	ret = stm32_qspi_send(mem, op);
+	ret = stm32_qspi_send(mem->spi, op);
-	ret = stm32_qspi_send(mem, op);
+	ret = stm32_qspi_send(mem->spi, op);
-	ret = stm32_qspi_send(desc->mem, &op);
+	ret = stm32_qspi_send(desc->mem->spi, &op);
+static int stm32_qspi_transfer_one_message(struct spi_controller *ctrl,
+					   struct spi_message *msg)
+{
+	struct stm32_qspi *qspi = spi_controller_get_devdata(ctrl);
+	struct spi_transfer *transfer;
+	struct spi_device *spi = msg->spi;
+	struct spi_mem_op op;
+	int ret;
+
+	if (!spi->cs_gpiod)
+		return -EOPNOTSUPP;
+
+	mutex_lock(&qspi->lock);
+
+	gpiod_set_value_cansleep(spi->cs_gpiod, true);
+
+	list_for_each_entry(transfer, &msg->transfers, transfer_list) {
+		u8 dummy_bytes = 0;
+
+		memset(&op, 0, sizeof(op));
+
+		dev_dbg(qspi->dev, "tx_buf:%p tx_nbits:%d rx_buf:%p rx_nbits:%d len:%d dummy_data:%d\n",
+			transfer->tx_buf, transfer->tx_nbits,
+			transfer->rx_buf, transfer->rx_nbits,
+			transfer->len, transfer->dummy_data);
+
+		/*
+		 * QSPI hardware supports dummy bytes transfer.
+		 * If current transfer is dummy byte, merge it with the next
+		 * transfer in order to take into account QSPI block constraint
+		 */
+		if (transfer->dummy_data) {
+			op.dummy.buswidth = transfer->tx_nbits;
+			op.dummy.nbytes = transfer->len;
+			dummy_bytes = transfer->len;
+
+			/* if happens, means that message is not correctly built */
... (truncated)
```

### File: `Documentation/devicetree/bindings/spi/snps,dw-apb-ssi.yaml`

**Changed lines:**
```diff
-    $ref: /schemas/types.yaml#/definitions/uint32
```

### File: `drivers/spi/spi-dw-core.c`

**Changed lines:**
```diff
-		dev_err(&master->dev, "problem registering spi master\n");
+		dev_err_probe(dev, ret, "problem registering spi master\n");
```

### File: `drivers/spi/spi-pxa2xx.c`

**Changed lines:**
```diff
-	int status;
-	status = clk_prepare_enable(drv_data->ssp->clk);
-	return status;
+	return clk_prepare_enable(drv_data->ssp->clk);
```

### File: `drivers/spi/spi-amd.c`

**Changed lines:**
```diff
+#define AMD_SPI_ENA_REG		0x20
+#define AMD_SPI_ALT_SPD_SHIFT	20
+#define AMD_SPI_ALT_SPD_MASK	GENMASK(23, AMD_SPI_ALT_SPD_SHIFT)
+#define AMD_SPI_SPI100_SHIFT	0
+#define AMD_SPI_SPI100_MASK	GENMASK(AMD_SPI_SPI100_SHIFT, AMD_SPI_SPI100_SHIFT)
+#define AMD_SPI_SPEED_REG	0x6C
+#define AMD_SPI_SPD7_SHIFT	8
+#define AMD_SPI_SPD7_MASK	GENMASK(13, AMD_SPI_SPD7_SHIFT)
+
+#define AMD_SPI_MAX_HZ		100000000
+#define AMD_SPI_MIN_HZ		800000
+
+enum amd_spi_speed {
+	F_66_66MHz,
+	F_33_33MHz,
+	F_22_22MHz,
+	F_16_66MHz,
+	F_100MHz,
+	F_800KHz,
+	SPI_SPD7,
+	F_50MHz = 0x4,
+	F_4MHz = 0x32,
+	F_3_17MHz = 0x3F
+};
+
+/**
+ * struct amd_spi_freq - Matches device speed with values to write in regs
+ * @speed_hz: Device frequency
+ * @enable_val: Value to be written to "enable register"
+ * @spd7_val: Some frequencies requires to have a value written at SPISPEED register
+ */
+struct amd_spi_freq {
+	u32 speed_hz;
+	u32 enable_val;
+	u32 spd7_val;
+};
+
+ * @speed_hz:		Device frequency
+	unsigned int speed_hz;
+static const struct amd_spi_freq amd_spi_freq[] = {
+	{ AMD_SPI_MAX_HZ,   F_100MHz,         0},
+	{       66660000, F_66_66MHz,         0},
+	{       50000000,   SPI_SPD7,   F_50MHz},
+	{       33330000, F_33_33MHz,         0},
+	{       22220000, F_22_22MHz,         0},
+	{       16660000, F_16_66MHz,         0},
+	{        4000000,   SPI_SPD7,    F_4MHz},
+	{        3170000,   SPI_SPD7, F_3_17MHz},
+	{ AMD_SPI_MIN_HZ,   F_800KHz,         0},
+};
... (truncated)
```

### File: `drivers/spi/spi-stm32-qspi.c`

**Changed lines:**
```diff
-	int ret;
+	int ret = 0;
-			if (list_is_last(&transfer->transfer_list, &msg->transfers))
+			if (list_is_last(&transfer->transfer_list, &msg->transfers)) {
+				ret = -EINVAL;
+			}
```

### File: `Documentation/devicetree/bindings/spi/renesas,sh-msiof.yaml`

**Changed lines:**
```diff
+      - items:
+          - enum:
+              - renesas,msiof-r8a779f0      # R-Car S4-8
+          - const: renesas,rcar-gen4-msiof  # generic R-Car Gen4
+                                            # compatible device
```

### File: `drivers/spi/spi-sh-msiof.c`

**Changed lines:**
```diff
+	{ .compatible = "renesas,rcar-gen4-msiof", .data = &rcar_gen3_data },
```

### File: `Documentation/devicetree/bindings/spi/renesas,sh-msiof.yaml`

**Changed lines:**
```diff
-              - renesas,msiof-r8a779a0      # R-Car V3U
+              - renesas,msiof-r8a779a0      # R-Car V3U
```

### File: `drivers/spi/spi-stm32-qspi.c`

**Changed lines:**
```diff
+	ret = pm_runtime_resume_and_get(qspi->dev);
+	if (ret < 0)
+		return ret;
+
+	pm_runtime_mark_last_busy(qspi->dev);
+	pm_runtime_put_autosuspend(qspi->dev);
+
-	ctrl->auto_runtime_pm = true;
```

### File: `drivers/spi/spi-mt7621.c`

**Changed lines:**
```diff
-	if (IS_ERR(clk)) {
-		dev_err(&pdev->dev, "unable to get SYS clock, err=%d\n",
-			status);
-		return PTR_ERR(clk);
-	}
+	if (IS_ERR(clk))
+		return dev_err_probe(&pdev->dev, PTR_ERR(clk),
+				     "unable to get SYS clock\n");
```

### File: `drivers/spi/spi-mt7621.c`

**Changed lines:**
```diff
-	int status = 0;
-	clk = devm_clk_get(&pdev->dev, NULL);
+	clk = devm_clk_get_enabled(&pdev->dev, NULL);
-	status = clk_prepare_enable(clk);
-	if (status)
-		return status;
-
-		clk_disable_unprepare(clk);
-		clk_disable_unprepare(clk);
-	if (ret)
-		clk_disable_unprepare(clk);
-	struct mt7621_spi *rs;
-	rs = spi_controller_get_devdata(master);
-	clk_disable_unprepare(rs->clk);
```

### File: `drivers/spi/spi-mt7621.c`

**Changed lines:**
```diff
-	ret = spi_register_controller(master);
-
-	return ret;
-}
-
-static int mt7621_spi_remove(struct platform_device *pdev)
-{
-	struct spi_controller *master;
-
-	master = dev_get_drvdata(&pdev->dev);
-
-	spi_unregister_controller(master);
-
-	return 0;
+	return devm_spi_register_controller(&pdev->dev, master);
-	.remove = mt7621_spi_remove,
```

### File: `drivers/spi/spi-mt7621.c`

**Changed lines:**
```diff
-	struct clk		*clk;
-	rs->clk = clk;
-	rs->sys_freq = clk_get_rate(rs->clk);
+	rs->sys_freq = clk_get_rate(clk);
```

### File: `Documentation/devicetree/bindings/spi/renesas,sh-msiof.yaml`

**Changed lines:**
```diff
+  power-domains:
+    maxItems: 1
+
+  resets:
+    maxItems: 1
+
```

### File: `drivers/spi/spi-amd.c`

**Changed lines:**
```diff
-	if (speed_hz == amd_spi->speed_hz)
-		return 0;
-
-	if (speed_hz == amd_spi_freq[i].speed_hz)
+	if (amd_spi->speed_hz == amd_spi_freq[i].speed_hz)
```

### File: `Documentation/devicetree/bindings/spi/spi-rockchip.yaml`

**Changed lines:**
```diff
+              - rockchip,rk3588-spi
```

### File: `drivers/spi/spi-stm32-qspi.c`

**Changed lines:**
```diff
-	    of_gpio_named_count(qspi->dev->of_node, "cs-gpios") == -ENOENT)) {
+	    gpiod_count(qspi->dev, "cs") == -ENOENT)) {
-	    of_gpio_named_count(qspi->dev->of_node, "cs-gpios")) {
+	    gpiod_count(qspi->dev, "cs")) {
```

### File: `drivers/spi/spi-stm32-qspi.c`

**Changed lines:**
```diff
-	if (((spi->mode & (SPI_TX_OCTAL | SPI_RX_OCTAL)) == (SPI_TX_OCTAL | SPI_RX_OCTAL)) &&
-	    gpiod_count(qspi->dev, "cs")) {
+	if (mode == (SPI_TX_OCTAL | SPI_RX_OCTAL)) {
```

### File: `drivers/spi/spi-qup.c`

**Changed lines:**
```diff
-	if (ret)
+	if (ret) {
+		clk_disable_unprepare(controller->iclk);
+	}
-		return ret;
+		goto disable_clk;
+
+	ret = spi_master_resume(master);
+	if (ret)
+		goto disable_clk;
-	return spi_master_resume(master);
+	return 0;
+
+disable_clk:
+	clk_disable_unprepare(controller->cclk);
+	clk_disable_unprepare(controller->iclk);
+	return ret;
```

### File: `drivers/spi/spi-qup.c`

**Changed lines:**
```diff
-	if (ret)
+	if (ret) {
+		clk_disable_unprepare(controller->iclk);
+	}
```

### File: `drivers/spi/spi-nxp-fspi.c`

**Changed lines:**
```diff
-	if (is_acpi_node(f->dev->fwnode))
+	if (is_acpi_node(dev_fwnode(f->dev)))
-	if (is_acpi_node(f->dev->fwnode))
+	if (is_acpi_node(dev_fwnode(f->dev)))
-	if (is_acpi_node(f->dev->fwnode))
+	if (is_acpi_node(dev_fwnode(f->dev)))
-	if (is_acpi_node(f->dev->fwnode))
+	if (is_acpi_node(dev_fwnode(f->dev)))
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
-	spi_set_cs(msg->spi, true, false);
+	xfer = list_first_entry(&msg->transfers, struct spi_transfer, transfer_list);
+	spi_set_cs(msg->spi, !xfer->cs_off, false);
-				spi_set_cs(msg->spi, false, false);
+				if (!xfer->cs_off)
+					spi_set_cs(msg->spi, false, false);
-				spi_set_cs(msg->spi, true, false);
+				if (!list_next_entry(xfer, transfer_list)->cs_off)
+					spi_set_cs(msg->spi, true, false);
+		} else if (!list_is_last(&xfer->transfer_list, &msg->transfers) &&
+			   xfer->cs_off != list_next_entry(xfer, transfer_list)->cs_off) {
+			spi_set_cs(msg->spi, xfer->cs_off, false);
```

### File: `include/linux/spi/spi.h`

**Changed lines:**
```diff
+ * @cs_off: performs the transfer with chipselect off.
+	unsigned	cs_off:1;
```

### File: `drivers/spi/spi-fsl-lpspi.c`

**Changed lines:**
```diff
-	int ret;
-
-	ret = pm_runtime_force_suspend(dev);
-	return ret;
+	return pm_runtime_force_suspend(dev);
```

### File: `drivers/spi/spi-meson-spicc.c`

**Changed lines:**
```diff
-	if (!spicc->master->cur_msg || !spicc->master->busy)
+	if (!spicc->master->cur_msg)
-	if (!spicc->master->cur_msg || !spicc->master->busy)
+	if (!spicc->master->cur_msg)
-	if (!spicc->master->cur_msg || !spicc->master->busy)
+	if (!spicc->master->cur_msg)
```

### File: `include/linux/spi/spi.h`

**Changed lines:**
```diff
- * @cs_change: affects chipselect after this transfer completes
+ * @cs_change: affects chipselect after this transfer completes
+	unsigned	cs_off:1;
-	unsigned	cs_off:1;
```

### File: `Documentation/devicetree/bindings/spi/spi-rockchip.yaml`

**Changed lines:**
```diff
+              - rockchip,rk3128-spi
```

### File: `Documentation/devicetree/bindings/spi/spi-rockchip.yaml`

**Changed lines:**
```diff
+  power-domains:
+    maxItems: 1
+
```

### File: `drivers/spi/spi-fsl-spi.c`

**Changed lines:**
```diff
-static void fsl_spi_chipselect(struct spi_device *spi, int value)
-{
-	struct mpc8xxx_spi *mpc8xxx_spi = spi_master_get_devdata(spi->master);
-	struct fsl_spi_platform_data *pdata;
-	struct spi_mpc8xxx_cs	*cs = spi->controller_state;
-
-	pdata = spi->dev.parent->parent->platform_data;
-
-	if (value == BITBANG_CS_INACTIVE) {
-		if (pdata->cs_control)
-			pdata->cs_control(spi, false);
-	}
-
-	if (value == BITBANG_CS_ACTIVE) {
-		mpc8xxx_spi->rx_shift = cs->rx_shift;
-		mpc8xxx_spi->tx_shift = cs->tx_shift;
-		mpc8xxx_spi->get_rx = cs->get_rx;
-		mpc8xxx_spi->get_tx = cs->get_tx;
-
-		fsl_spi_change_mode(spi);
-
-		if (pdata->cs_control)
-			pdata->cs_control(spi, true);
-	}
-}
-
-static int fsl_spi_do_one_msg(struct spi_master *master,
-			      struct spi_message *m)
+static int fsl_spi_prepare_message(struct spi_controller *ctlr,
+				   struct spi_message *m)
-	struct mpc8xxx_spi *mpc8xxx_spi = spi_master_get_devdata(master);
-	struct spi_device *spi = m->spi;
-	struct spi_transfer *t, *first;
-	unsigned int cs_change;
-	const int nsecs = 50;
-	int status, last_bpw;
+	struct mpc8xxx_spi *mpc8xxx_spi = spi_controller_get_devdata(ctlr);
+	struct spi_transfer *t;
+	return 0;
+}
-	/* Don't allow changes if CS is active */
-	cs_change = 1;
-	list_for_each_entry(t, &m->transfers, transfer_list) {
-		if (cs_change)
-			first = t;
-		cs_change = t->cs_change;
-		if (first->speed_hz != t->speed_hz) {
-			dev_err(&spi->dev,
-				"speed_hz cannot change while CS is active\n");
-			return -EINVAL;
... (truncated)
```

### File: `drivers/spi/spi-mpc52xx.c`

**Changed lines:**
```diff
+#include <linux/gpio/consumer.h>
-	ms->gpio_cs_count = of_gpio_count(op->dev.of_node);
+	ms->gpio_cs_count = gpiod_count(&op->dev, NULL);
```

### File: `drivers/spi/spi-omap2-mcspi.c`

**Changed lines:**
```diff
-	if (status == -EPROBE_DEFER)
-		goto free_master;
-	if (status < 0) {
-		dev_err(&pdev->dev, "no irq resource found\n");
+	if (status) {
+		dev_err_probe(&pdev->dev, status, "no irq resource found\n");
```

### File: `drivers/spi/spi-loopback-test.c`

**Changed lines:**
```diff
+	{
+		.description	= "three tx+rx transfers with overlapping cache lines",
+		.fill_option	= FILL_COUNT_8,
+		/*
+		 * This should be large enough for the controller driver to
+		 * choose to transfer it with DMA.
+		 */
+		.iterate_len    = { 512, -1 },
+		.iterate_transfer_mask = BIT(1),
+		.transfer_count = 3,
+		.transfers		= {
+			{
+				.len = 1,
+				.tx_buf = TX(0),
+				.rx_buf = RX(0),
+			},
+			{
+				.tx_buf = TX(1),
+				.rx_buf = RX(1),
+			},
+			{
+				.len = 1,
+				.tx_buf = TX(513),
+				.rx_buf = RX(513),
+			},
+		},
+	},
```

### File: `drivers/spi/spi-omap2-mcspi.c`

**Changed lines:**
```diff
-	if (status) {
+	if (status < 0) {
```

### File: `drivers/spi/spi-meson-spicc.c`

**Changed lines:**
```diff
-const struct clk_ops meson_spicc_pow2_clk_ops = {
+static const struct clk_ops meson_spicc_pow2_clk_ops = {
```

### File: `drivers/spi/spi-xtensa-xtfpga.c`

**Changed lines:**
```diff
-	master = spi_alloc_master(&pdev->dev, sizeof(struct xtfpga_spi));
+	master = devm_spi_alloc_master(&pdev->dev, sizeof(struct xtfpga_spi));
-	if (IS_ERR(xspi->regs)) {
-		ret = PTR_ERR(xspi->regs);
-		goto err;
-	}
+	if (IS_ERR(xspi->regs))
+		return PTR_ERR(xspi->regs);
-		ret = -EBUSY;
-		goto err;
+		return -EBUSY;
-		goto err;
+		return ret;
-err:
-	spi_master_put(master);
-	return ret;
```

### File: `drivers/spi/spi-cadence-xspi.c`

**Changed lines:**
```diff
-	if (IS_ERR(cdns_xspi->sdmabase)) {
-		dev_err(dev, "Failed to remap SDMA address\n");
+	if (IS_ERR(cdns_xspi->sdmabase))
-	}
```

### File: `drivers/spi/spi-mpc52xx.c`

**Changed lines:**
```diff
+#include <linux/err.h>
-#include <linux/of_gpio.h>
-	unsigned int *gpio_cs;
+	struct gpio_desc **gpio_cs;
-		gpio_set_value(ms->gpio_cs[cs], value ? 0 : 1);
-	} else
+		gpiod_set_value(ms->gpio_cs[cs], value);
+	} else {
+	}
+	struct gpio_desc *gpio_cs;
-	int gpio_cs;
-			gpio_cs = of_get_gpio(op->dev.of_node, i);
-			if (!gpio_is_valid(gpio_cs)) {
-				dev_err(&op->dev,
-					"could not parse the gpio field in oftree\n");
-				rc = -ENODEV;
-				goto err_gpio;
-			}
-
-			rc = gpio_request(gpio_cs, dev_name(&op->dev));
+			gpio_cs = gpiod_get_index(&op->dev,
+						  NULL, i, GPIOD_OUT_LOW);
+			rc = PTR_ERR_OR_ZERO(gpio_cs);
-					"can't request spi cs gpio #%d on gpio line %d\n",
-					i, gpio_cs);
+					"failed to get spi cs gpio #%d: %d\n",
+					i, rc);
-			gpio_direction_output(gpio_cs, 1);
-		gpio_free(ms->gpio_cs[i]);
+		gpiod_put(ms->gpio_cs[i]);
-		gpio_free(ms->gpio_cs[i]);
+		gpiod_put(ms->gpio_cs[i]);
```

### File: `drivers/spi/spi-aspeed-smc.c`

**Changed lines:**
```diff
-	if (IS_ERR(aspi->regs)) {
-		dev_err(dev, "missing AHB register window\n");
+	if (IS_ERR(aspi->regs))
-	}
```

### File: `drivers/spi/spi-img-spfi.c`

**Changed lines:**
```diff
-	ret = pm_runtime_get_sync(dev);
-	if (ret < 0) {
-		pm_runtime_put_noidle(dev);
+	ret = pm_runtime_resume_and_get(dev);
+	if (ret < 0)
-	}
```

### File: `drivers/spi/spi-xilinx.c`

**Changed lines:**
```diff
-	master = spi_alloc_master(&pdev->dev, sizeof(struct xilinx_spi));
+	master = devm_spi_alloc_master(&pdev->dev, sizeof(struct xilinx_spi));
-	if (IS_ERR(xspi->regs)) {
-		ret = PTR_ERR(xspi->regs);
-		goto put_master;
-	}
+	if (IS_ERR(xspi->regs))
+		return PTR_ERR(xspi->regs);
-		ret = xspi->irq;
-		goto put_master;
+		return xspi->irq;
-			goto put_master;
+			return ret;
-		goto put_master;
+		return ret;
-
-put_master:
-	spi_master_put(master);
-
-	return ret;
```

### File: `drivers/spi/spi-s3c24xx.c`

**Changed lines:**
```diff
-	master = spi_alloc_master(&pdev->dev, sizeof(struct s3c24xx_spi));
+	master = devm_spi_alloc_master(&pdev->dev, sizeof(struct s3c24xx_spi));
-		err = -ENOENT;
-		goto err_no_pdata;
+		return -ENOENT;
-	if (IS_ERR(hw->regs)) {
-		err = PTR_ERR(hw->regs);
-		goto err_no_pdata;
-	}
+	if (IS_ERR(hw->regs))
+		return PTR_ERR(hw->regs);
-	if (hw->irq < 0) {
-		err = -ENOENT;
-		goto err_no_pdata;
-	}
+	if (hw->irq < 0)
+		return -ENOENT;
-		goto err_no_pdata;
+		return err;
-		err = PTR_ERR(hw->clk);
-		goto err_no_pdata;
+		return PTR_ERR(hw->clk);
- err_no_pdata:
-	spi_master_put(hw->master);
```

### File: `drivers/spi/spi-cadence-quadspi.c`

**Changed lines:**
```diff
-		return ret;
+		goto probe_pm_failed;
+probe_pm_failed:
```

### File: `drivers/spi/spi-dw-bt1.c`

**Changed lines:**
```diff
-	if (ret)
+	if (ret) {
+		pm_runtime_disable(&pdev->dev);
+	}
```

### File: `drivers/spi/spi-omap-100k.c`

**Changed lines:**
```diff
+	pm_runtime_disable(&pdev->dev);
```

### File: `drivers/spi/spi-fsl-dspi.c`

**Changed lines:**
```diff
-	res = platform_get_resource(pdev, IORESOURCE_MEM, 0);
-	base = devm_ioremap_resource(&pdev->dev, res);
+	base = devm_platform_get_and_ioremap_resource(pdev, 0, &res);
```

### File: `drivers/spi/spi-fsl-lpspi.c`

**Changed lines:**
```diff
-	res = platform_get_resource(pdev, IORESOURCE_MEM, 0);
-	fsl_lpspi->base = devm_ioremap_resource(&pdev->dev, res);
+	fsl_lpspi->base = devm_platform_get_and_ioremap_resource(pdev, 0, &res);
```

### File: `drivers/spi/spi-fsl-qspi.c`

**Changed lines:**
```diff
-	res = platform_get_resource_byname(pdev, IORESOURCE_MEM, "QuadSPI");
-	q->iobase = devm_ioremap_resource(dev, res);
+	q->iobase = devm_platform_ioremap_resource_byname(pdev, "QuadSPI");
```

### File: `Documentation/devicetree/bindings/spi/renesas,sh-msiof.yaml`

**Changed lines:**
```diff
+              - renesas,msiof-r8a779g0      # R-Car V4H
```

### File: `Documentation/devicetree/bindings/spi/ralink,mt7621-spi.yaml`

**Changed lines:**
```diff
+# SPDX-License-Identifier: (GPL-2.0-only OR BSD-2-Clause)
+%YAML 1.2
+---
+$id: http://devicetree.org/schemas/spi/ralink,mt7621-spi.yaml#
+$schema: http://devicetree.org/meta-schemas/core.yaml#
+
+maintainers:
+  - Sergio Paracuellos <sergio.paracuellos@gmail.com>
+
+title: Mediatek MT7621/MT7628 SPI controller
+
+allOf:
+  - $ref: /schemas/spi/spi-controller.yaml#
+
+properties:
+  compatible:
+    const: ralink,mt7621-spi
+
+  reg:
+    maxItems: 1
+
+  clocks:
+    maxItems: 1
+
+  clock-names:
+    const: spi
+
+  resets:
+    maxItems: 1
+
+  reset-names:
+    const: spi
+
+required:
+  - compatible
+  - reg
+  - resets
+  - "#address-cells"
+  - "#size-cells"
+
+unevaluatedProperties: false
+
+examples:
+  - |
+    #include <dt-bindings/clock/mt7621-clk.h>
+    #include <dt-bindings/reset/mt7621-reset.h>
+
+    spi@b00 {
+      compatible = "ralink,mt7621-spi";
+      reg = <0xb00 0x100>;
... (truncated)
```

### File: `Documentation/devicetree/bindings/spi/spi-mt7621.txt`

**Changed lines:**
```diff
-Binding for MTK SPI controller (MT7621 MIPS)
-
-Required properties:
-- compatible: Should be one of the following:
-  - "ralink,mt7621-spi": for mt7621/mt7628/mt7688 platforms
-- #address-cells: should be 1.
-- #size-cells: should be 0.
-- reg: Address and length of the register set for the device
-- resets: phandle to the reset controller asserting this device in
-          reset
-  See ../reset/reset.txt for details.
-
-Optional properties:
-- cs-gpios: see spi-bus.txt.
-
-Example:
-
-- SoC Specific Portion:
-spi0: spi@b00 {
-	compatible = "ralink,mt7621-spi";
-	reg = <0xb00 0x100>;
-	#address-cells = <1>;
-	#size-cells = <0>;
-	resets = <&rstctrl 18>;
-	reset-names = "spi";
-};
```

### File: `drivers/spi/spi-mt65xx.c`

**Changed lines:**
```diff
+	if (mdata->dev_comp->ipm_design)
+		dma_set_max_seg_size(dev, SZ_16M);
+	else
+		dma_set_max_seg_size(dev, SZ_256K);
+
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
+	ctlr->cur_rx_dma_dev = rx_dev;
+	ctlr->cur_tx_dma_dev = tx_dev;
+	struct device *rx_dev = ctlr->cur_rx_dma_dev;
+	struct device *tx_dev = ctlr->cur_tx_dma_dev;
-	struct device *tx_dev, *rx_dev;
-	if (ctlr->dma_tx)
-		tx_dev = ctlr->dma_tx->device->dev;
-	else if (ctlr->dma_map_dev)
-		tx_dev = ctlr->dma_map_dev;
-	else
-		tx_dev = ctlr->dev.parent;
-
-	if (ctlr->dma_rx)
-		rx_dev = ctlr->dma_rx->device->dev;
-	else if (ctlr->dma_map_dev)
-		rx_dev = ctlr->dma_map_dev;
-	else
-		rx_dev = ctlr->dev.parent;
-
```

### File: `include/linux/spi/spi.h`

**Changed lines:**
```diff
+ * @cur_rx_dma_dev: device which is currently used for RX DMA mapping
+ * @cur_tx_dma_dev: device which is currently used for TX DMA mapping
+	struct device *cur_rx_dma_dev;
+	struct device *cur_tx_dma_dev;
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
-int spi_map_buf(struct spi_controller *ctlr, struct device *dev,
-		struct sg_table *sgt, void *buf, size_t len,
-		enum dma_data_direction dir)
+static int spi_map_buf_attrs(struct spi_controller *ctlr, struct device *dev,
+			     struct sg_table *sgt, void *buf, size_t len,
+			     enum dma_data_direction dir, unsigned long attrs)
-	ret = dma_map_sg(dev, sgt->sgl, sgt->nents, dir);
-	if (!ret)
-		ret = -ENOMEM;
+	ret = dma_map_sgtable(dev, sgt, dir, attrs);
-	sgt->nents = ret;
-
-void spi_unmap_buf(struct spi_controller *ctlr, struct device *dev,
-		   struct sg_table *sgt, enum dma_data_direction dir)
+int spi_map_buf(struct spi_controller *ctlr, struct device *dev,
+		struct sg_table *sgt, void *buf, size_t len,
+		enum dma_data_direction dir)
+{
+	return spi_map_buf_attrs(ctlr, dev, sgt, buf, len, dir, 0);
+}
+
+static void spi_unmap_buf_attrs(struct spi_controller *ctlr,
+				struct device *dev, struct sg_table *sgt,
+				enum dma_data_direction dir,
+				unsigned long attrs)
-		dma_unmap_sg(dev, sgt->sgl, sgt->orig_nents, dir);
+		dma_unmap_sgtable(dev, sgt, dir, attrs);
+void spi_unmap_buf(struct spi_controller *ctlr, struct device *dev,
+		   struct sg_table *sgt, enum dma_data_direction dir)
+{
+	spi_unmap_buf_attrs(ctlr, dev, sgt, dir, 0);
+}
+
+		/* The sync is done before each transfer. */
+		unsigned long attrs = DMA_ATTR_SKIP_CPU_SYNC;
+
-			ret = spi_map_buf(ctlr, tx_dev, &xfer->tx_sg,
-					  (void *)xfer->tx_buf, xfer->len,
-					  DMA_TO_DEVICE);
+			ret = spi_map_buf_attrs(ctlr, tx_dev, &xfer->tx_sg,
+						(void *)xfer->tx_buf,
+						xfer->len, DMA_TO_DEVICE,
+						attrs);
-			ret = spi_map_buf(ctlr, rx_dev, &xfer->rx_sg,
-					  xfer->rx_buf, xfer->len,
-					  DMA_FROM_DEVICE);
+			ret = spi_map_buf_attrs(ctlr, rx_dev, &xfer->rx_sg,
+						xfer->rx_buf, xfer->len,
+						DMA_FROM_DEVICE, attrs);
-				spi_unmap_buf(ctlr, tx_dev, &xfer->tx_sg,
... (truncated)
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
+	ret = spi_split_transfers_maxsize(ctlr, msg,
+					  spi_max_transfer_size(msg->spi),
+					  GFP_KERNEL | GFP_DMA);
+	if (ret) {
+		msg->status = ret;
+		spi_finalize_current_message(ctlr);
+		return ret;
+	}
+
```

### File: `drivers/spi/spi-s3c64xx.c`

**Changed lines:**
```diff
+#define S3C64XX_SPI_PACKET_CNT_MASK		GENMASK(15, 0)
+static size_t s3c64xx_spi_max_transfer_size(struct spi_device *spi)
+{
+	struct spi_controller *ctlr = spi->controller;
+
+	return ctlr->can_dma ? S3C64XX_SPI_PACKET_CNT_MASK : SIZE_MAX;
+}
+
+	master->max_transfer_size = s3c64xx_spi_max_transfer_size;
```

### File: `drivers/spi/spi-gxp.c`

**Changed lines:**
```diff
-	struct resource *res;
-	res = platform_get_resource(pdev, IORESOURCE_MEM, 0);
-	spifi->reg_base = devm_ioremap_resource(&pdev->dev, res);
+	spifi->reg_base = devm_platform_ioremap_resource(pdev, 0);
-	res = platform_get_resource(pdev, IORESOURCE_MEM, 1);
-	spifi->dat_base = devm_ioremap_resource(&pdev->dev, res);
+	spifi->dat_base = devm_platform_ioremap_resource(pdev, 1);
-	res = platform_get_resource(pdev, IORESOURCE_MEM, 2);
-	spifi->dir_base = devm_ioremap_resource(&pdev->dev, res);
+	spifi->dir_base = devm_platform_ioremap_resource(pdev, 2);
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
+		sgt->orig_nents = 0;
+		sgt->nents = 0;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9e21984d62c56a0f6d1fc6f76b646212cfd7fe88

### Commit Message
```
[PATCH] Add linux-next specific files for 20240111

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   373 ++
 Next/Trees        |   375 ++
 Next/merge.log    | 13966 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14715 insertions(+)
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
+origin		0cb552aa97843f24549ce808883494138471c16b
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	8ec4efc7d34f5fae32832e302f1992b4d22fbafa
+kbuild-current	753547de0daecbdbd1af3618987ddade325d9aaa
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	3c0696076aad60a2f04c019761921954579e1b0e
+arm-soc-fixes	643fe70e7bcdcc9e2d96952f7fc2bab56385cce5
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	d2441d3e8c0c076d0a2e705fa235c76869a85140
+s390-fixes	3d940bb1818325142e6764bff788cbf95b9afb54
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		ac631873c9e7a50d2a8de457cfc4b9f86666403e
+bpf		ac631873c9e7a50d2a8de457cfc4b9f86666403e
+ipsec		76df934c6d5f5c93ba7a0112b1818620ddc10b19
+netfilter	ac631873c9e7a50d2a8de457cfc4b9f86666403e
+ipvs		b29be0ca8e816119ccdf95cc7d7c7be9bde005f1
+wireless	ac631873c9e7a50d2a8de457cfc4b9f86666403e
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	a39b6ac3781d46ba18193c9dbb2110f31e9bffe9
+sound-current	fd38dd6abda589a8771e7872e4dea28c99c6a6ef
+sound-asoc-fixes	715d499e3eecbdae11feca60c5635b229db72373
+regmap-fixes	fea88064445a59584460f7f67d102b6e5fc1ca1d
+regulator-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+spi-fixes	fc70d643a2f6678cbe0f5c86433c1aeb4d613fcc
+pci-current	0ee2030af4e3e0a9cd26dfaa8c2f935beffa91d1
+driver-core.current	2cc14f52aeb78ce3f29677c2de1f06c0e91471ab
+tty.current	a39b6ac3781d46ba18193c9dbb2110f31e9bffe9
+usb.current	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+usb-serial-fixes	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+phy		2a9c713825b3127ece11984abf973672c9779518
+staging.current	98b1cc82c4affc16f5598d4fa14b1858671b2263
+iio-fixes	6d4850f80654c49d08056667437e4eb19afe1b8c
+counter-current	a39b6ac3781d46ba18193c9dbb2110f31e9bffe9
+char-misc.current	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+soundwire-fixes	393cae5f32d640b9798903702018a48c7a45e59f
+thunderbolt-fixes	0dd3ee31125508cd67f7e7172247f05b7fd1753a
+input-current	ea3715941a9b7d816a1e9096ac0577900af2a69e
+crypto-current	9aedd10fe38418319bd8ed55dc68a40ec04aaa05
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	4ee632c82d2dbb9e2dcc816890ef182a151cbd99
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
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 11 Jan 2024 08:42:11 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  56% (5668/10027)
+HEAD is now at 6c1dd1fe5d8a Merge tag 'integrity-v6.8' of git://git.kernel.org/pub/scm/linux/kernel/git/zohar/linux-integrity
+Merging origin/master (0cb552aa9784 Merge tag 'v6.8-p1' of git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 6c1dd1fe5d8a..0cb552aa9784
+Fast-forward (no commit created; -m option ignored)
+ .../ABI/testing/debugfs-driver-qat_telemetry       |  228 ++
+ Documentation/ABI/testing/debugfs-hisi-hpre        |    2 +-
+ Documentation/ABI/testing/debugfs-hisi-sec         |    2 +-
+ Documentation/ABI/testing/debugfs-hisi-zip         |    2 +-
+ .../ABI/testing/sysfs-bus-spi-devices-spi-nor      |    3 +
+ Documentation/ABI/testing/sysfs-class-devfreq      |    3 +
+ Documentation/ABI/testing/sysfs-platform-silicom   |   29 +
+ Documentation/admin-guide/index.rst                |    1 +
+ Documentation/admin-guide/kernel-parameters.txt    |    7 +
+ Documentation/admin-guide/pmf.rst                  |   24 +
+ Documentation/crypto/device_drivers/index.rst      |    9 +
+ Documentation/crypto/device_drivers/octeontx2.rst  |   25 +
+ Documentation/crypto/index.rst                     |    1 +
+ Documentation/dev-tools/kunit/api/resource.rst     |    9 +
+ Documentation/dev-tools/kunit/run_manual.rst       |   51 +-
+ Documentation/dev-tools/kunit/running_tips.rst     |    7 +
+ Documentation/dev-tools/kunit/usage.rst            |   60 +-
+ .../bindings/crypto/inside-secure,safexcel.yaml    |   86 +
+ .../bindings/crypto/inside-secure-safexcel.txt     |   40 -
+ .../bindings/crypto/qcom,inline-crypto-engine.yaml |    1 +
+ .../devicetree/bindings/crypto/qcom,prng.yaml      |    1 +
+ .../devicetree/bindings/crypto/qcom-qce.yaml       |   14 +
+ .../devicetree/bindings/mtd/partitions/u-boot.yaml |    2 +-
+ .../bindings/regulator/fixed-regulator.yaml        |    2 +
+ .../bindings/regulator/qcom,rpmh-regulator.yaml    |   14 +
+ .../bindings/regulator/qcom,smd-rpm-regulator.yaml |    4 +
+ .../bindings/regulator/qcom,spmi-regulator.yaml    |   19 +
+ .../regulator/qcom,usb-vbus-regulator.yaml         |    5 +-
+ .../devicetree/bindings/regulator/regulator.yaml   |   13 +
+ .../bindings/rng/starfive,jh7110-trng.yaml         |    6 +-
+ .../devicetree/bindings/spi/adi,axi-spi-engine.txt |   31 -
+ .../bindings/spi/adi,axi-spi-engine.yaml           |   66 +
+ .../devicetree/bindings/spi/renesas,rspi.yaml      |    2 +-
+ .../devicetree/bindings/spi/snps,dw-apb-ssi.yaml   |    2 -
+ .../devicetree/bindings/spi/st,stm32-spi.yaml      |    2 +
+ .../bindings/thermal/allwinner,sun8i-a83t-ths.yaml |    7 +-
+ .../bindings/thermal/loongson,ls2k-thermal.yaml    |   10 +-
+ .../bindings/thermal/mediatek,thermal.yaml         |   99 +
+ .../bindings/thermal/mediatek-thermal.txt          |   52 -
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240111
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6f861765464f43a71462d52026fbddfc858239a5

### Commit Message
```
[PATCH] fs: Block writes to mounted block devices

Ask block layer to block writes to block devices mounted by filesystems.

Signed-off-by: Jan Kara <jack@suse.cz>
Link: https://lore.kernel.org/r/20231101174325.10596-5-jack@suse.cz
Reviewed-by: Christian Brauner <brauner@kernel.org>
Reviewed-by: Jens Axboe <axboe@kernel.dk>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 include/linux/blkdev.h | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `include/linux/blkdev.h`

**Changed lines:**
```diff
-	(BLK_OPEN_READ | (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
+	(BLK_OPEN_READ | BLK_OPEN_RESTRICT_WRITES | \
+	 (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=47d9bb711707d15b19fad18c8e2b4b027a264a3a

### Commit Message
```
[PATCH] Add linux-next specific files for 20230821

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   366 +
 Next/Trees        |   368 +
 Next/merge.log    | 16798 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 17533 insertions(+)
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
+origin		706a741595047797872e669b3101429ab8d378ef
+fixes		d528014517f2b0531862c02865b9d4c908019dc4
+mm-hotfixes	5b390f9442dd58cb14d8df425e28e4610ba37d29
+kbuild-current	6ccbd7fd474674654019a20177c943359469103a
+arc-current	42f51fb24fd39cc547c086ab3d8a314cc603a91c
+arm-current	6995e2de6891c724bfeb2db33d7b87775f913ad1
+arm64-fixes	2f43f549cd0b3164ea0345e59aa3958c0d243383
+arm-soc-fixes	3c78dbf251350fdf3a9dab3b9c3391fb89df208d
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	faafd6ca7e6e7100d21d3f43ec17674f36c9f843
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	922a9bd138101e3e5718f0f4d40dba68ef89bb43
+powerpc-fixes	4f3175979e62de3b929bfa54a0db4b87d36257a7
+s390-fixes	388acb471662c273d94163a8502f09668f380686
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		144e22e7569ad78f09f354016683776e0b75e573
+bpf		23d775f12dcd23d052a4927195f15e970e27ab26
+ipsec		f3ec2b5d879ef5bbcb24678914641343cb6399a2
+netfilter	820a38d8f2cb3a749ffb7bbde206acec9a387411
+ipvs		820a38d8f2cb3a749ffb7bbde206acec9a387411
+wireless	609a1bcd7bebac90a1b443e9fed47fd48dac5799
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+sound-current	46cdff2369cbdf8d78081a22526e77bd1323f563
+sound-asoc-fixes	bc59a958af9702c799fb8cdd6381052553b1a0a8
+regmap-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+regulator-fixes	d116c647655108e6f8eb5398e371d5fa24555bbd
+spi-fixes	525f1e24920dd6f58b879dd72b774b093d6b0320
+pci-current	cc22522fd55e257c86d340ae9aedc122e705a435
+driver-core.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+tty.current	b320441c04c9bea76cbee1196ae55c20288fd7a6
+usb.current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+usb-serial-fixes	d245aedc00775c4d7265a9f4522cc4e1fd34d102
+phy		52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+staging.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+iio-fixes	34477b2d710ad203eb67103806970b2c21e718ec
+counter-current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+char-misc.current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+soundwire-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+thunderbolt-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+input-current	eb09074bdb05ffd6bfe77f8b4a41b76ef78c997b
+crypto-current	080aa61e370b9c5cafe71cacadbfe0e72db4d6df
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	569f8b501b177f21121d483a96491716ab8905f4
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	422dbc66b7702ae797326d5480c3c9b6467053da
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
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 21 Aug 2023 08:44:54 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  49% (5739/11580)
+HEAD is now at 16931859a650 Merge tag 'nfsd-6.5-4' of git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux
+Merging origin/master (706a74159504 Linux 6.5-rc7)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 16931859a650..706a74159504
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   2 +
+ Documentation/admin-guide/hw-vuln/srso.rst         |   4 +-
+ .../bindings/pinctrl/qcom,sa8775p-tlmm.yaml        |   2 +-
+ Documentation/i2c/writing-clients.rst              |   2 +-
+ Documentation/networking/nf_conntrack-sysctl.rst   |   4 +-
+ MAINTAINERS                                        |  16 +--
+ Makefile                                           |   2 +-
+ arch/arm/boot/dts/arm/integratorap.dts             |   2 +-
+ arch/arm/boot/dts/nxp/imx/imx6qdl-phytec-mira.dtsi |   2 +-
+ arch/arm/boot/dts/nxp/imx/imx6sx.dtsi              |  14 +-
+ arch/arm/boot/dts/nxp/imx/imx7s.dtsi               |   6 +
+ arch/arm/boot/dts/ti/omap/am335x-bone-common.dtsi  |   9 ++
+ arch/arm/mach-zynq/pm.c                            |   2 +-
+ arch/arm64/boot/dts/freescale/imx8mm.dtsi          |   7 +-
+ arch/arm64/boot/dts/freescale/imx8mn.dtsi          |   6 +-
+ arch/arm64/boot/dts/freescale/imx93.dtsi           |   2 +-
+ arch/arm64/boot/dts/qcom/qrb5165-rb5.dts           |   2 +-
+ arch/arm64/boot/dts/qcom/sa8775p-ride.dts          |   4 +-
+ arch/arm64/boot/dts/qcom/sc7180.dtsi               |   4 +-
+ arch/arm64/boot/dts/qcom/sc8180x.dtsi              |   2 +-
+ arch/arm64/boot/dts/qcom/sm8150.dtsi               |  18 +--
+ arch/arm64/boot/dts/qcom/sm8250.dtsi               |  18 +--
+ arch/arm64/boot/dts/qcom/sm8350.dtsi               |   4 +
+ arch/arm64/boot/dts/rockchip/px30.dtsi             |  16 +--
+ arch/arm64/boot/dts/rockchip/rk3308-roc-cc.dts     |   1 -
+ arch/arm64/boot/dts/rockchip/rk3308-rock-pi-s.dts  |   1 -
+ arch/arm64/boot/dts/rockchip/rk3399-eaidk-610.dts  |   2 +-
+ arch/arm64/boot/dts/rockchip/rk3399-nanopi4.dtsi   |   1 -
+ .../boot/dts/rockchip/rk3399-rock-4c-plus.dts      |   3 +-
+ arch/arm64/boot/dts/rockchip/rk3399-rock-pi-4.dtsi |   6 +-
+ .../boot/dts/rockchip/rk3399-rock-pi-4b-plus.dts   |   2 +-
+ .../boot/dts/rockchip/rk3566-anbernic-rgxx3.dtsi   |   3 -
+ arch/arm64/boot/dts/rockchip/rk3566-box-demo.dts   |   4 +-
+ arch/arm64/boot/dts/rockchip/rk3566-lubancat-1.dts |   3 -
+ arch/arm64/boot/dts/rockchip/rk3566-pinenote.dtsi  |   2 -
+ arch/arm64/boot/dts/rockchip/rk3566-quartz64-a.dts |   2 -
+ arch/arm64/boot/dts/rockchip/rk3566-quartz64-b.dts |   2 -
+ .../boot/dts/rockchip/rk3566-radxa-cm3-io.dts      |   4 +-
+ arch/arm64/boot/dts/rockchip/rk3566-roc-pc.dts     |   2 -
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230821
```
