# Patch Context: SYZBOT-b687fe9bf10db083

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9ed46da14b9b9b2ad4edb3b0c545b6dbe5c00d39

### Commit Message
```
[PATCH] Add linux-next specific files for 20240412

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  371 ++
 Next/Trees        |  373 +++
 Next/merge.log    | 8168 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 8913 insertions(+)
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
+origin		00dcf5d862e86e57f5ce46344039f11bb1ad61f6
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	2f61e5f50dcb5e712a53c4c6627baacce484719d
+kbuild-current	89e5462bb5aee1e634a3d5bd41125809a929a486
+arc-current	ebfc2fd8873b4feb86f01835ad97282aede1e956
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	e3ba51ab24fddef79fc212f9840de54db8fd1685
+arm-soc-fixes	011d79ef1cfad701c2d8e7e80d8c77523af9c771
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	4cece764965020c22cff7665b18a012006359095
+sophgo-fixes	4cece764965020c22cff7665b18a012006359095
+m68k-current	e8a7824856def1c8608401b0d7d05566d6e81c95
+powerpc-fixes	36ba64b4cbc6145103a0e3586ae7ef595bdef132
+s390-fixes	378ca2d2ad410a1cd5690d06b46c5e2297f4c8c0
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+net		2ae9a8972ce04046957f8af214509cebfd3bfb9c
+bpf		6648e613226e18897231ab5e42ffc29e63fa3365
+ipsec		bccb798e07f8bb8b91212fe8ed1e421685449076
+netfilter	6db5dc7b351b9569940cd1cf445e237c42cd6d27
+ipvs		7eaf837a4eb5f74561e2486972e7f5184b613f6e
+wireless	9ef369973cd2c97cce3388d2c0c7e3c056656e8a
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	b68e1acb5834ed1a2ad42d9d002815a8bae7c0b6
+sound-current	0b6f0ff01a4a8c1b66c600263465976d57dcc1a3
+sound-asoc-fixes	2e411e939da9557494a0d83eb2e50627d9ccb2af
+regmap-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+regulator-fixes	68adb581a39ae63a0ed082c47f01fbbe515efa0e
+spi-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+pci-current	302b84e84d108b878efc56ebfea09474159be56b
+driver-core.current	156539fd65019e8ed6b9fbac0583cf519cdbb227
+tty.current	1aa4ad4eb695bac1b0a7ba542a16d6833c9c8dd8
+usb.current	34b990e9bb54d20b9675ca9483be8668eed374d8
+usb-serial-fixes	d206a76d7d2726f3b096037f2079ce0bd3ba329b
+phy		47b3e2f3914ae5e8d9025d65ae5cffcbb54bc9c3
+staging.current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+iio-fixes	74a72baf204fd509bbe8b53eec35e39869d94341
+counter-current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+char-misc.current	ebaed6d4def877d2035786ff318379eb750044c8
+soundwire-fixes	63dc588e7af1392576071a1841298198c9cddee3
+thunderbolt-fixes	dcd12acaf384c30437fa5a9a1f71df06fc9835fd
+input-current	57ed9567e63b59350c21ae026635ae051e247abb
+crypto-current	5a7e89d3315d1be86aff8a8bf849023cda6547f7
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	72d7cb5c190befbb095bae7737e71560ec0fcaa6
+dmaengine-fixes	f221033f5c24659dc6ad7e5cf18fb1b075f4a8be
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+mtd-fixes	21c9fb611c25d5cd038f6fe485232e7884bb0b3d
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
+Fri, 12 Apr 2024 08:00:43 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  80% (3980/4940)
+HEAD is now at 9875c0beb8ad Merge tag 'media/v6.9-2' of git://git.kernel.org/pub/scm/linux/kernel/git/mchehab/linux-media
+Merging origin/master (00dcf5d862e8 Merge tag 'acpi-6.9-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 9875c0beb8ad..00dcf5d862e8
+Fast-forward (no commit created; -m option ignored)
+ Documentation/filesystems/bcachefs/index.rst       |  11 +
+ Documentation/filesystems/index.rst                |   1 +
+ MAINTAINERS                                        |  12 +-
+ arch/loongarch/boot/dts/loongson-2k1000.dtsi       |   7 +
+ arch/loongarch/boot/dts/loongson-2k2000-ref.dts    |  33 +++
+ arch/loongarch/boot/dts/loongson-2k2000.dtsi       |  24 +-
+ arch/loongarch/include/asm/addrspace.h             |   1 +
+ arch/loongarch/include/asm/io.h                    |  20 +-
+ arch/loongarch/include/asm/kfence.h                |   9 +
+ arch/loongarch/include/asm/page.h                  |  26 ++-
+ arch/loongarch/mm/mmap.c                           |   4 +
+ arch/loongarch/mm/pgtable.c                        |   4 +-
+ drivers/acpi/scan.c                                |   3 +-
+ drivers/isdn/mISDN/socket.c                        |  10 +-
+ drivers/net/dsa/mt7530.c                           | 246 +++++++++++++++++----
+ drivers/net/dsa/mt7530.h                           |   6 +
+ drivers/net/ethernet/amazon/ena/ena_com.c          |   2 +-
+ drivers/net/ethernet/amazon/ena/ena_netdev.c       |  35 ++-
+ drivers/net/ethernet/amazon/ena/ena_xdp.c          |   4 +-
+ drivers/net/ethernet/amd/pds_core/core.c           |  13 +-
+ drivers/net/ethernet/amd/pds_core/core.h           |   2 +
+ drivers/net/ethernet/amd/pds_core/dev.c            |   3 +
+ drivers/net/ethernet/amd/pds_core/main.c           |   1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |   2 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ulp.c      |   6 +-
+ .../net/ethernet/marvell/octeontx2/af/rvu_nix.c    |  22 +-
+ drivers/net/ethernet/marvell/octeontx2/nic/qos.c   |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/ptp.h   |   8 +-
+ drivers/net/ethernet/mellanox/mlx5/core/en/qos.c   |  33 +--
+ drivers/net/ethernet/mellanox/mlx5/core/en/rqt.c   |   7 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/rqt.h   |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/selq.c  |   2 +
+ .../net/ethernet/mellanox/mlx5/core/en_ethtool.c   |  45 +++-
+ drivers/net/ethernet/mellanox/mlx5/core/en_main.c  |   2 -
+ drivers/net/ethernet/mellanox/mlx5/core/en_tx.c    |   7 +-
+ drivers/net/ethernet/mellanox/mlx5/core/eswitch.c  |   9 +-
+ .../ethernet/mellanox/mlx5/core/eswitch_offloads.c |  11 +
+ drivers/net/ethernet/mellanox/mlx5/core/fs_core.c  |  17 +-
+ drivers/net/ethernet/mellanox/mlx5/core/main.c     |  37 ++--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240412
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1a61b828566fba088d3baa0dc3e440b51fdf9ce2

### Commit Message
```
[PATCH 1/3] phy: marvell: phy-mvebu-a3700-comphy: Remove broken reset
 support
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Reset support for SATA PHY is somehow broken and after calling it, kernel
is not able to detect and initialize SATA disk Samsung SSD 850 EMT0 [1].

