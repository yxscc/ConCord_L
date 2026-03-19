# Patch Context: SYZBOT-9ba7a8cdae0440ed

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9b2ffa6148b1e4468d08f7e0e7e371c43cac9ffe

### Commit Message
```
[PATCH 1/5] mtd: rawnand: fix double free in
 atmel_pmecc_create_user()

The "user" pointer was converted from being allocated with kzalloc() to
being allocated by devm_kzalloc().  Calling kfree(user) will lead to a
double free.

Fixes: 6d734f1bfc33 ("mtd: rawnand: atmel: Fix possible memory leak")
Signed-off-by: Dan Carpenter <dan.carpenter@linaro.org>
Signed-off-by: Miquel Raynal <miquel.raynal@bootlin.com>
---
 drivers/mtd/nand/raw/atmel/pmecc.c | 4 +---
 1 file changed, 1 insertion(+), 3 deletions(-)
```

### File: `drivers/mtd/nand/raw/atmel/pmecc.c`

**Changed lines:**
```diff
-	if (IS_ERR(gf_tables)) {
-		kfree(user);
+	if (IS_ERR(gf_tables))
-	}
```

### File: `drivers/mtd/nand/raw/diskonchip.c`

**Changed lines:**
```diff
-			parts[0].size = mtd->erasesize * ip->firstUnit;
+			parts[0].size = (uint64_t)mtd->erasesize * ip->firstUnit;
```

### File: `drivers/mtd/nand/raw/arasan-nand-controller.c`

**Changed lines:**
```diff
-	if (nfc->cs_array && nfc->ncs > 2) {
-		if (!nfc->cs_array[0] && !nfc->cs_array[1]) {
+	if (nfc->cs_array) {
+		if (nfc->ncs > 2 && !nfc->cs_array[0] && !nfc->cs_array[1]) {
```

### File: `drivers/mtd/nand/raw/arasan-nand-controller.c`

**Changed lines:**
```diff
+	int i;
+	for (i = 0; i < nfc->ncs; i++) {
+		if (nfc->cs_array[i]) {
+			gpiod_put(nfc->cs_array[i]);
+		}
+	}
+
```

### File: `drivers/mtd/nand/raw/omap2.c`

**Changed lines:**
```diff
+ * @chip: NAND chip
+ * @buf: output buffer where NAND data is placed into
+ * @len: length of transfer
+ * @force_8bit: force 8-bit transfers
+ * @chip: NAND chip
+ * @buf: input buffer that is sent to NAND
+ * @len: length of transfer
+ * @force_8bit: force 8-bit transfers
+ * @chip: NAND chip
+ * @buf: output buffer where NAND data is placed into
+ * @len: length of transfer
+ * @force_8bit: force 8-bit transfers
+ * @chip: NAND chip
+ * @buf: input buffer that is sent to NAND
+ * @len: length of transfer
+ * @force_8bit: force 8-bit transfers
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de79583ffe794663c53b77f97be814522d4edc4f

### Commit Message
```
[PATCH] iio: core: add accessors 'masklength'

'masklength' is supposed to be an IIO private member. However, drivers
(often in trigger handlers) need to access it to iterate over the
enabled channels for example (there are other reasons). Hence, a couple
of new accessors are being added:

 * iio_for_each_active_channel() - Iterates over the active channels;
 * iio_get_masklength() - Get length of the channels mask.

The goal of these new accessors is to annotate 'masklength' as private
as soon as all drivers accessing it are converted to use the new
helpers.

Signed-off-by: Nuno Sa <nuno.sa@analog.com>
Reviewed-by: Alexandru Ardelean <aardelean@baylibre.com>
Link: https://patch.msgid.link/20240702-dev-iio-masklength-private-v1-1-98193bf536a6@analog.com
Signed-off-by: Jonathan Cameron <Jonathan.Cameron@huawei.com>
---
 include/linux/iio/iio.h | 18 ++++++++++++++++++
 1 file changed, 18 insertions(+)
```

### File: `include/linux/iio/iio.h`

**Changed lines:**
```diff
+/**
+ * iio_get_masklength - Get length of the channels mask
+ * @indio_dev: the IIO device to get the masklength for
+ */
+static inline unsigned int iio_get_masklength(const struct iio_dev *indio_dev)
+{
+	return indio_dev->masklength;
+}
+
+/**
+ * iio_for_each_active_channel - Iterated over active channels
+ * @indio_dev: the IIO device
+ * @chan: Holds the index of the enabled channel
+ */
+#define iio_for_each_active_channel(indio_dev, chan) \
+	for_each_set_bit((chan), (indio_dev)->active_scan_mask, \
+			 iio_get_masklength(indio_dev))
+
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7ec462100ef9142344ddbf86f2c3008b97acddbe