Reset support was introduced in commit 934337080c6c ("phy: marvell:
phy-mvebu-a3700-comphy: Add native kernel implementation") as part of
complete rewrite of this driver. v1 patch series of that commit [2] did
not contain reset support and was tested that is working fine with
Ethernet, SATA and USB PHYs without issues too.

So for now remove broken reset support and change implementation of
power_off callback to power off all functions on specified lane (and not
only selected function) because during startup kernel does not know which
function was selected and configured by bootloader. Same logic was used
also in v1 patch series of that commit.

This change fixes issues with initialization of SATA disk Samsung SSD 850
and disk is working again, like before mentioned commit.

Once problem with PHY reset callback is solved its functionality could be
re-introduced. But for now it is unknown why it does not work.

[1] - https://lore.kernel.org/r/20220531124159.3e4lgn2v462irbtz@shindev/
[2] - https://lore.kernel.org/r/20211028184242.22105-1-kabel@kernel.org/

Reported-by: Shinichiro Kawasaki <shinichiro.kawasaki@wdc.com>
Fixes: 934337080c6c ("phy: marvell: phy-mvebu-a3700-comphy: Add native kernel implementation")
Cc: stable@vger.kernel.org # v5.18+
Signed-off-by: Pali Rohár <pali@kernel.org>
Tested-by: Shinichiro Kawasaki <shinichiro.kawasaki@wdc.com>
Link: https://lore.kernel.org/r/20220829083046.15082-1-pali@kernel.org
Signed-off-by: Vinod Koul <vkoul@kernel.org>
---
 drivers/phy/marvell/phy-mvebu-a3700-comphy.c | 87 ++++----------------
 1 file changed, 17 insertions(+), 70 deletions(-)
```

### File: `drivers/phy/marvell/phy-mvebu-a3700-comphy.c`

**Changed lines:**
```diff
-	bool needs_reset;
-static int mvebu_a3700_comphy_reset(struct phy *phy)
+static void mvebu_a3700_comphy_usb3_power_off(struct mvebu_a3700_comphy_lane *lane)
-	struct mvebu_a3700_comphy_lane *lane = phy_get_drvdata(phy);
-	u16 mask, data;
-
-	dev_dbg(lane->dev, "resetting lane %d\n", lane->id);
-
-	/* COMPHY reset for internal logic */
-	comphy_lane_reg_set(lane, COMPHY_SFT_RESET,
-			    SFT_RST_NO_REG, SFT_RST_NO_REG);
-
-	/* COMPHY register reset (cleared automatically) */
-	comphy_lane_reg_set(lane, COMPHY_SFT_RESET, SFT_RST, SFT_RST);
-
-	/* PIPE soft and register reset */
-	data = PIPE_SOFT_RESET | PIPE_REG_RESET;
-	mask = data;
-	comphy_lane_reg_set(lane, COMPHY_PIPE_RST_CLK_CTRL, data, mask);
-
-	/* Release PIPE register reset */
-	comphy_lane_reg_set(lane, COMPHY_PIPE_RST_CLK_CTRL,
-			    0x0, PIPE_REG_RESET);
-
-	/* Reset SB configuration register (only for lanes 0 and 1) */
-	if (lane->id == 0 || lane->id == 1) {
-		u32 mask, data;
-
-		data = PIN_RESET_CORE_BIT | PIN_RESET_COMPHY_BIT |
-		       PIN_PU_PLL_BIT | PIN_PU_RX_BIT | PIN_PU_TX_BIT;
-		mask = data | PIN_PU_IVREF_BIT | PIN_TX_IDLE_BIT;
-		comphy_periph_reg_set(lane, COMPHY_PHY_CFG1, data, mask);
-	}
-
-	return 0;
+	/*
+	 * The USB3 MAC sets the USB3 PHY to low state, so we do not
+	 * need to power off USB3 PHY again.
+	 */
-	/* If changing mode, ensure reset is called */
-	if (lane->mode != PHY_MODE_INVALID && lane->mode != mode)
-		lane->needs_reset = true;
-
-	int ret;
-	if (lane->needs_reset) {
-		ret = mvebu_a3700_comphy_reset(phy);
-		if (ret)
-			return ret;
-
-		lane->needs_reset = false;
... (truncated)
```

### File: `drivers/fpga/intel-m10-bmc-sec-update.c`

**Changed lines:**
```diff
-	flash_buf = kmalloc(FLASH_COUNT_SIZE, GFP_KERNEL);
-	if (!flash_buf)
-		return -ENOMEM;
-
+	flash_buf = kmalloc(FLASH_COUNT_SIZE, GFP_KERNEL);
+	if (!flash_buf)
+		return -ENOMEM;
+
```

### File: `drivers/counter/104-quad-8.c`

**Changed lines:**
```diff
+		/* Enable IRQ line */
+		irq_enabled |= BIT(event_node->channel);
+
-
-		/* Enable IRQ line */
-		irq_enabled |= BIT(event_node->channel);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f6cef5f8c37f58a3bc95b3754c3ae98e086631ca

### Commit Message
```
[PATCH 1/3] dt-bindings: i3c: drop "master" node name suffix

Drop the requirement of "-master" suffix in node names because:
1. "Master" word is discouraged and MIPI Alliance renamed it to
   "Controller".
2. Some devices can operate in Controller (Master) or Target mode, thus
   the name is not accurate in such cases.
3. Other buses, like I2C controllers, use simple "i2c".

Signed-off-by: Krzysztof Kozlowski <krzysztof.kozlowski@linaro.org>
Acked-by: Jeremy Kerr <jk@codeconstruct.com.au>
Acked-by: Conor Dooley <conor.dooley@microchip.com>
Link: https://lore.kernel.org/r/20240117075618.81932-1-krzysztof.kozlowski@linaro.org
Signed-off-by: Alexandre Belloni <alexandre.belloni@bootlin.com>
---
 Documentation/devicetree/bindings/i3c/aspeed,ast2600-i3c.yaml | 2 +-
 Documentation/devicetree/bindings/i3c/cdns,i3c-master.yaml    | 2 +-
 Documentation/devicetree/bindings/i3c/i3c.yaml                | 4 ++--
 Documentation/devicetree/bindings/i3c/mipi-i3c-hci.yaml       | 2 +-
 Documentation/devicetree/bindings/i3c/silvaco,i3c-master.yaml | 2 +-
 Documentation/devicetree/bindings/i3c/snps,dw-i3c-master.yaml | 2 +-
 6 files changed, 7 insertions(+), 7 deletions(-)
```

### File: `Documentation/devicetree/bindings/i3c/aspeed,ast2600-i3c.yaml`

**Changed lines:**
```diff
-    i3c-master@2000 {
+    i3c@2000 {
```

### File: `Documentation/devicetree/bindings/i3c/cdns,i3c-master.yaml`

**Changed lines:**
```diff
-    i3c-master@d040000 {
+    i3c@d040000 {
```

### File: `Documentation/devicetree/bindings/i3c/i3c.yaml`

**Changed lines:**
```diff
-    pattern: "^i3c-master@[0-9a-f]+$"
+    pattern: "^i3c@[0-9a-f]+$"
-    i3c-master@d040000 {
+    i3c@d040000 {
```

### File: `Documentation/devicetree/bindings/i3c/mipi-i3c-hci.yaml`

**Changed lines:**
```diff
-    i3c-master@a0000000 {
+    i3c@a0000000 {
```

### File: `Documentation/devicetree/bindings/i3c/silvaco,i3c-master.yaml`

**Changed lines:**
```diff
-    i3c-master@a0000000 {
+    i3c@a0000000 {
```

### File: `Documentation/devicetree/bindings/i3c/snps,dw-i3c-master.yaml`

**Changed lines:**
```diff
-    i3c-master@2000 {
+    i3c@2000 {
```

### File: `drivers/i3c/master/dw-i3c-master.c`

**Changed lines:**
```diff
-		global = reg == 0;
+		bool hj_rejected = !!(readl(master->regs + DEVICE_CTRL) & DEV_CTRL_HOT_JOIN_NACK);
+
+		global = (reg == 0xffffffff) && hj_rejected;
```

### File: `drivers/i3c/internals.h`

**Changed lines:**
```diff
-extern struct bus_type i3c_bus_type;
+extern const struct bus_type i3c_bus_type;
```

### File: `drivers/i3c/master.c`

**Changed lines:**
```diff
-struct bus_type i3c_bus_type = {
+const struct bus_type i3c_bus_type = {
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a63f2e7cb1107ab124f80407e5eb8579c04eb7a9

### Commit Message
```
[PATCH 1/4] arm64: mm: don't acquire mutex when rewriting swapper

Since commit:

  47546a1912fc4a03 ("arm64: mm: install KPTI nG mappings with MMU enabled)"

... when building with CONFIG_DEBUG_ATOMIC_SLEEP=y and booting under
QEMU TCG with '-cpu max', there's a boot-time splat:

| BUG: sleeping function called from invalid context at kernel/locking/mutex.c:580
| in_atomic(): 1, irqs_disabled(): 128, non_block: 0, pid: 15, name: migration/0
| preempt_count: 1, expected: 0
| RCU nest depth: 0, expected: 0
| no locks held by migration/0/15.
| irq event stamp: 28
| hardirqs last  enabled at (27): [<ffff8000091ed180>] _raw_spin_unlock_irq+0x3c/0x7c
| hardirqs last disabled at (28): [<ffff8000081b8d74>] multi_cpu_stop+0x150/0x18c
| softirqs last  enabled at (0): [<ffff80000809a314>] copy_process+0x594/0x1964
| softirqs last disabled at (0): [<0000000000000000>] 0x0
| CPU: 0 PID: 15 Comm: migration/0 Not tainted 6.0.0-rc3-00002-g419b42ff7eef #3
| Hardware name: linux,dummy-virt (DT)
| Stopper: multi_cpu_stop+0x0/0x18c <- stop_cpus.constprop.0+0xa0/0xfc
| Call trace:
|  dump_backtrace.part.0+0xd0/0xe0
|  show_stack+0x1c/0x5c
|  dump_stack_lvl+0x88/0xb4
|  dump_stack+0x1c/0x38
|  __might_resched+0x180/0x230
|  __might_sleep+0x4c/0xa0
|  __mutex_lock+0x5c/0x450
|  mutex_lock_nested+0x30/0x40
|  create_kpti_ng_temp_pgd+0x4fc/0x6d0
|  kpti_install_ng_mappings+0x2b8/0x3b0
|  cpu_enable_non_boot_scope_capabilities+0x7c/0xd0
|  multi_cpu_stop+0xa0/0x18c
|  cpu_stopper_thread+0x88/0x11c
|  smpboot_thread_fn+0x1ec/0x290
|  kthread+0x118/0x120
|  ret_from_fork+0x10/0x20

Since commit:

  ee017ee353506fce ("arm64/mm: avoid fixmap race condition when create pud mapping")

... once the kernel leave the SYSTEM_BOOTING state, the fixmap pagetable
entries are protected by the fixmap_lock mutex.

The new KPTI rewrite code uses __create_pgd_mapping() to create a
temporary pagetable. This happens in atomic context, after secondary
CPUs are brought up and the kernel has left the SYSTEM_BOOTI
```

### File: `arch/arm64/mm/mmu.c`

**Changed lines:**
```diff
-	/*
-	 * No need for locking during early boot. And it doesn't work as
-	 * expected with KASLR enabled.
-	 */
-	if (system_state != SYSTEM_BOOTING)
-		mutex_lock(&fixmap_lock);
-	if (system_state != SYSTEM_BOOTING)
-		mutex_unlock(&fixmap_lock);
-static void __create_pgd_mapping(pgd_t *pgdir, phys_addr_t phys,
-				 unsigned long virt, phys_addr_t size,
-				 pgprot_t prot,
-				 phys_addr_t (*pgtable_alloc)(int),
-				 int flags)
+static void __create_pgd_mapping_locked(pgd_t *pgdir, phys_addr_t phys,
+					unsigned long virt, phys_addr_t size,
+					pgprot_t prot,
+					phys_addr_t (*pgtable_alloc)(int),
+					int flags)
+static void __create_pgd_mapping(pgd_t *pgdir, phys_addr_t phys,
+				 unsigned long virt, phys_addr_t size,
+				 pgprot_t prot,
+				 phys_addr_t (*pgtable_alloc)(int),
+				 int flags)
+{
+	mutex_lock(&fixmap_lock);
+	__create_pgd_mapping_locked(pgdir, phys, virt, size, prot,
+				    pgtable_alloc, flags);
+	mutex_unlock(&fixmap_lock);
+}
+
-extern __alias(__create_pgd_mapping)
+extern __alias(__create_pgd_mapping_locked)
```

### File: `arch/arm64/kernel/topology.c`

**Changed lines:**
```diff
-					   cpufreq_get_hw_max_freq(cpu) * 1000,
+					   cpufreq_get_hw_max_freq(cpu) * 1000ULL,
```

### File: `drivers/perf/arm-cmn.c`

**Changed lines:**
```diff
-#define CMN_CHILD_NODE_ADDR		GENMASK(27, 0)
+#define CMN_CHILD_NODE_ADDR		GENMASK(29, 0)
```

### File: `include/asm-generic/vmlinux.lds.h`

**Changed lines:**
```diff
-		. = ALIGN(PMD_SIZE);					\
+		ALIGN_FUNCTION();					\
-		. = ALIGN(PMD_SIZE);					\
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=c50216cfa084d5eb67dc10e646a3283da1595bb6

### Commit Message
```
[PATCH] Add linux-next specific files for 20230905

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   367 ++
 Next/Trees        |   369 ++
 Next/merge.log    | 10244 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 10981 insertions(+)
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
+origin		2be6bc48df59c99d35aab16a51d4a814e9bb8c35
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	d7257f1886f26c7ce2b81481beac228bc8881e6e
+kbuild-current	6ccbd7fd474674654019a20177c943359469103a
+arc-current	c40cad3b0aa47d6d0995637178fb6607ac3d45c1
+arm-current	6995e2de6891c724bfeb2db33d7b87775f913ad1
+arm64-fixes	2f43f549cd0b3164ea0345e59aa3958c0d243383
+arm-soc-fixes	3c78dbf251350fdf3a9dab3b9c3391fb89df208d
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	faafd6ca7e6e7100d21d3f43ec17674f36c9f843
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	eb1e6ccdcf785e633863c5c7cec32d6c1e7b09dd
+powerpc-fixes	4f3175979e62de3b929bfa54a0db4b87d36257a7
+s390-fixes	e5b7ca09e9aa4d483ab84c5f2ba88f0cc7c66540
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		2861f09c11122127ac2fadc85c735844b7bb6d49
+bpf		a454d84ee20baf7bd7be90721b9821f73c7d23d9
+ipsec		f3ec2b5d879ef5bbcb24678914641343cb6399a2
+netfilter	8aae7625ff3f0bd5484d01f1b8d5af82e44bec2d
+ipvs		931abcdcad1024df0cdcd9d7d114c4d3a28bc09c
+wireless	d5a93b7d2877aae4ba7590ad6cb65f8d33079489
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+sound-current	99bf5b0baac941176a6a3d5cef7705b29808de34
+sound-asoc-fixes	674c7e036d335c3a825bc1cb1581490d433d1eba
+regmap-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+regulator-fixes	35d0d2350d774fecf596cfb2fb050559fe5e1850
+spi-fixes	578464679f33cde8331507c78f7b302299df7783
+pci-current	cc22522fd55e257c86d340ae9aedc122e705a435
+driver-core.current	7a1415eebeece5a27fb40c0242b171c104ad5727
+tty.current	7a1415eebeece5a27fb40c0242b171c104ad5727
+usb.current	7a1415eebeece5a27fb40c0242b171c104ad5727
+usb-serial-fixes	706a741595047797872e669b3101429ab8d378ef
+phy		52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+staging.current	7a1415eebeece5a27fb40c0242b171c104ad5727
+iio-fixes	523268c1a8ac58f09bc58d7c9b857230f3574cb5
+counter-current	3170256d7bc1ef81587caf4b83573eb1f5bb4fb6
+char-misc.current	7a1415eebeece5a27fb40c0242b171c104ad5727
+soundwire-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+thunderbolt-fixes	2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+input-current	1ac731c529cd4d6adbce134754b51ff7d822b145
+crypto-current	ba22e81872c1232ea4ba421251d8109a5ed68c52
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	569f8b501b177f21121d483a96491716ab8905f4
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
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
+Tue, 05 Sep 2023 08:09:35 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  80% (6123/7581)
+HEAD is now at 4fb0dacb78c6 Merge tag 'sound-6.6-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound
+Merging origin/master (2be6bc48df59 Merge tag 'leds-next-6.6' of git://git.kernel.org/pub/scm/linux/kernel/git/lee/leds)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 4fb0dacb78c6..2be6bc48df59
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |    3 +
+ CREDITS                                            |   11 -
+ Documentation/ABI/stable/sysfs-block               |    2 +-
+ Documentation/ABI/stable/sysfs-bus-mhi             |    4 +-
+ Documentation/ABI/stable/sysfs-class-infiniband    |    2 +-
+ Documentation/ABI/stable/sysfs-driver-dma-idxd     |    2 +-
+ Documentation/ABI/stable/sysfs-driver-mlxreg-io    |   53 +
+ Documentation/ABI/stable/sysfs-platform-wmi-bmof   |    2 +-
+ .../ABI/testing/configfs-usb-gadget-midi2          |   54 +
+ .../ABI/testing/debugfs-driver-habanalabs          |    2 +-
+ Documentation/ABI/testing/debugfs-tpmi             |   31 +
+ Documentation/ABI/testing/procfs-diskstats         |    2 +-
+ Documentation/ABI/testing/sysfs-bus-coreboot       |    2 +-
+ .../ABI/testing/sysfs-bus-coresight-devices-etm3x  |    8 +-
+ .../ABI/testing/sysfs-bus-coresight-devices-etm4x  |    2 +-
+ Documentation/ABI/testing/sysfs-bus-counter        |    8 +-
+ .../testing/sysfs-bus-event_source-devices-events  |    4 +-
+ .../testing/sysfs-bus-event_source-devices-hv_gpci |  160 +
+ .../ABI/testing/sysfs-bus-fsi-devices-sbefifo      |    6 +-
+ .../ABI/testing/sysfs-bus-i2c-devices-fsa9480      |    2 +-
+ Documentation/ABI/testing/sysfs-bus-iio            |   16 +
+ .../ABI/testing/sysfs-bus-iio-filter-admv8818      |    2 +
+ Documentation/ABI/testing/sysfs-bus-nfit           |    2 +-
+ Documentation/ABI/testing/sysfs-bus-nvdimm         |    4 +-
+ Documentation/ABI/testing/sysfs-bus-papr-pmem      |    2 +-
+ Documentation/ABI/testing/sysfs-bus-thunderbolt    |   38 +-
+ Documentation/ABI/testing/sysfs-bus-umc            |   28 -
+ Documentation/ABI/testing/sysfs-bus-usb            |   34 -
+ Documentation/ABI/testing/sysfs-class              |    2 +-
+ Documentation/ABI/testing/sysfs-class-cxl          |    4 +-
+ .../ABI/testing/sysfs-class-firmware-attributes    |  101 +-
+ Documentation/ABI/testing/sysfs-class-led          |    9 +
+ Documentation/ABI/testing/sysfs-class-mtd          |    2 +-
+ Documentation/ABI/testing/sysfs-class-net          |    2 +-
+ Documentation/ABI/testing/sysfs-class-net-queues   |    2 +-
+ Documentation/ABI/testing/sysfs-class-power-wilco  |    2 +-
+ Documentation/ABI/testing/sysfs-class-remoteproc   |    2 +-
+ Documentation/ABI/testing/sysfs-class-thermal      |    2 +-
+ Documentation/ABI/testing/sysfs-class-uwb_rc       |  156 -
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230905
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/commit/?id=b5d2afe8745bf3eef5a59a13313798d24f2af983

### Commit Message
```
[PATCH 01/21] drivers: perf: Remove the now superfluous sentinel
 elements from ctl_table array

This commit comes at the tail end of a greater effort to remove the
empty elements at the end of the ctl_table arrays (sentinels) which will
reduce the overall build time size of the kernel and run time memory
bloat by ~64 bytes per sentinel (further information Link :
https://lore.kernel.org/all/ZO5Yx5JFogGi%2FcBo@bombadil.infradead.org/)

Remove sentinel from sbi_pmu_sysctl_table

Signed-off-by: Joel Granados <j.granados@samsung.com>
Link: https://lore.kernel.org/r/20240328-jag-sysctl_remset_misc-v1-7-47c1463b3af2@samsung.com
Signed-off-by: Will Deacon <will@kernel.org>
---
 drivers/perf/riscv_pmu_sbi.c | 1 -
 1 file changed, 1 deletion(-)
```

### File: `drivers/perf/riscv_pmu_sbi.c`

**Changed lines:**
```diff
-	{ }
```

### File: `drivers/perf/thunderx2_pmu.c`

**Changed lines:**
```diff
-	int i = 0;
-	struct acpi_tx2_pmu_device {
-		__u8 id[ACPI_ID_LEN];
-		enum tx2_uncore_type type;
-	} devices[] = {
+	struct acpi_device_id devices[] = {
-		{"", PMU_TYPE_INVALID}
+		{}
+	const struct acpi_device_id *id;
-	while (devices[i].type != PMU_TYPE_INVALID) {
-		if (!strcmp(acpi_device_hid(adev), devices[i].id))
-			break;
-		i++;
-	}
+	id = acpi_match_acpi_device(devices, adev);
+	if (!id)
+		return PMU_TYPE_INVALID;
-	return devices[i].type;
+	return (enum tx2_uncore_type)id->driver_data;
```

### File: `include/linux/cpumask.h`

**Changed lines:**
```diff
+/**
+ * cpumask_any_and_but - pick a "random" cpu from *mask1 & *mask2, but not this one.
+ * @mask1: the first input cpumask
+ * @mask2: the second input cpumask
+ * @cpu: the cpu to ignore
+ *
+ * Returns >= nr_cpu_ids if no cpus set.
+ */
+static inline
+unsigned int cpumask_any_and_but(const struct cpumask *mask1,
+				 const struct cpumask *mask2,
+				 unsigned int cpu)
+{
+	unsigned int i;
+
+	cpumask_check(cpu);
+	i = cpumask_first_and(mask1, mask2);
+	if (i != cpu)
+		return i;
+
+	return cpumask_next_and(cpu, mask1, mask2);
+}
+
```

### File: `drivers/perf/alibaba_uncore_drw_pmu.c`

**Changed lines:**
```diff
-	int ret;
-	cpumask_t node_online_cpus;
-	ret = cpumask_and(&node_online_cpus,
-			  cpumask_of_node(cpu_to_node(cpu)), cpu_online_mask);
-	if (ret)
-		target = cpumask_any_but(&node_online_cpus, cpu);
-	else
+	target = cpumask_any_and_but(cpumask_of_node(cpu_to_node(cpu)),
+				     cpu_online_mask, cpu);
+	if (target >= nr_cpu_ids)
```

### File: `drivers/perf/arm-cmn.c`

**Changed lines:**
```diff
-	cpumask_t mask;
-	if (cpumask_and(&mask, cpumask_of_node(node), cpu_online_mask) &&
-	    cpumask_andnot(&mask, &mask, cpumask_of(cpu)))
-		target = cpumask_any(&mask);
-	else
+
+	target = cpumask_any_and_but(cpumask_of_node(node), cpu_online_mask, cpu);
+	if (target >= nr_cpu_ids)
+
+
```

### File: `drivers/perf/arm_cspmu/arm_cspmu.c`

**Changed lines:**
```diff
-	int dst;
-	struct cpumask online_supported;
+	unsigned int dst;
-	cpumask_and(&online_supported, &cspmu->associated_cpus,
-		    cpu_online_mask);
-	dst = cpumask_any_but(&online_supported, cpu);
+	dst = cpumask_any_and_but(&cspmu->associated_cpus,
+				  cpu_online_mask, cpu);
```

### File: `drivers/perf/arm_dsu_pmu.c`

**Changed lines:**
```diff
-static int dsu_pmu_get_online_cpu_any_but(struct dsu_pmu *dsu_pmu, int cpu)
-{
-	struct cpumask online_supported;
-
-	cpumask_and(&online_supported,
-			 &dsu_pmu->associated_cpus, cpu_online_mask);
-	return cpumask_any_but(&online_supported, cpu);
-}
-
-	int dst;
-	struct dsu_pmu *dsu_pmu = hlist_entry_safe(node, struct dsu_pmu,
-						   cpuhp_node);
+	struct dsu_pmu *dsu_pmu;
+	unsigned int dst;
+
+	dsu_pmu = hlist_entry_safe(node, struct dsu_pmu, cpuhp_node);
-	dst = dsu_pmu_get_online_cpu_any_but(dsu_pmu, cpu);
+	dst = cpumask_any_and_but(&dsu_pmu->associated_cpus,
+				  cpu_online_mask, cpu);
```

### File: `drivers/perf/dwc_pcie_pmu.c`

**Changed lines:**
```diff
-	int node;
-	cpumask_t mask;
+	int node;
-	if (cpumask_and(&mask, cpumask_of_node(node), cpu_online_mask) &&
-	    cpumask_andnot(&mask, &mask, cpumask_of(cpu)))
-		target = cpumask_any(&mask);
-	else
+
+	target = cpumask_any_and_but(cpumask_of_node(node), cpu_online_mask, cpu);
+	if (target >= nr_cpu_ids)
```

### File: `drivers/perf/hisilicon/hisi_pcie_pmu.c`

**Changed lines:**
```diff
-	cpumask_t mask;
-	if (cpumask_and(&mask, cpumask_of_node(numa_node), cpu_online_mask) &&
-	    cpumask_andnot(&mask, &mask, cpumask_of(cpu)))
-		target = cpumask_any(&mask);
-	else
+
+	target = cpumask_any_and_but(cpumask_of_node(numa_node),
+				     cpu_online_mask, cpu);
+	if (target >= nr_cpu_ids)
```

### File: `drivers/perf/hisilicon/hisi_uncore_pmu.c`

**Changed lines:**
```diff
-	cpumask_t pmu_online_cpus;
-	cpumask_and(&pmu_online_cpus, &hisi_pmu->associated_cpus,
-		    cpu_online_mask);
-	target = cpumask_any_but(&pmu_online_cpus, cpu);
+	target = cpumask_any_and_but(&hisi_pmu->associated_cpus,
+				     cpu_online_mask, cpu);
```

### File: `drivers/perf/qcom_l2_pmu.c`

**Changed lines:**
```diff
-	struct cluster_pmu *cluster;
-	cpumask_t cluster_online_cpus;
+	struct cluster_pmu *cluster;
-	cpumask_and(&cluster_online_cpus, &cluster->cluster_cpus,
-		    cpu_online_mask);
-	target = cpumask_any_but(&cluster_online_cpus, cpu);
+	target = cpumask_any_and_but(&cluster->cluster_cpus,
+				     cpu_online_mask, cpu);
```

### File: `drivers/perf/thunderx2_pmu.c`

**Changed lines:**
```diff
-	int new_cpu;
-	struct cpumask cpu_online_mask_temp;
+	unsigned int new_cpu;
-	cpumask_copy(&cpu_online_mask_temp, cpu_online_mask);
-	cpumask_clear_cpu(cpu, &cpu_online_mask_temp);
-	new_cpu = cpumask_any_and(
-			cpumask_of_node(tx2_pmu->node),
-			&cpu_online_mask_temp);
+	new_cpu = cpumask_any_and_but(cpumask_of_node(tx2_pmu->node),
+				      cpu_online_mask, cpu);
```

### File: `drivers/perf/arm-cmn.c`

**Changed lines:**
```diff
+		.parent = cmn->dev,
```

### File: `arch/arm64/include/asm/irqflags.h`

**Changed lines:**
```diff
-#include <asm/alternative.h>
```

### File: `arch/arm64/include/asm/tlbflush.h`

**Changed lines:**
```diff
- * Generate 'num' values from -1 to 30 with -1 rejected by the
- * __flush_tlb_range() loop below.
+ * Generate 'num' values from -1 to 31 with -1 rejected by the
+ * __flush_tlb_range() loop below. Its return value is only
+ * significant for a maximum of MAX_TLBI_RANGE_PAGES pages. If
+ * 'pages' is more than that, you must iterate over the overall
+ * range.
-#define TLBI_RANGE_MASK			GENMASK_ULL(4, 0)
-#define __TLBI_RANGE_NUM(pages, scale)	\
-	((((pages) >> (5 * (scale) + 1)) & TLBI_RANGE_MASK) - 1)
+#define __TLBI_RANGE_NUM(pages, scale)					\
+	({								\
+		int __pages = min((pages),				\
+				  __TLBI_RANGE_PAGES(31, (scale)));	\
+		(__pages >> (5 * (scale) + 1)) - 1;			\
+	})
- *
- * Note that certain ranges can be represented by either num = 31 and
- * scale or num = 0 and scale + 1. The loop below favours the latter
- * since num is limited to 30 by the __TLBI_RANGE_NUM() macro.
```

### File: `arch/arm64/include/asm/tlbflush.h`

**Changed lines:**
```diff
-#define __TLBI_VADDR_RANGE(baddr, asid, scale, num, ttl)			\
-	({									\
-		unsigned long __ta = (baddr);					\
-		unsigned long __ttl = (ttl >= 1 && ttl <= 3) ? ttl : 0;		\
-		__ta &= GENMASK_ULL(36, 0);					\
-		__ta |= __ttl << 37;						\
-		__ta |= (unsigned long)(num) << 39;				\
-		__ta |= (unsigned long)(scale) << 44;				\
-		__ta |= get_trans_granule() << 46;				\
-		__ta |= (unsigned long)(asid) << 48;				\
-		__ta;								\
+#define TLBIR_ASID_MASK		GENMASK_ULL(63, 48)
+#define TLBIR_TG_MASK		GENMASK_ULL(47, 46)
+#define TLBIR_SCALE_MASK	GENMASK_ULL(45, 44)
+#define TLBIR_NUM_MASK		GENMASK_ULL(43, 39)
+#define TLBIR_TTL_MASK		GENMASK_ULL(38, 37)
+#define TLBIR_BADDR_MASK	GENMASK_ULL(36,  0)
+
+#define __TLBI_VADDR_RANGE(baddr, asid, scale, num, ttl)		\
+	({								\
+		unsigned long __ta = 0;					\
+		unsigned long __ttl = (ttl >= 1 && ttl <= 3) ? ttl : 0;	\
+		__ta |= FIELD_PREP(TLBIR_BADDR_MASK, baddr);		\
+		__ta |= FIELD_PREP(TLBIR_TTL_MASK, __ttl);		\
+		__ta |= FIELD_PREP(TLBIR_NUM_MASK, num);		\
+		__ta |= FIELD_PREP(TLBIR_SCALE_MASK, scale);		\
+		__ta |= FIELD_PREP(TLBIR_TG_MASK, get_trans_granule());	\
+		__ta |= FIELD_PREP(TLBIR_ASID_MASK, asid);		\
+		__ta;							\
```

### File: `arch/arm64/include/asm/tlbflush.h`

**Changed lines:**
```diff
-	 * (MAX_TLBI_RANGE_PAGES - 1) pages.
+	 * MAX_TLBI_RANGE_PAGES pages.
-	    pages >= MAX_TLBI_RANGE_PAGES) {
+	    pages > MAX_TLBI_RANGE_PAGES) {
```

### File: `arch/arm64/include/asm/assembler.h`

**Changed lines:**
```diff
-	sbfx	\tmpreg, \tmpreg, #ID_AA64DFR0_EL1_PMUVer_SHIFT, #4
-	cmp	\tmpreg, #1			// Skip if no PMU present
-	b.lt	9000f
+	ubfx	\tmpreg, \tmpreg, #ID_AA64DFR0_EL1_PMUVer_SHIFT, #4
+	cmp	\tmpreg, #ID_AA64DFR0_EL1_PMUVer_NI
+	ccmp	\tmpreg, #ID_AA64DFR0_EL1_PMUVer_IMP_DEF, #4, ne
+	b.eq	9000f				// Skip if no PMU present or IMP_DEF
```

### File: `arch/arm64/include/asm/el2_setup.h`

**Changed lines:**
```diff
-	sbfx	x0, x1, #ID_AA64DFR0_EL1_PMUVer_SHIFT, #4
-	cmp	x0, #1
-	b.lt	.Lskip_pmu_\@			// Skip if no PMU present
+	ubfx	x0, x1, #ID_AA64DFR0_EL1_PMUVer_SHIFT, #4
+	cmp	x0, #ID_AA64DFR0_EL1_PMUVer_NI
+	ccmp	x0, #ID_AA64DFR0_EL1_PMUVer_IMP_DEF, #4, ne
+	b.eq	.Lskip_pmu_\@			// Skip if no PMU present or IMP_DEF
-	csel	x2, xzr, x0, lt			// all PMU counters from EL1
+	csel	x2, xzr, x0, eq			// all PMU counters from EL1
```

### File: `arch/arm64/mm/mmu.c`

**Changed lines:**
```diff
-static void init_pte(pmd_t *pmdp, unsigned long addr, unsigned long end,
+static void init_pte(pte_t *ptep, unsigned long addr, unsigned long end,
-	pte_t *ptep;
-
-	ptep = pte_set_fixmap_offset(pmdp, addr);
-
-	pte_clear_fixmap();
+	pte_t *ptep;
+	ptep = pte_set_fixmap_offset(pmdp, addr);
-		init_pte(pmdp, addr, next, phys, __prot);
+		init_pte(ptep, addr, next, phys, __prot);
+		ptep += pte_index(next) - pte_index(addr);
+
+	pte_clear_fixmap();
-static void init_pmd(pud_t *pudp, unsigned long addr, unsigned long end,
+static void init_pmd(pmd_t *pmdp, unsigned long addr, unsigned long end,
-	pmd_t *pmdp;
-	pmdp = pmd_set_fixmap_offset(pudp, addr);
-
-	pmd_clear_fixmap();
+	pmd_t *pmdp;
+	pmdp = pmd_set_fixmap_offset(pudp, addr);
-		init_pmd(pudp, addr, next, phys, __prot, pgtable_alloc, flags);
+		init_pmd(pmdp, addr, next, phys, __prot, pgtable_alloc, flags);
+		pmdp += pmd_index(next) - pmd_index(addr);
+
+	pmd_clear_fixmap();
```

### File: `arch/arm64/include/asm/pgtable.h`

**Changed lines:**
```diff
-static inline void __set_pte(pte_t *ptep, pte_t pte)
+static inline void __set_pte_nosync(pte_t *ptep, pte_t pte)
+}
+
+static inline void __set_pte(pte_t *ptep, pte_t pte)
+{
+	__set_pte_nosync(ptep, pte);
```

### File: `arch/arm64/mm/mmu.c`

**Changed lines:**
```diff
-		__set_pte(ptep, pfn_pte(__phys_to_pfn(phys), prot));
+		/*
+		 * Required barriers to make this visible to the table walker
+		 * are deferred to the end of alloc_init_cont_pte().
+		 */
+		__set_pte_nosync(ptep, pfn_pte(__phys_to_pfn(phys), prot));
+	/*
+	 * Note: barriers and maintenance necessary to clear the fixmap slot
+	 * ensure that all previous pgtable writes are visible to the table
+	 * walker.
+	 */
```

### File: `arch/arm64/include/asm/pgtable.h`

**Changed lines:**
```diff
+#define p4d_index(addr)		(((addr) >> P4D_SHIFT) & (PTRS_PER_P4D - 1))
+
```

### File: `arch/arm64/mm/mmu.c`

**Changed lines:**
```diff
-	void *ptr;
-	/*
-	 * The FIX_{PGD,PUD,PMD} slots may be in active use, but the FIX_PTE
-	 * slot will be free, so we can (ab)use the FIX_PTE slot to initialise
-	 * any level of table.
-	 */
-	ptr = pte_set_fixmap(phys);
-
-	memset(ptr, 0, PAGE_SIZE);
-
-	/*
-	 * Implicit barriers also ensure the zeroed page is visible to the page
-	 * table walker
-	 */
-	pte_clear_fixmap();
-
+static void init_clear_pgtable(void *table)
+{
+	clear_page(table);
+
+	/* Ensure the zeroing is observed by page table walks. */
+	dsb(ishst);
+}
+
+		ptep = pte_set_fixmap(pte_phys);
+		init_clear_pgtable(ptep);
+		ptep += pte_index(addr);
-		pmd = READ_ONCE(*pmdp);
+	} else {
+		BUG_ON(pmd_bad(pmd));
+		ptep = pte_set_fixmap_offset(pmdp, addr);
-	BUG_ON(pmd_bad(pmd));
-	ptep = pte_set_fixmap_offset(pmdp, addr);
+		pmdp = pmd_set_fixmap(pmd_phys);
+		init_clear_pgtable(pmdp);
+		pmdp += pmd_index(addr);
-		pud = READ_ONCE(*pudp);
+	} else {
+		BUG_ON(pud_bad(pud));
+		pmdp = pmd_set_fixmap_offset(pudp, addr);
-	BUG_ON(pud_bad(pud));
-	pmdp = pmd_set_fixmap_offset(pudp, addr);
+		pudp = pud_set_fixmap(pud_phys);
+		init_clear_pgtable(pudp);
+		pudp += pud_index(addr);
-		p4d = READ_ONCE(*p4dp);
+	} else {
+		BUG_ON(p4d_bad(p4d));
+		pudp = pud_set_fixmap_offset(p4dp, addr);
-	BUG_ON(p4d_bad(p4d));
... (truncated)
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=5a82d69d48c82e89aef44483d2a129f869f3506a

### Commit Message
```
[PATCH] Add linux-next specific files for 20231120

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  371 +++++
 Next/Trees        |  373 +++++
 Next/merge.log    | 3791 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 4536 insertions(+)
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
+origin		98b1cc82c4affc16f5598d4fa14b1858671b2263
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	ada18731a15f4db27a136d0ba0e338b446226a3e
+kbuild-current	ae1eff0349f2e908fc083630e8441ea6dc434dc0
+arc-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+arm-current	2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+arm64-fixes	4785aa8028536c2be656d22c74ec1995b97056f3
+arm-soc-fixes	736a4aad8a9fdcf577ffa33b33df240c67557af8
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	03191fb3db3d2585725bcffe0356d12fcfd27c4c
+powerpc-fixes	644b6025bcaff59737270d812c70302f5a8d4a8f
+s390-fixes	ffc253263a1375a65fa6c9f62a893e9767fbebfa
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		938dbead34cd139c50c5d51cc58e18ef2f1c3d2c
+bpf		76df934c6d5f5c93ba7a0112b1818620ddc10b19
+ipsec		76df934c6d5f5c93ba7a0112b1818620ddc10b19
+netfilter	76df934c6d5f5c93ba7a0112b1818620ddc10b19
+ipvs		a63b6622120cd03a304796dbccb80655b3a21798
+wireless	7a934b5cc3f452df6f9a4903450fc103dee98ee8
+wpan		2d1c882d4434a27a026b98b602f232c7919849c5
+rdma-fixes	bd6da690c27d75cae432c09162d054b34fa2156f
+sound-current	5d639b60971f003d3a9b2b31f8ec73b0718b5d57
+sound-asoc-fixes	3bdaf698a7973156209c00d33b548882784aefe8
+regmap-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+regulator-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+spi-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+pci-current	b85ea95d086471afb4ad062012a4d73cd328fa86
+driver-core.current	b85ea95d086471afb4ad062012a4d73cd328fa86
+tty.current	b85ea95d086471afb4ad062012a4d73cd328fa86
+usb.current	1a229d8690a0f8951fc4aa8b76a7efab0d8de342
+usb-serial-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+phy		0f40d5099cd6d828fd7de6227d3eabe86016724c
+staging.current	b85ea95d086471afb4ad062012a4d73cd328fa86
+iio-fixes	54cf39ec16335dadbe1ba008d8e5e98dae3e26f8
+counter-current	58720809f52779dc0f08e53e54b014209d13eebb
+char-misc.current	b85ea95d086471afb4ad062012a4d73cd328fa86
+soundwire-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+thunderbolt-fixes	480713b1ba8eac4617936f8404da34bda991c30e
+input-current	c1f342f35f820b33390571293498c3e2e9bc77ec
+crypto-current	9aedd10fe38418319bd8ed55dc68a40ec04aaa05
+vfio-fixes	c777b11d34e0f47dbbc4b018ef65ad030f2b283a
+kselftest-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	b85ea95d086471afb4ad062012a4d73cd328fa86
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
+Mon, 20 Nov 2023 10:42:39 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 7475e51b8796 Merge tag 'net-6.7-rc2' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net
+Merging origin/master (98b1cc82c4af Linux 6.7-rc2)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 7475e51b8796..98b1cc82c4af
+Fast-forward (no commit created; -m option ignored)
+ Documentation/arch/x86/boot.rst                    |    2 +-
+ .../devicetree/bindings/ufs/qcom,ufs.yaml          |    2 +
+ MAINTAINERS                                        |   17 +-
+ Makefile                                           |    2 +-
+ arch/parisc/Kconfig                                |    6 +-
+ arch/parisc/include/asm/elf.h                      |   10 +-
+ arch/parisc/include/asm/processor.h                |    2 +
+ arch/parisc/kernel/processor.c                     |    2 +-
+ arch/parisc/kernel/sys_parisc.c                    |    2 +-
+ arch/x86/kernel/acpi/boot.c                        |   34 +-
+ arch/x86/kernel/signal_64.c                        |    6 +-
+ block/blk-mq.c                                     |   75 +-
+ drivers/accel/ivpu/ivpu_pm.c                       |    3 -
+ drivers/gpu/drm/amd/amdgpu/amdgpu.h                |    1 +
+ drivers/gpu/drm/amd/amdgpu/amdgpu_cs.c             |    2 +-
+ drivers/gpu/drm/amd/amdgpu/amdgpu_drv.c            |   10 +
+ drivers/gpu/drm/amd/amdgpu/amdgpu_psp.c            |    5 +
+ drivers/gpu/drm/amd/amdgpu/amdgpu_psp.h            |    1 +
+ drivers/gpu/drm/amd/amdgpu/amdgpu_ras.c            |    2 +-
+ drivers/gpu/drm/amd/amdgpu/amdgpu_uvd.c            |    1 +
+ drivers/gpu/drm/amd/amdgpu/amdgpu_vce.c            |    1 +
+ drivers/gpu/drm/amd/amdgpu/gmc_v10_0.c             |    2 +-
+ drivers/gpu/drm/amd/amdgpu/gmc_v11_0.c             |    5 +-
+ drivers/gpu/drm/amd/amdgpu/gmc_v9_0.c              |    7 +-
+ drivers/gpu/drm/amd/amdgpu/mmhub_v1_8.c            |    6 +-
+ drivers/gpu/drm/amd/display/amdgpu_dm/amdgpu_dm.c  |   24 +-
+ .../drm/amd/display/amdgpu_dm/amdgpu_dm_helpers.c  |    5 +-
+ .../amd/display/amdgpu_dm/amdgpu_dm_mst_types.c    |   29 +-
+ .../amd/display/dc/clk_mgr/dcn35/dcn35_clk_mgr.c   |   18 +-
+ drivers/gpu/drm/amd/display/dc/core/dc.c           |    6 +-
+ drivers/gpu/drm/amd/display/dc/core/dc_resource.c  |    3 +
+ drivers/gpu/drm/amd/display/dc/dc_dmub_srv.c       |   10 +-
+ drivers/gpu/drm/amd/display/dc/dc_types.h          |    1 +
+ .../display/dc/dcn35/dcn35_dio_stream_encoder.c    |   10 +-
+ .../gpu/drm/amd/display/dc/link/link_detection.c   |    3 +
+ drivers/gpu/drm/amd/display/dmub/dmub_srv.h        |   22 +-
+ drivers/gpu/drm/amd/display/dmub/src/dmub_srv.c    |   50 +-
+ .../amd/pm/swsmu/inc/pmfw_if/smu_v13_0_6_pmfw.h    |   10 +-
+ .../gpu/drm/amd/pm/swsmu/smu13/smu_v13_0_6_ppt.c   |   10 +-
+ drivers/gpu/drm/drm_panel_orientation_quirks.c     |    6 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20231120
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=55cb5f43689d7a9ea5bf35ef050f12334f197347

### Commit Message
```
[PATCH] ring-buffer: Fix slowpath of interrupted event

To synchronize the timestamps with the ring buffer reservation, there are
two timestamps that are saved in the buffer meta data.

1. before_stamp
2. write_stamp

When the two are equal, the write_stamp is considered valid, as in, it may
be used to calculate the delta of the next event as the write_stamp is the
timestamp of the previous reserved event on the buffer.

This is done by the following:

 /*A*/	w = current position on the ring buffer
	before = before_stamp
	after = write_stamp
	ts = read current timestamp

	if (before != after) {
		write_stamp is not valid, force adding an absolute
		timestamp.
	}

 /*B*/	before_stamp = ts

 /*C*/	write = local_add_return(event length, position on ring buffer)

	if (w == write - event length) {
		/* Nothing interrupted between A and C */
 /*E*/		write_stamp = ts;
		delta = ts - after
		/*
		 * If nothing interrupted again,
		 * before_stamp == write_stamp and write_stamp
		 * can be used to calculate the delta for
		 * events that come in after this one.
		 */
	} else {

		/*
		 * The slow path!
		 * Was interrupted between A and C.
		 */

This is the place that there's a bug. We currently have:

		after = write_stamp
		ts = read current timestamp

 /*F*/		if (write == current position on the ring buffer &&
		    after < ts && cmpxchg(write_stamp, after, ts)) {

			delta = ts - after;

		} else {
			delta = 0;
		}

The assumption is that if the current position on the ring buffer hasn't
moved between C and F, then it also was not interrupted, and that the last
event written has a timestamp that matches the write_stamp. That is the
write_stamp is valid.

But this may not be the case:

If a task context event was interrupted by softirq between B and C.

And the softirq wrote an event that got interrupted by a hard irq between
C and E.

and the hard irq wrote an event (does not need to be interrupted)

We have:

 /*B*/ before_stamp = ts of normal context

   ---> interru
```

### File: `kernel/trace/ring_buffer.c`

**Changed lines:**
```diff
-static bool rb_time_cmpxchg(rb_time_t *t, u64 expect, u64 set)
-{
-	unsigned long cnt, top, bottom, msb;
-	unsigned long cnt2, top2, bottom2, msb2;
-	u64 val;
-
-	/* Any interruptions in this function should cause a failure */
-	cnt = local_read(&t->cnt);
-
-	/* The cmpxchg always fails if it interrupted an update */
-	 if (!__rb_time_read(t, &val, &cnt2))
-		 return false;
-
-	 if (val != expect)
-		 return false;
-
-	 if ((cnt & 3) != cnt2)
-		 return false;
-
-	 cnt2 = cnt + 1;
-
-	 rb_time_split(val, &top, &bottom, &msb);
-	 msb = rb_time_val_cnt(msb, cnt);
-	 top = rb_time_val_cnt(top, cnt);
-	 bottom = rb_time_val_cnt(bottom, cnt);
-
-	 rb_time_split(set, &top2, &bottom2, &msb2);
-	 msb2 = rb_time_val_cnt(msb2, cnt);
-	 top2 = rb_time_val_cnt(top2, cnt2);
-	 bottom2 = rb_time_val_cnt(bottom2, cnt2);
-
-	if (!rb_time_read_cmpxchg(&t->cnt, cnt, cnt2))
-		return false;
-	if (!rb_time_read_cmpxchg(&t->msb, msb, msb2))
-		return false;
-	if (!rb_time_read_cmpxchg(&t->top, top, top2))
-		return false;
-	if (!rb_time_read_cmpxchg(&t->bottom, bottom, bottom2))
-		return false;
-	return true;
-}
-
-
-static bool rb_time_cmpxchg(rb_time_t *t, u64 expect, u64 set)
-{
-	return local64_try_cmpxchg(&t->time, &expect, set);
-}
-		a_ok = rb_time_read(&cpu_buffer->write_stamp, &info->after);
-		/* Was interrupted before here, write_stamp must be valid */
+
... (truncated)
```

## Section 9
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=596764183be8ebb13352b281a442a1f1151c9b06

### Commit Message
```
[PATCH] Add linux-next specific files for 20240129

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  368 ++++
 Next/Trees        |  370 ++++
 Next/merge.log    | 4580 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5319 insertions(+)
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
+origin		4854cf9c61d060209d2b431f4a787f6952967022
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	fba99235aca2d0d75b03d2c4eea6eb69e78ee1ab
+kbuild-current	10a73af988802b8d50f1745a3c0a15ff7ed13d2b
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	3c0696076aad60a2f04c019761921954579e1b0e
+arm-soc-fixes	0d1d824a4ac102db35bc8524a8be97ada8ad37ab
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	18f14afe281648e31ed35c9ad2fcb724c4838ad9
+s390-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		62b4248105353e7d1debd30ca5c57ec5e5f28e35
+bpf		62b4248105353e7d1debd30ca5c57ec5e5f28e35
+ipsec		983a73da1f996faee9997149eb05b12fa7bd8cbf
+netfilter	a2933a8759a62269754e54733d993b19de870e84
+ipvs		b29be0ca8e816119ccdf95cc7d7c7be9bde005f1
+wireless	1b023d475ae928f3036cefee9ea0a499af1d8900
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	80dde187f734cf9ccf988d5c2ef1a46b990660fd
+sound-current	eeca59a6e8e610e593d17e12f67324c615ec5ef2
+sound-asoc-fixes	7c70825d1603001e09907b383ed5d1bd283d61a0
+regmap-fixes	8b921545ddc68c960f86699af906b6c6f361f16c
+regulator-fixes	a67e1f0bd4564b485e0f0c3ed7f6bf17688be268
+spi-fixes	8c2ae772fe08e33f3d7a83849e85539320701abd
+pci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+driver-core.current	6613476e225e090cc9aad49be7fa504e290dd33d
+tty.current	b35f8dbbce818b02c730dc85133dc7754266e084
+usb.current	f2e5d3de7e1fbf24483e7f996e519b3ebc3935a1
+usb-serial-fixes	610a9b8f49fbcf1100716370d3b5f6f884a2835a
+phy		4e4a1183f281d95fbb6caf28d670775d13264beb
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	6f6c72acddf4357fcc83593c20ef9064fb42db92
+counter-current	6613476e225e090cc9aad49be7fa504e290dd33d
+char-misc.current	6613476e225e090cc9aad49be7fa504e290dd33d
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+input-current	180a8f12c21f41740fee09ca7f7aa98ff5bb99f8
+crypto-current	c5a2f74db71a849f3a60bc153d684d6d28a0c665
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	93ffe3f1e97da3657451004145e767f88ca218c6
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	0650006a93a2ce3b57f86e7f000347d9ae7737ef
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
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
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 29 Jan 2024 08:44:37 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at cf10015a24f3 Merge tag 'execve-v6.8-rc2' of git://git.kernel.org/pub/scm/linux/kernel/git/kees/linux
+Merging origin/master (4854cf9c61d0 Merge tag 'mips-fixes_6.8_1' of git://git.kernel.org/pub/scm/linux/kernel/git/mips/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating cf10015a24f3..4854cf9c61d0
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-platform-silicom   |   1 +
+ Documentation/accel/introduction.rst               |   4 +-
+ Documentation/admin-guide/kernel-parameters.rst    |   5 -
+ .../admin-guide/kernel-per-CPU-kthreads.rst        |  16 +-
+ .../display/samsung/samsung,exynos-mixer.yaml      |   6 +-
+ .../devicetree/bindings/media/cnm,wave521c.yaml    |   4 +-
+ Documentation/filesystems/overlayfs.rst            |  16 +-
+ Documentation/sphinx/templates/kernel-toc.html     |   4 +-
+ MAINTAINERS                                        |  11 +-
+ .../dts/aspeed/aspeed-bmc-facebook-bletchley.dts   |   4 +-
+ .../dts/aspeed/aspeed-bmc-facebook-wedge400.dts    |   4 +-
+ arch/arm/boot/dts/aspeed/aspeed-bmc-opp-tacoma.dts |   2 +-
+ .../dts/aspeed/ast2600-facebook-netbmc-common.dtsi |   4 +-
+ .../arm/boot/dts/nxp/imx/imx6ull-phytec-tauri.dtsi |   2 +-
+ .../boot/dts/nxp/imx/imx7d-flex-concentrator.dts   |   2 +-
+ arch/arm/boot/dts/samsung/exynos4212-tab3.dtsi     |   1 +
+ .../dts/ti/omap/am335x-moxa-uc-2100-common.dtsi    |   2 +-
+ arch/arm64/boot/dts/exynos/google/gs101.dtsi       |   2 +-
+ .../boot/dts/freescale/imx8mm-phygate-tauri-l.dts  |   2 +-
+ .../boot/dts/freescale/imx8mm-venice-gw72xx.dtsi   |   2 +-
+ .../boot/dts/freescale/imx8mm-venice-gw73xx.dtsi   |   2 +-
+ .../arm64/boot/dts/freescale/imx8mp-beacon-kit.dts |   2 +-
+ .../boot/dts/freescale/imx8mp-venice-gw72xx.dtsi   |   2 +-
+ .../boot/dts/freescale/imx8mp-venice-gw73xx.dtsi   |   2 +-
+ .../boot/dts/freescale/imx8mp-venice-gw74xx.dts    |   2 +-
+ .../dts/freescale/imx8mq-kontron-pitx-imx8m.dts    |   2 +-
+ arch/arm64/boot/dts/mediatek/mt8183-kukui.dtsi     |   2 +-
+ arch/arm64/boot/dts/mediatek/mt8192-asurada.dtsi   |   2 +-
+ arch/arm64/boot/dts/rockchip/rk3399-gru-bob.dts    |   2 +-
+ .../boot/dts/rockchip/rk3399-gru-scarlet.dtsi      |   2 +-
+ arch/loongarch/include/asm/kvm_vcpu.h              |   4 +-
+ arch/loongarch/kernel/smp.c                        |   1 -
+ arch/loongarch/kvm/mmu.c                           |   4 +-
+ arch/loongarch/mm/tlb.c                            |  16 +-
+ arch/mips/alchemy/common/prom.c                    |   1 +
+ arch/mips/alchemy/common/setup.c                   |   4 +-
+ arch/mips/bcm63xx/boards/board_bcm963xx.c          |   2 +-
+ arch/mips/bcm63xx/dev-rng.c                        |   2 +-
+ arch/mips/bcm63xx/dev-uart.c                       |   1 +
+ arch/mips/bcm63xx/dev-wdt.c                        |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240129
```

## Section 10
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=acdab4cb4ba7e5f94d2b422ebd7bf4bf68178fb2

### Commit Message
```
[PATCH] Revert "tty: n_gsm: avoid call of sleeping functions from
 atomic context"

This reverts commit 902e02ea9385373ce4b142576eef41c642703955.

The above commit is reverted as the usage of tx_mutex seems not to solve
the problem described in 902e02ea9385 ("tty: n_gsm: avoid call of sleeping
functions from atomic context") and just moves the bug to another place.

Signed-off-by: Fedor Pchelkin <pchelkin@ispras.ru>
Signed-off-by: Alexey Khoroshilov <khoroshilov@ispras.ru>
Reviewed-by: Daniel Starke <daniel.starke@siemens.com>
Link: https://lore.kernel.org/r/20221008110221.13645-2-pchelkin@ispras.ru
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/tty/n_gsm.c | 53 +++++++++++++++++++++++++--------------------
 1 file changed, 29 insertions(+), 24 deletions(-)
```

### File: `drivers/tty/n_gsm.c`

**Changed lines:**
```diff
-	struct mutex tx_mutex;
+	spinlock_t tx_lock;
+	unsigned long flags;
-	mutex_lock(&gsm->tx_mutex);
+	spin_lock_irqsave(&gsm->tx_lock, flags);
-	mutex_unlock(&gsm->tx_mutex);
+	spin_unlock_irqrestore(&gsm->tx_lock, flags);
-	mutex_lock(&gsm->tx_mutex);
+	spin_lock_irqsave(&gsm->tx_lock, flags);
-	mutex_unlock(&gsm->tx_mutex);
+	spin_unlock_irqrestore(&gsm->tx_lock, flags);
-	mutex_lock(&dlci->gsm->tx_mutex);
+	unsigned long flags;
+	spin_lock_irqsave(&dlci->gsm->tx_lock, flags);
-	mutex_unlock(&dlci->gsm->tx_mutex);
+	spin_unlock_irqrestore(&dlci->gsm->tx_lock, flags);
- *	Caller must hold the tx_mutex of the mux.
+ *	Caller must hold the tx_lock of the mux.
- *	Caller must hold the tx_mutex of the mux.
+ *	Caller must hold the tx_lock of the mux.
-	/* dlci->skb is locked by tx_mutex */
+	/* dlci->skb is locked by tx_lock */
- *	Caller must hold the tx_mutex of the mux.
+ *	Caller must hold the tx_lock of the mux.
+	unsigned long flags;
-	mutex_lock(&dlci->gsm->tx_mutex);
+	spin_lock_irqsave(&dlci->gsm->tx_lock, flags);
-	mutex_unlock(&dlci->gsm->tx_mutex);
+	spin_unlock_irqrestore(&dlci->gsm->tx_lock, flags);
+	unsigned long flags;
-	mutex_lock(&gsm->tx_mutex);
+	spin_lock_irqsave(&gsm->tx_lock, flags);
-	mutex_unlock(&gsm->tx_mutex);
+	spin_unlock_irqrestore(&gsm->tx_lock, flags);
-	mutex_destroy(&gsm->tx_mutex);
-	mutex_init(&gsm->tx_mutex);
+	spin_lock_init(&gsm->tx_lock);
-		mutex_destroy(&gsm->tx_mutex);
+	unsigned long flags;
-	mutex_lock(&gsm->tx_mutex);
+	spin_lock_irqsave(&gsm->tx_lock, flags);
-	mutex_unlock(&gsm->tx_mutex);
+	spin_unlock_irqrestore(&gsm->tx_lock, flags);
+	unsigned long flags;
-	mutex_lock(&gsm->tx_mutex);
+	spin_lock_irqsave(&gsm->tx_lock, flags);
-	mutex_unlock(&gsm->tx_mutex);
+	spin_unlock_irqrestore(&gsm->tx_lock, flags);
+	unsigned long flags;
-	mutex_lock(&gsm->tx_mutex);
... (truncated)
```