### Commit Message
```
[PATCH 1/3] parisc: get rid of private asm/unaligned.h

Declarations local to arch/*/kernel/*.c are better off *not* in a public
header - arch/parisc/kernel/unaligned.h is just fine for those
bits.

With that done parisc asm/unaligned.h is reduced to include
of asm-generic/unaligned.h and can be removed - unaligned.h is in
mandatory-y in include/asm-generic/Kbuild.

Acked-by: Helge Deller <deller@gmx.de>
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 arch/parisc/include/asm/unaligned.h | 11 -----------
 arch/parisc/kernel/traps.c          |  2 ++
 arch/parisc/kernel/unaligned.c      |  1 +
 arch/parisc/kernel/unaligned.h      |  3 +++
 4 files changed, 6 insertions(+), 11 deletions(-)
 delete mode 100644 arch/parisc/include/asm/unaligned.h
 create mode 100644 arch/parisc/kernel/unaligned.h
```

### File: `arch/parisc/include/asm/unaligned.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0 */
-#ifndef _ASM_PARISC_UNALIGNED_H
-#define _ASM_PARISC_UNALIGNED_H
-
-#include <asm-generic/unaligned.h>
-
-struct pt_regs;
-void handle_unaligned(struct pt_regs *regs);
-int check_unaligned(struct pt_regs *regs);
-
-#endif /* _ASM_PARISC_UNALIGNED_H */
```

### File: `arch/parisc/kernel/traps.c`

**Changed lines:**
```diff
+#include "unaligned.h"
+
```

### File: `arch/parisc/kernel/unaligned.c`

**Changed lines:**
```diff
+#include "unaligned.h"
```

### File: `arch/parisc/kernel/unaligned.h`

**Changed lines:**
```diff
+struct pt_regs;
+void handle_unaligned(struct pt_regs *regs);
+int check_unaligned(struct pt_regs *regs);
- it relied upon the users having pulled asm/unaligned.h before asm/mmu.h
```

### File: `arch/arc/include/asm/mmu.h`

**Changed lines:**
```diff
+struct pt_regs;
```

### File: `arch/arc/include/asm/unaligned.h`

**Changed lines:**
```diff
-/* SPDX-License-Identifier: GPL-2.0-only */
-/*
- * Copyright (C) 2004, 2007-2010, 2011-2012 Synopsys, Inc. (www.synopsys.com)
- */
-
-#ifndef _ASM_ARC_UNALIGNED_H
-#define _ASM_ARC_UNALIGNED_H
-
-/* ARC700 can't handle unaligned Data accesses. */
-
-#include <asm-generic/unaligned.h>
-#include <asm/ptrace.h>
-
-#ifdef CONFIG_ARC_EMUL_UNALIGNED
-int misaligned_fixup(unsigned long address, struct pt_regs *regs,
-		     struct callee_regs *cregs);
-#else
-static inline int
-misaligned_fixup(unsigned long address, struct pt_regs *regs,
-		 struct callee_regs *cregs)
-{
-	/* Not fixed */
-	return 1;
-}
-#endif
-
-#endif /* _ASM_ARC_UNALIGNED_H */
```

### File: `arch/arc/kernel/traps.c`

**Changed lines:**
```diff
+#include "unaligned.h"
```

### File: `arch/arc/kernel/unaligned.c`

**Changed lines:**
```diff
+#include "unaligned.h"
```

### File: `arch/arc/kernel/unaligned.h`

**Changed lines:**
```diff
+struct pt_regs;
+struct callee_regs;
+
+#ifdef CONFIG_ARC_EMUL_UNALIGNED
+int misaligned_fixup(unsigned long address, struct pt_regs *regs,
+		     struct callee_regs *cregs);
+#else
+static inline int
+misaligned_fixup(unsigned long address, struct pt_regs *regs,
+		 struct callee_regs *cregs)
+{
+	/* Not fixed */
+	return 1;
+}
+#endif
+
```

### File: `Documentation/arch/arm/mem_alignment.rst`

**Changed lines:**
```diff
-are better to use the macros provided by include/asm/unaligned.h.  The
+are better to use the macros provided by include/linux/unaligned.h.  The
```

### File: `Documentation/core-api/unaligned-memory-access.rst`

**Changed lines:**
```diff
-put_unaligned() macros provided by the <asm/unaligned.h> header file.
+put_unaligned() macros provided by the <linux/unaligned.h> header file.
```

### File: `Documentation/translations/zh_CN/core-api/unaligned-memory-access.rst`

**Changed lines:**
```diff
-避免非对齐访问的最简单方法是使用<asm/unaligned.h>头文件提供的get_unaligned()和
+避免非对齐访问的最简单方法是使用<linux/unaligned.h>头文件提供的get_unaligned()和
```

### File: `arch/alpha/kernel/traps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arc/include/asm/io.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arc/kernel/traps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arc/kernel/unwind.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/aes-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/crc32-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/ghash-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/poly1305-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/crypto/sha2-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/include/asm/uaccess.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm/mm/alignment.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/aes-ce-ccm-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/aes-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/ghash-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/poly1305-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha1-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha2-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha3-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sha512-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sm3-ce-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/arm64/crypto/sm3-neon-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/loongarch/crypto/crc32-loongarch.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/microblaze/include/asm/flat.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/mips/boot/compressed/decompress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/mips/crypto/crc32-mips.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/mips/crypto/poly1305-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/nios2/kernel/misaligned.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/parisc/boot/compressed/misc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/parisc/kernel/traps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/parisc/kernel/unaligned.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/powerpc/crypto/aes-gcm-p10-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/powerpc/crypto/poly1305-p10-glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/powerpc/platforms/pseries/papr_scm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sh/include/asm/flat.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sh/kernel/dwarf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sh/kernel/module.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/sparc/crypto/crc32c_glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/um/drivers/virt-pci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/um/include/asm/uaccess.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/x86/crypto/camellia_glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/x86/crypto/ghash-clmulni-intel_glue.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `arch/x86/lib/insn.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h> /* __ignore_sync_check__ */
+#include <linux/unaligned.h> /* __ignore_sync_check__ */
```

### File: `arch/xtensa/include/asm/flat.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `block/partitions/ldm.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `block/partitions/msdos.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `block/t10-pi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/aes_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/blake2b_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/blowfish_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/camellia_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/cast5_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/cast6_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/chacha_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/crc32_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/crc32c_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/crc64_rocksoft_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/ecc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/michael_mic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/nhpoly1305.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/poly1305_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/polyval-generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/serpent_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sha256_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sha3_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sha512_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm3_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/sm4_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/twofish_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/vmac.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `crypto/xxhash_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/apei/apei-base.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/apei/einj-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/battery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/acpi/cppc_acpi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ata/libata-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ata/libata-sata.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ata/libata-scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/auxdisplay/ht16k33.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/base/regmap/regmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/aoe/aoecmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/aoe/aoenet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/drbd/drbd_nl.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/block/pktcdvd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/ath3k.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btbcm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btintel.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btintel_pcie.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btmtk.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btmtksdio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btmtkuart.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btnxpuart.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btrsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btrtl.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/btusb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/h4_recv.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_bcm4377.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_bcsp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_h4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_nokia.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_qca.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/bluetooth/hci_vhci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/char/tpm/tpm2-sessions.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/char/tpm/tpm2-space.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/clk/clk-si5341.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/comedi/drivers/usbduxsigma.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/counter/104-quad-8.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/counter/i8254.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cpufreq/cppc_cpufreq.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/allwinner/sun4i-ss/sun4i-ss-hash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/caam/caamalg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/caam/caamalg_qi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/caam/caamalg_qi2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/inside-secure/safexcel_cipher.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/rockchip/rk3288_crypto_ahash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/crypto/stm32/stm32-crc32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/core/mbox.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/core/trace.h`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/pci.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/pmem.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/cxl/security.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firewire/net.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/arm_scmi/common.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/arm_scmi/protocols.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/dmi_scan.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/fdtparams.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/libstub/riscv-stub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/libstub/riscv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/firmware/efi/libstub/zboot.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/fpga/microchip-spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/fsi/fsi-occ.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/amd/amdgpu/atom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/cadence/cdns-mhdp8546-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/cadence/cdns-mhdp8546-hdcp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/samsung-dsim.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/sil-sii8620.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/tc358775.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/bridge/ti-sn65dsi86.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/i915/display/intel_dsi_vbt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/nouveau/include/nvif/os.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/radeon/atom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/gpu/drm/udl/udl_transfer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/greybus/es2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/greybus/gb-beagleplay.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-alps.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-goodix-spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-google-hammer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-kye.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-letsketch.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-logitech-dj.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-logitech-hidpp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-nintendo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-playstation.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-sony.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-uclogic-params.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/hid-uclogic-rdesc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/i2c-hid/i2c-hid-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/surface-hid/surface_hid.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/surface-hid/surface_hid_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/surface-hid/surface_kbd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/usbhid/hid-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hid/wacom.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/adt7310.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/aquacomputer_d5next.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/asus-ec-sensors.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/asus_rog_ryujin.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/dell-smm-hwmon.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/gigabyte_waterforce.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/nzxt-kraken2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/nzxt-kraken3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/nzxt-smart2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/occ/common.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/hwmon/occ/p8_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/i2c/busses/i2c-nvidia-gpu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/adxl355_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/adxl367.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/adxl380.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/bma400_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/bmi088-accel-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/dmard09.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/accel/sca3300.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ad4130.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ad_sigma_delta.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/axp20x_adc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/intel_mrfld_adc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ltc2497.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/max11100.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/max11410.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/mcp3422.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/mcp3911.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/mt6360-adc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/pac1921.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/pac1934.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/qcom-spmi-rradc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-ads124s08.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-ads1298.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-ads131e08.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/adc/ti-tsc2046.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/addac/ad74115.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/addac/ad74413r.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/amplifiers/ada4250.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/cdc/ad7746.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/bme680_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/pms7003.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/scd30_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/scd30_serial.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/scd4x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/chemical/sps30_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/common/st_sensors/st_sensors_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad3552r.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5064.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5446.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5449.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5593r.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5624r_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad5766.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ad7293.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/ltc2632.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/dac/mcp4821.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/adf4377.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/admv1013.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/admv1014.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/admv4420.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/frequency/adrf6780.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/gyro/adis16130.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/health/afe4403.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/humidity/ens210.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/humidity/hdc3020.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/imu/adis.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/imu/bmi323/bmi323_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/apds9306.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/gp2ap020a00f.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/ltr390.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/ltrf216a.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/si1133.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/tsl2591.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/light/zopt2201.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/magnetometer/rm3100-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/magnetometer/yamaha-yas530.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/bmp280-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/dlhl60d.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/hp206c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/hsc030pa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/mprls0025pa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/ms5611_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/ms5611_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/sdp500.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/st_pressure_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/pressure/zpa2326.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/aw96103.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/cros_ec_mkbp_proximity.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/hx9023s.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/proximity/irsd200.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/temperature/ltc2983.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/temperature/max31856.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/iio/temperature/max31865.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/adafruit-seesaw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/adc-joystick.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/iforce/iforce-main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/iforce/iforce-packets.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/joystick/spaceball.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/keyboard/applespi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/keyboard/cros_ec_keyb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/misc/ims-pcu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/misc/iqs7222.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/cyapa_gen3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/cyapa_gen5.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/cyapa_gen6.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/elan_i2c_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/elan_i2c_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/mouse/elantech.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/rmi4/rmi_f01.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/rmi4/rmi_f34.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/rmi4/rmi_f34v7.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/tablet/aiptek.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/tablet/kbtab.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/ads7846.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/atmel_mxt_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/chipone_icn8505.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/cy8ctma140.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/cyttsp5.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/edt-ft5x06.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/eeti_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/elants_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/exc3000.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/goodix.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/goodix_berlin_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/goodix_berlin_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/hideep.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/hycon-hy46xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/hynitron_cstxxx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/ili210x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/ilitek_ts_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/iqs5xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/iqs7211.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/melfas_mip4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/novatek-nvt-ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/pixcir_i2c_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/raydium_i2c_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/s6sy761.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/silead.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/sis_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/surface3_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/wacom_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/wdt87xx_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/zet6223.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/input/touchscreen/zforce_ts.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/isdn/hardware/mISDN/avmfritz.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/leds/rgb/leds-mt6370-rgb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/macintosh/adb-iop.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/md/dm-crypt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/md/dm-vdo/murmurhash3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/md/dm-vdo/numeric.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/dvb-frontends/mxl5xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ccs/ccs-reg-access.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/hi556.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/hi846.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/hi847.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx208.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx258.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx290.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx319.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx334.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx335.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx355.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/imx412.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ir-kbd-i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/og01a1b.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov01a10.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov08x40.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov2740.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov5670.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov5675.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov8856.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov8858.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov9282.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/ov9734.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/thp7312.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/i2c/vgxy61.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/pci/bt8xx/bttv-cards.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/chips-media/coda/coda-jpeg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/renesas/rcar_jpu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/hantro_g1_mpeg2_dec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/hantro_h1_jpeg_enc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/rockchip_vpu2_hw_jpeg_enc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/platform/verisilicon/rockchip_vpu2_hw_mpeg2_dec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/radio/radio-raremono.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/radio/si470x/radio-si470x.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/rc/ir_toy.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/rc/redrat3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/tuners/xc2028.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/tuners/xc4000.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/usb/dvb-usb/m920x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/usb/uvc/uvc_driver.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/usb/uvc/uvc_video.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/v4l2-core/v4l2-cci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/media/v4l2-core/v4l2-jpeg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/memstick/host/rtsx_usb_ms.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/gateworks-gsc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/iqs62x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/ntxec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/rave-sp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mfd/si476x-cmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/altera-stapl/altera.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/bcm-vk/bcm_vk_sg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/cardreader/rtsx_pcr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/lattice-ecp3-config.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/mei/platform-vsc.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/misc/mei/vsc-fw-loader.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/atmel-mci.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/mmc_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/mvsdio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/rtsx_pci_sdmmc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mmc/host/rtsx_usb_sdmmc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mtd/nand/raw/intel-nand-controller.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/mtd/nand/raw/marvell_nand.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-regmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-ring.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/spi/mcp251xfd/mcp251xfd-tx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/etas_es58x/es581_4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/etas_es58x/es58x_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/etas_es58x/es58x_fd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/f81604.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/mcba_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/can/usb/peak_usb/pcan_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/dsa/b53/b53_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/dsa/microchip/ksz_spi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/adi/adin1110.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp_ethtool.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/broadcom/genet/bcmgenet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/de2104x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/tulip.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/dec/tulip/tulip_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/freescale/enetc/enetc_pf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/intel/e100.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/intel/ice/ice_fw_update.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/mediatek/mtk_wed_mcu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/meta/fbnic/fbnic_devlink.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/crypto/ipsec.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp6000_pcie.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_cppcore.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_cpplib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_hwinfo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_nsp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/netronome/nfp/nfpcore/nfp_rtsym.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/packetengines/hamachi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/packetengines/yellowfin.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/realtek/r8169_main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ethernet/smsc/smsc9420.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ieee802154/cc2520.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/mctp/mctp-i3c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/air_en8811h.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/aquantia/aquantia_firmware.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/bcm-phy-ptp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/phy/mscc/mscc_ptp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_async.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_deflate.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_mppe.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/ppp/ppp_synctty.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/slip/slhc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/usb/net1080.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/usb/sierra_net.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/base.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/mac80211-ops.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/pcu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/phy.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath5k/reset.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath6kl/htc_mbox.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/ar9003_eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/debug.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/eeprom_4k.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/eeprom_9287.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/eeprom_def.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/hif_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/ath9k/hw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/carl9170/mac.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/hw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/ath/key.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/b43/main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/b43legacy/main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/fweh.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/pcie.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/sdio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/broadcom/brcm80211/brcmfmac/xtlv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlegacy/3945.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlegacy/4965.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlwifi/dvm/led.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlwifi/dvm/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/intel/iwlwifi/mvm/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/marvell/libertas/cfg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/marvell/libertas/cmdresp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/marvell/mwifiex/cmdevt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt76/mt76x0/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt76/mt76x02_eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt76/mt76x2/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt7601u/dma.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/mediatek/mt7601u/eeprom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/purelifi/plfxlc/usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/net/wireless/zydas/zd1211rw/zd_usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/nfcmrvl/fw_dnld.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/nxp-nci/firmware.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/nxp-nci/i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nfc/pn544/i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/common/auth.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/auth.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/hwmon.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/pr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/rdma.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/host/trace.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/admin-cmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/auth.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/rdma.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/nvme/target/trace.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/pci/vpd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/pcmcia/cistpl.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/peci/controller/peci-aspeed.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/peci/request.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/arm64/acer-aspire1-ec.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/chrome/cros_ec_proto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/chrome/cros_ec_proto_test.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/chrome/wilco_ec/properties.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/cznic/turris-omnia-mcu-gpio.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/cznic/turris-omnia-mcu.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_msgb.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_packet_layer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_parser.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/ssh_request_layer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/aggregator/trace.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface3_power.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface_acpi_notify.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface_aggregator_tabletsw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/surface/surface_platform_profile.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/asus-tf103c-dock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/dell/dell-wmi-ddv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/msi-wmi-platform.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/platform/x86/quickstart.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/axp288_fuel_gauge.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/bq27xxx_battery_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/cros_peripheral_charger.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/max1720x_battery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/rk817_charger.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/surface_battery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/power/supply/surface_charger.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ptp/ptp_clockmatrix.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ptp/ptp_fc3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/rtc/rtc-max31335.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/rtc/rtc-pm8xxx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/aacraid/aachba.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/csiostor/csio_lnode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/csiostor/csio_scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/lunmgt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/main.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/superpipe.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/cxlflash/vlun.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/device_handler/scsi_dh_alua.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/hpsa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/ipr.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_disc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_elsct.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_encode.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_lport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libfc/fc_rport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libiscsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/libsas/sas_expander.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/lpfc/lpfc_nvme.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/lpfc/lpfc_nvmet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/lpfc/lpfc_scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/megaraid/megaraid_sas_base.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mpi3mr/mpi3mr.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mpt3sas/mpt3sas_scsih.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mpt3sas/mpt3sas_warpdrive.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/mvsas/mv_sas.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/myrb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/myrs.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/qla2xxx/qla_dsd.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/qla2xxx/qla_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/qla2xxx/tcm_qla2xxx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_common.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_debug.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_error.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_lib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_proto_test.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_scan.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsi_trace.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/scsicam.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/sd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/sd_zbc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/ses.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/smartpqi/smartpqi_init.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/smartpqi/smartpqi_sas_transport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/smartpqi/smartpqi_sis.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/sr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/scsi/st.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/soc/qcom/socinfo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-airoha-snfi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-dln2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-npcm-pspi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-orion.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-rpc-if.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-sh-msiof.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-uniphier.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/spi/spi-xcomm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/media/av7110/av7110.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8192e/rtl819x_BAProc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_ap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_ieee80211.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_mlme_ext.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/core/rtw_recv.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/staging/rtl8723bs/os_dep/recv_linux.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/iscsi/cxgbit/cxgbit_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/iscsi/iscsi_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/iscsi/iscsi_target_tmr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/sbp/sbp_target.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_alua.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_device.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_fabric_lib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_file.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_iblock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_pr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_pscsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_sbc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_spc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_transport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/target_core_xcopy.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_cmd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_conf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_io.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/target/tcm_fc/tfc_sess.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/thermal/qcom/qcom-spmi-adc-tm5.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/tty/serial/max3100.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/tty/vt/vc_screen.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/core/ufs-mcq.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/core/ufs-sysfs.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/core/ufshcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/ufs/host/ufs-exynos.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/atm/cxacru.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/atm/ueagle-atm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/class/cdc-acm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/class/cdc-wdm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/core/hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/fotg210/fotg210-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/composite.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_fs.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_mass_storage.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_printer.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/f_tcm.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/rndis.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/storage_common.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/function/uvc_video.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/legacy/tcm_usb_gadget.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/u_os_desc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/bdc/bdc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/bdc/bdc_ep.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/bdc/bdc_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/cdns2/cdns2-ep0.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/dummy_hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/fsl_udc_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/goku_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/mv_udc_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/net2272.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/net2280.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/omap_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/pxa25x_udc.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/gadget/udc/snps_udc_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/ehci-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/isp1362-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/ohci-da8xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/ohci-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/oxu210hp-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/sl811-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/xhci-hub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/host/xhci-pci-renesas.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/isp1760/isp1760-hcd.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/misc/usb-ljca.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/musb/musb_virthub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/phy/phy-fsl-usb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/aircable.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/ch341.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/cypress_m8.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/kl5kusb105.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/mct_u232.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/mxuport.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/pl2303.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/serial/quatech2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/typec/ucsi/ucsi.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/typec/ucsi/ucsi_ccg.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/usb/typec/ucsi/ucsi_stm32g0.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/vhost/scsi.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/aty/mach64_accel.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/c2p_iplan2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/c2p_planar.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/matrox/matroxfb_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/metronomefb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/video/fbdev/udlfb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `drivers/watchdog/ziirave_wdt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/adfs/map.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/bset.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/siphash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/bcachefs/varint.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/binfmt_flat.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/accessors.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/accessors.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/disk-io.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/btrfs/uuid-tree.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ceph/export.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ceph/super.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/crypto/keyring.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ecryptfs/crypto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ecryptfs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ecryptfs/mmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/erofs/zmap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/exfat/cache.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/exfat/fatent.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/exfat/nls.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/f2fs/dir.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/f2fs/recovery.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/fat/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/hfsplus/wrapper.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/hpfs/hpfs_fn.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/isofs/isofs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/lockd/mon.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/nls/nls_ucs2_utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/ntfs3/lib/decompress_common.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/orangefs/orangefs-kernel.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/reiserfs/inode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/reiserfs/reiserfs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/smb/client/cifspdu.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/smb/client/compress/lz77.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/smb/server/unicode.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `fs/xfs/xfs_linux.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/asm-generic/Kbuild`

**Changed lines:**
```diff
-mandatory-y += unaligned.h
```

### File: `include/asm-generic/uaccess.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/chacha.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/internal/ecc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/internal/poly1305.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sha1_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sha256_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sha512_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/sm3_base.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/crypto/utils.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ceph/decode.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ceph/libceph.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/etherdevice.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ieee80211.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/mtd/map.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/ptp_classify.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/sunrpc/xdr.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/tpm.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/linux/unaligned.h`

**Changed lines:**
```diff
-#ifndef __ASM_GENERIC_UNALIGNED_H
-#define __ASM_GENERIC_UNALIGNED_H
+#ifndef __LINUX_UNALIGNED_H
+#define __LINUX_UNALIGNED_H
-#endif /* __ASM_GENERIC_UNALIGNED_H */
+#endif /* __LINUX_UNALIGNED_H */
```

### File: `include/net/bluetooth/l2cap.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/calipso.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/cipso_ipv4.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/ieee80211_radiotap.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/mac80211.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/mac802154.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/net/netfilter/nf_tables.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/rdma/ib_hdrs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/rdma/iba.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/scsi/scsi_transport_fc.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `include/target/target_core_backend.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `kernel/bpf/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `kernel/debug/gdbstub.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/842/842.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/aes.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/blake2s-generic.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/chacha.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/chacha20poly1305-selftest.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/chacha20poly1305.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/curve25519-fiat32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/curve25519-hacl64.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/des.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/memneq.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/poly1305-donna32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/poly1305-donna64.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/poly1305.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/sha1.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/sha256.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/crypto/utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/decompress_unlz4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/decompress_unlzo.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/hexdump.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lz4/lz4_compress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lz4/lz4_decompress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lz4/lz4defs.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lzo/lzo1x_compress.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/lzo/lzo1x_decompress_safe.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/pldmfw/pldmfw.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/random32.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/siphash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/string.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/vsprintf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/xxhash.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `lib/xz/xz_private.h`

**Changed lines:**
```diff
-#	include <asm/unaligned.h>
+#	include <linux/unaligned.h>
```

### File: `lib/zstd/common/mem.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>  /* get_unaligned, put_unaligned* */
+#include <linux/unaligned.h>  /* get_unaligned, put_unaligned* */
```

### File: `net/802/garp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/802/mrp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/batman-adv/distributed-arp-table.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/bnep/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/coredump.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/eir.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/hci_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/hci_sock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/mgmt.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/mgmt_util.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bluetooth/rfcomm/core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bridge/br_fdb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/bridge/br_stp_bpdu.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/caif/cfrfml.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/drop_monitor.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/filter.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/net-traces.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/netpoll.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/sock.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/core/tso.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/dccp/ccids/ccid3.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/dccp/options.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv4/cipso_ipv4.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv4/ip_options.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv4/tcp_input.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv6/addrconf.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/ipv6/calipso.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/key.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/mesh.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/mesh_hwmp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/michael.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/mlme.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/ocb.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/status.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/tkip.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/tx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/wep.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac80211/wpa.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac802154/rx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mac802154/tx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/mptcp/crypto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/ipvs/ip_vs_ftp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/ipvs/ip_vs_sync.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>		/* Used for ntoh_seq and hton_seq */
+#include <linux/unaligned.h>		/* Used for ntoh_seq and hton_seq */
```

### File: `net/netfilter/nf_conntrack_proto_tcp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/nf_synproxy_core.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/nft_byteorder.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/netfilter/nft_exthdr.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/phonet/af_phonet.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/sched/em_cmp.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/sunrpc/xprtrdma/svc_rdma_recvfrom.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/sunrpc/xprtrdma/svc_rdma_sendto.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/tls/trace.h`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/wireless/radiotap.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `net/xfrm/xfrm_user.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `security/apparmor/policy_unpack.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `security/keys/trusted-keys/trusted_tpm2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/i2c/cs8427.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/pci/hda/hda_eld.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/pci/hda/tas2781_hda_i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/adau1701.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/adau17x1.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/pcm6240.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/peb2466.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/sigmadsp-i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tas2781-fmwlib.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tas2781-i2c.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tas571x.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/tlv320aic31xx.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/wm5102.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/codecs/wm8958-dsp2.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/sof/iomem-utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `sound/soc/sof/sof-utils.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/arch/x86/lib/insn.c`

**Changed lines:**
```diff
-#include "../include/asm-generic/unaligned.h" /* __ignore_sync_check__ */
+#include "../include/linux/unaligned.h" /* __ignore_sync_check__ */
```

### File: `tools/include/linux/unaligned.h`

**Changed lines:**
```diff
-#ifndef __ASM_GENERIC_UNALIGNED_H
-#define __ASM_GENERIC_UNALIGNED_H
+#ifndef __LINUX_UNALIGNED_H
+#define __LINUX_UNALIGNED_H
-#endif /* __ASM_GENERIC_UNALIGNED_H */
+#endif /* __LINUX_UNALIGNED_H */
```

### File: `tools/perf/check-headers.sh`

**Changed lines:**
```diff
-check include/asm-generic/unaligned.h '-I "^#include <linux/unaligned/packed_struct.h>" -I "^#include <asm/byteorder.h>" -I "^#pragma GCC diagnostic"'
+check include/linux/unaligned.h '-I "^#include <linux/unaligned/packed_struct.h>" -I "^#include <asm/byteorder.h>" -I "^#pragma GCC diagnostic"'
```

### File: `tools/perf/util/arm-spe-decoder/arm-spe-pkt-decoder.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/perf/util/intel-pt-decoder/intel-pt-pkt-decoder.c`

**Changed lines:**
```diff
-#include <asm-generic/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/testing/cxl/test/mem.c`

**Changed lines:**
```diff
-#include <asm/unaligned.h>
+#include <linux/unaligned.h>
```

### File: `tools/testing/selftests/bpf/progs/test_tcp_custom_syncookie.h`

**Changed lines:**
```diff
-/* asm-generic/unaligned.h */
+/* linux/unaligned.h */
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7e20434cbca814cb91a0a261ca0106815ef48e5f

### Commit Message
```
[PATCH] binder: fix freeze UAF in binder_release_work()

When a binder reference is cleaned up, any freeze work queued in the
associated process should also be removed. Otherwise, the reference is
freed while its ref->freeze.work is still queued in proc->work leading
to a use-after-free issue as shown by the following KASAN report:

  ==================================================================
  BUG: KASAN: slab-use-after-free in binder_release_work+0x398/0x3d0
  Read of size 8 at addr ffff31600ee91488 by task kworker/5:1/211

  CPU: 5 UID: 0 PID: 211 Comm: kworker/5:1 Not tainted 6.11.0-rc7-00382-gfc6c92196396 #22
  Hardware name: linux,dummy-virt (DT)
  Workqueue: events binder_deferred_func
  Call trace:
   binder_release_work+0x398/0x3d0
   binder_deferred_func+0xb60/0x109c
   process_one_work+0x51c/0xbd4
   worker_thread+0x608/0xee8

  Allocated by task 703:
   __kmalloc_cache_noprof+0x130/0x280
   binder_thread_write+0xdb4/0x42a0
   binder_ioctl+0x18f0/0x25ac
   __arm64_sys_ioctl+0x124/0x190
   invoke_syscall+0x6c/0x254

  Freed by task 211:
   kfree+0xc4/0x230
   binder_deferred_func+0xae8/0x109c
   process_one_work+0x51c/0xbd4
   worker_thread+0x608/0xee8
  ==================================================================

This commit fixes the issue by ensuring any queued freeze work is removed
when cleaning up a binder reference.

Fixes: d579b04a52a1 ("binder: frozen notification")
Cc: stable@vger.kernel.org
Acked-by: Todd Kjos <tkjos@android.com>
Reviewed-by: Alice Ryhl <aliceryhl@google.com>
Signed-off-by: Carlos Llamas <cmllamas@google.com>
Link: https://lore.kernel.org/r/20240926233632.821189-4-cmllamas@google.com
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/android/binder.c | 6 ++++++
 1 file changed, 6 insertions(+)
```

### File: `drivers/android/binder.c`

**Changed lines:**
```diff
+
+	if (ref->freeze) {
+		binder_dequeue_work(ref->proc, &ref->freeze->work);
+		binder_stats_deleted(BINDER_STAT_FREEZE);
+	}
+
```
