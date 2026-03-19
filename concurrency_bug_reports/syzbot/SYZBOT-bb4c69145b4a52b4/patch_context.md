# Patch Context: SYZBOT-bb4c69145b4a52b4

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=715cbfd6c5c595bc8b7a6f9ad1fe9fec0122bb20

### Commit Message
```
[PATCH] mm/migrate: Add folio_migrate_copy()

This is the folio equivalent of migrate_page_copy(), which is retained
as a wrapper for filesystems which are not yet converted to folios.
Also convert copy_huge_page() to folio_copy().

Signed-off-by: Matthew Wilcox (Oracle) <willy@infradead.org>
Reviewed-by: Zi Yan <ziy@nvidia.com>
Acked-by: Vlastimil Babka <vbabka@suse.cz>
---
 include/linux/migrate.h |  1 +
 include/linux/mm.h      |  2 +-
 mm/folio-compat.c       |  6 ++++++
 mm/hugetlb.c            |  2 +-
 mm/migrate.c            | 14 +++++---------
 mm/util.c               | 21 +++++++++++++++++----
 6 files changed, 31 insertions(+), 15 deletions(-)
```

### File: `include/linux/migrate.h`

**Changed lines:**
```diff
+void folio_migrate_copy(struct folio *newfolio, struct folio *folio);
```

### File: `include/linux/mm.h`

**Changed lines:**
```diff
-void copy_huge_page(struct page *dst, struct page *src);
+void folio_copy(struct folio *dst, struct folio *src);
```

### File: `mm/folio-compat.c`

**Changed lines:**
```diff
+
+void migrate_page_copy(struct page *newpage, struct page *page)
+{
+	folio_migrate_copy(page_folio(newpage), page_folio(page));
+}
+EXPORT_SYMBOL(migrate_page_copy);
```

### File: `mm/hugetlb.c`

**Changed lines:**
```diff
-		copy_huge_page(page, *pagep);
+		folio_copy(page_folio(page), page_folio(*pagep));
```

### File: `mm/migrate.c`

**Changed lines:**
```diff
-void migrate_page_copy(struct page *newpage, struct page *page)
+void folio_migrate_copy(struct folio *newfolio, struct folio *folio)
-	if (PageHuge(page) || PageTransHuge(page))
-		copy_huge_page(newpage, page);
-	else
-		copy_highpage(newpage, page);
-
-	migrate_page_states(newpage, page);
+	folio_copy(newfolio, folio);
+	folio_migrate_flags(newfolio, folio);
-EXPORT_SYMBOL(migrate_page_copy);
+EXPORT_SYMBOL(folio_migrate_copy);
-		migrate_page_copy(newpage, page);
+		folio_migrate_copy(newfolio, folio);
```

### File: `mm/util.c`

**Changed lines:**
```diff
-void copy_huge_page(struct page *dst, struct page *src)
+/**
+ * folio_copy - Copy the contents of one folio to another.
+ * @dst: Folio to copy to.
+ * @src: Folio to copy from.
+ *
+ * The bytes in the folio represented by @src are copied to @dst.
+ * Assumes the caller has validated that @dst is at least as large as @src.
+ * Can be called in atomic context for order-0 folios, but if the folio is
+ * larger, it may sleep.
+ */
+void folio_copy(struct folio *dst, struct folio *src)
-	unsigned i, nr = compound_nr(src);
+	long i = 0;
+	long nr = folio_nr_pages(src);
-	for (i = 0; i < nr; i++) {
+	for (;;) {
+		copy_highpage(folio_page(dst, i), folio_page(src, i));
+		if (++i == nr)
+			break;
-		copy_highpage(nth_page(dst, i), nth_page(src, i));
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=cd9fd78f5c11b5e165d9317ef11e613f4aef4dd1

### Commit Message
```
[PATCH] Add linux-next specific files for 20221010

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  363 ++
 Next/Trees        |  365 ++
 Next/merge.log    | 9057 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 9786 insertions(+)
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
+origin		4899a36f91a9f9b06878471096bd143e7253006d
+fixes		839a3af70711c1fed88c2683eda94c96976ece9f
+mm-hotfixes	9204da7b0459c0f2f213fc342e71500860b7bdeb
+kbuild-current	f76349cf41451c5c42a99f18a9163377e4b364ff
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	14ca1a4690750bb54e1049e49f3140ef48958a6e
+arm64-fixes	13b0566962914e167cb3238fbe29ced618f07a27
+arm-soc-fixes	4fe89d07dcc2804c8b562f6c7896a45643d34b2f
+drivers-memory-fixes	c941e6305958fb85e0e4d6c632c8a7a489c76f88
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	dc63a086daee92c63e392e4e7cd7ed61f3693026
+powerpc-fixes	4fe89d07dcc2804c8b562f6c7896a45643d34b2f
+s390-fixes	1918f2b20c3de73ef6f644979896e20a2e7dbb2d
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		557f050166e523ce86018d7a43e7d543d9598b3d
+bpf		0326074ff4652329f2a1a9c8685104576bd8d131
+ipsec		1d22f78d05737ce21bff7b88b6e58873f35e65ba
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	10d5ea5a436da8d60cdb5845f454d595accdbce0
+rdma-fixes	521a547ced6477c54b4b0cc206000406c221b4d6
+sound-current	1045f5f1ff0751423aeb65648e5e1abd7a7a8672
+sound-asoc-fixes	57f7497e24a5b7fe0869d3c89f4251ebb9ecbedc
+regmap-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+regulator-fixes	80e78fcce86de0288793a0ef0f6acf37656ee4cf
+spi-fixes	ff2391e8128f9724411e966e37dc05f5d2a70512
+pci-current	0e1fa5155a364de7d3de770eb382980933376699
+driver-core.current	a6afa4199d3d038fbfdff5511f7523b0e30cb774
+tty.current	a6afa4199d3d038fbfdff5511f7523b0e30cb774
+usb.current	a6afa4199d3d038fbfdff5511f7523b0e30cb774
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	eee48781ea199e32c1d0c4732641c494833788ca
+phy		0a6fc70d76bddf98278af2ac000379c82aec8f11
+staging.current	a6afa4199d3d038fbfdff5511f7523b0e30cb774
+iio-fixes	f57f4fb09850eeff7c70992eb0d2f6f0ce86ab04
+counter-current	8294b04153c33602e9c3dd21ac90c1e99bd0fdaf
+char-misc.current	a6afa4199d3d038fbfdff5511f7523b0e30cb774
+soundwire-fixes	4ef3f2aff1267bfa6d5a90c42a30b927b8aa239b
+thunderbolt-fixes	4fe89d07dcc2804c8b562f6c7896a45643d34b2f
+input-current	e62563db857f81d75c5726a35bc0180bed6d1540
+crypto-current	b411b1a0c8bddd470fc8c3457629ac25a168cba0
+vfio-fixes	873aefb376bbc0ed1dd2381ea1d6ec88106fdbd4
+kselftest-fixes	bdbf0617bbc3641af158d1aeffeebb1505f76263
+modules-fixes	77d6354bd422c8a451ef7d2235322dbf33e7427b
+dmaengine-fixes	ab4fff87f9dbe25c235a52eed76820d8a12a94da
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	URL
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/fscrypt.git#for-stable
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#master
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf.git#master
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#master
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/helgaas/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-gadget-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/balbi/usb.git#fixes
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
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 10 Oct 2022 08:42:49 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at ffb39098bf87 Merge tag 'linux-kselftest-kunit-6.1-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest
+Merging origin/master (4899a36f91a9 Merge tag 'powerpc-6.1-1' of git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating ffb39098bf87..4899a36f91a9
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |    1 +
+ Documentation/ABI/stable/sysfs-driver-dma-idxd     |   35 +
+ .../ABI/testing/sysfs-bus-coresight-devices-etm4x  |    8 +
+ Documentation/ABI/testing/sysfs-bus-counter        |   35 +
+ Documentation/ABI/testing/sysfs-bus-iio            |  126 +-
+ Documentation/ABI/testing/sysfs-bus-iio-bno055     |   81 +
+ Documentation/ABI/testing/sysfs-bus-iio-cdc-ad7746 |   11 +
+ Documentation/ABI/testing/sysfs-bus-thunderbolt    |    4 +-
+ Documentation/ABI/testing/sysfs-devices-hisi_ptt   |   61 +
+ Documentation/ABI/testing/sysfs-driver-habanalabs  |   12 +-
+ Documentation/ABI/testing/sysfs-driver-ufs         |   46 +
+ Documentation/admin-guide/cgroup-v2.rst            |    5 +
+ Documentation/admin-guide/dynamic-debug-howto.rst  |  246 +-
+ Documentation/admin-guide/kernel-parameters.txt    |    8 +-
+ Documentation/arm/index.rst                        |    1 +
+ .../arm/stm32/stm32-dma-mdma-chaining.rst          |  415 +++
+ Documentation/arm/uefi.rst                         |    4 -
+ .../bindings/arm/arm,coresight-catu.yaml           |    3 +
+ .../devicetree/bindings/arm/arm,coresight-cti.yaml |    3 +
+ .../bindings/arm/arm,coresight-dynamic-funnel.yaml |    3 +
+ .../arm/arm,coresight-dynamic-replicator.yaml      |    3 +
+ .../bindings/arm/arm,coresight-etb10.yaml          |    3 +
+ .../devicetree/bindings/arm/arm,coresight-etm.yaml |    3 +
+ .../bindings/arm/arm,coresight-static-funnel.yaml  |    3 +
+ .../arm/arm,coresight-static-replicator.yaml       |    3 +
+ .../devicetree/bindings/arm/arm,coresight-stm.yaml |    3 +
+ .../devicetree/bindings/arm/arm,coresight-tmc.yaml |    6 +
+ .../bindings/arm/arm,coresight-tpiu.yaml           |    3 +
+ .../bindings/arm/arm,embedded-trace-extension.yaml |    3 +
+ .../bindings/arm/mediatek/mediatek,infracfg.yaml   |    2 +
+ .../bindings/arm/mediatek/mediatek,mmsys.yaml      |    1 +
+ .../bindings/arm/mediatek/mediatek,pericfg.yaml    |    1 +
+ .../devicetree/bindings/ata/ahci-common.yaml       |  123 +
+ .../devicetree/bindings/ata/ahci-platform.yaml     |   92 +-
+ .../devicetree/bindings/ata/baikal,bt1-ahci.yaml   |  115 +
+ .../devicetree/bindings/ata/brcm,sata-brcm.yaml    |    4 +-
+ .../devicetree/bindings/ata/sata-common.yaml       |   17 +-
+ .../bindings/ata/snps,dwc-ahci-common.yaml         |  102 +
+ .../devicetree/bindings/ata/snps,dwc-ahci.yaml     |   75 +
+ .../bindings/clock/cirrus,cs2000-cp.yaml           |    1 -
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20221010
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=da6557edb9f3f4513b01d9a20a36c2fbc31810a1

### Commit Message
```
[PATCH] dt-bindings: net: Add bcm6368-mdio-mux bindings
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Add documentations for bcm6368 mdio mux driver.

Signed-off-by: Álvaro Fernández Rojas <noltari@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 .../bindings/net/brcm,bcm6368-mdio-mux.yaml   | 76 +++++++++++++++++++
 1 file changed, 76 insertions(+)
 create mode 100644 Documentation/devicetree/bindings/net/brcm,bcm6368-mdio-mux.yaml
```

### File: `Documentation/devicetree/bindings/net/brcm,bcm6368-mdio-mux.yaml`

**Changed lines:**
```diff
+# SPDX-License-Identifier: GPL-2.0-only OR BSD-2-Clause
+%YAML 1.2
+---
+$id: http://devicetree.org/schemas/net/brcm,bcm6368-mdio-mux.yaml#
+$schema: http://devicetree.org/meta-schemas/core.yaml#
+
+title: Broadcom BCM6368 MDIO bus multiplexer
+
+maintainers:
+  - Álvaro Fernández Rojas <noltari@gmail.com>
+
+description:
+  This MDIO bus multiplexer defines buses that could be internal as well as
+  external to SoCs. When child bus is selected, one needs to select these two
+  properties as well to generate desired MDIO transaction on appropriate bus.
+
+allOf:
+  - $ref: "mdio.yaml#"
+
+properties:
+  compatible:
+    const: brcm,bcm6368-mdio-mux
+
+  "#address-cells":
+    const: 1
+
+  "#size-cells":
+    const: 0
+
+  reg:
+    maxItems: 1
+
+required:
+  - compatible
+  - reg
+
+patternProperties:
+  '^mdio@[0-1]$':
+    type: object
+    properties:
+      reg:
+        maxItems: 1
+
+      "#address-cells":
+        const: 1
+
+      "#size-cells":
+        const: 0
+
+    required:
... (truncated)
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3dbdb38e286903ec220aaf1fb29a8d94297da246

### Commit Message
```
[PATCH 1/8] cgroup: introduce cgroup.kill

Introduce the cgroup.kill file. It does what it says on the tin and
allows a caller to kill a cgroup by writing "1" into cgroup.kill.
The file is available in non-root cgroups.

Killing cgroups is a process directed operation, i.e. the whole
thread-group is affected. Consequently trying to write to cgroup.kill in
threaded cgroups will be rejected and EOPNOTSUPP returned. This behavior
aligns with cgroup.procs where reads in threaded-cgroups are rejected
with EOPNOTSUPP.

The cgroup.kill file is write-only since killing a cgroup is an event
not which makes it different from e.g. freezer where a cgroup
transitions between the two states.

As with all new cgroup features cgroup.kill is recursive by default.

Killing a cgroup is protected against concurrent migrations through the
cgroup mutex. To protect against forkbombs and to mitigate the effect of
racing forks a new CGRP_KILL css set lock protected flag is introduced
that is set prior to killing a cgroup and unset after the cgroup has
been killed. We can then check in cgroup_post_fork() where we hold the
css set lock already whether the cgroup is currently being killed. If so
we send the child a SIGKILL signal immediately taking it down as soon as
it returns to userspace. To make the killing of the child semantically
clean it is killed after all cgroup attachment operations have been
finalized.

There are various use-cases of this interface:
- Containers usually have a conservative layout where each container
  usually has a delegated cgroup. For such layouts there is a 1:1
  mapping between container and cgroup. If the container in addition
  uses a separate pid namespace then killing a container usually becomes
  a simple kill -9 <container-init-pid> from an ancestor pid namespace.
  However, there are quite a few scenarios where that isn't true. For
  example, there are containers that share the cgroup with other
  processes on purpose that are supposed to be bound to th
```

### File: `include/linux/cgroup-defs.h`

**Changed lines:**
```diff
+
+	/* Control group has to be killed. */
+	CGRP_KILL,
```

### File: `kernel/cgroup/cgroup.c`

**Changed lines:**
```diff
+static void __cgroup_kill(struct cgroup *cgrp)
+{
+	struct css_task_iter it;
+	struct task_struct *task;
+
+	lockdep_assert_held(&cgroup_mutex);
+
+	spin_lock_irq(&css_set_lock);
+	set_bit(CGRP_KILL, &cgrp->flags);
+	spin_unlock_irq(&css_set_lock);
+
+	css_task_iter_start(&cgrp->self, CSS_TASK_ITER_PROCS | CSS_TASK_ITER_THREADED, &it);
+	while ((task = css_task_iter_next(&it))) {
+		/* Ignore kernel threads here. */
+		if (task->flags & PF_KTHREAD)
+			continue;
+
+		/* Skip tasks that are already dying. */
+		if (__fatal_signal_pending(task))
+			continue;
+
+		send_sig(SIGKILL, task, 0);
+	}
+	css_task_iter_end(&it);
+
+	spin_lock_irq(&css_set_lock);
+	clear_bit(CGRP_KILL, &cgrp->flags);
+	spin_unlock_irq(&css_set_lock);
+}
+
+static void cgroup_kill(struct cgroup *cgrp)
+{
+	struct cgroup_subsys_state *css;
+	struct cgroup *dsct;
+
+	lockdep_assert_held(&cgroup_mutex);
+
+	cgroup_for_each_live_descendant_pre(dsct, css, cgrp)
+		__cgroup_kill(dsct);
+}
+
+static ssize_t cgroup_kill_write(struct kernfs_open_file *of, char *buf,
+				 size_t nbytes, loff_t off)
+{
+	ssize_t ret = 0;
+	int kill;
+	struct cgroup *cgrp;
+
+	ret = kstrtoint(strstrip(buf), 0, &kill);
+	if (ret)
... (truncated)
```

### File: `Documentation/admin-guide/cgroup-v2.rst`

**Changed lines:**
```diff
+  cgroup.kill
+	A write-only single value file which exists in non-root cgroups.
+	The only allowed value is "1".
+
+	Writing "1" to the file causes the cgroup and all descendant cgroups to
+	be killed. This means that all processes located in the affected cgroup
+	tree will be killed via SIGKILL.
+
+	Killing a cgroup tree will deal with concurrent forks appropriately and
+	is protected against migrations.
+
+	In a threaded cgroup, writing this file fails with EOPNOTSUPP as
+	killing cgroups is a process directed operation, i.e. it affects
+	the whole thread-group.
+
```

### File: `tools/testing/selftests/cgroup/cgroup_util.c`

**Changed lines:**
```diff
+	/* If cgroup.kill exists use it. */
+	if (!cg_write(cgroup, "cgroup.kill", "1"))
+		return 0;
+
```

### File: `tools/testing/selftests/cgroup/cgroup_util.c`

**Changed lines:**
```diff
+#include <poll.h>
+#include <sys/inotify.h>
+
+int cg_prepare_for_wait(const char *cgroup)
+{
+	int fd, ret = -1;
+
+	fd = inotify_init1(0);
+	if (fd == -1)
+		return fd;
+
+	ret = inotify_add_watch(fd, cg_control(cgroup, "cgroup.events"),
+				IN_MODIFY);
+	if (ret == -1) {
+		close(fd);
+		fd = -1;
+	}
+
+	return fd;
+}
+
+int cg_wait_for(int fd)
+{
+	int ret = -1;
+	struct pollfd fds = {
+		.fd = fd,
+		.events = POLLIN,
+	};
+
+	while (true) {
+		ret = poll(&fds, 1, 10000);
+
+		if (ret == -1) {
+			if (errno == EINTR)
+				continue;
+
+			break;
+		}
+
+		if (ret > 0 && fds.revents & POLLIN) {
+			ret = 0;
+			break;
+		}
+	}
+
+	return ret;
+}
```

### File: `tools/testing/selftests/cgroup/cgroup_util.h`

**Changed lines:**
```diff
+extern int cg_prepare_for_wait(const char *cgroup);
+extern int cg_wait_for(int fd);
```

### File: `tools/testing/selftests/cgroup/test_freezer.c`

**Changed lines:**
```diff
-#include <poll.h>
-#include <sys/inotify.h>
-/*
- * Prepare for waiting on cgroup.events file.
- */
-static int cg_prepare_for_wait(const char *cgroup)
-{
-	int fd, ret = -1;
-
-	fd = inotify_init1(0);
-	if (fd == -1) {
-		debug("Error: inotify_init1() failed\n");
-		return fd;
-	}
-
-	ret = inotify_add_watch(fd, cg_control(cgroup, "cgroup.events"),
-				IN_MODIFY);
-	if (ret == -1) {
-		debug("Error: inotify_add_watch() failed\n");
-		close(fd);
-		fd = -1;
-	}
-
-	return fd;
-}
-
-/*
- * Wait for an event. If there are no events for 10 seconds,
- * treat this an error.
- */
-static int cg_wait_for(int fd)
-{
-	int ret = -1;
-	struct pollfd fds = {
-		.fd = fd,
-		.events = POLLIN,
-	};
-
-	while (true) {
-		ret = poll(&fds, 1, 10000);
-
-		if (ret == -1) {
-			if (errno == EINTR)
-				continue;
-			debug("Error: poll() failed\n");
-			break;
-		}
-
-		if (ret > 0 && fds.revents & POLLIN) {
-			ret = 0;
... (truncated)
```

### File: `tools/testing/selftests/cgroup/.gitignore`

**Changed lines:**
```diff
-test_kmem
+test_kmem
+test_kill
```

### File: `tools/testing/selftests/cgroup/Makefile`

**Changed lines:**
```diff
+TEST_GEN_PROGS += test_kill
+$(OUTPUT)/test_kill: cgroup_util.c ../clone3/clone3_selftests.h ../pidfd/pidfd.h
```

### File: `tools/testing/selftests/cgroup/test_kill.c`

**Changed lines:**
```diff
+/* SPDX-License-Identifier: GPL-2.0 */
+
+#include <errno.h>
+#include <linux/limits.h>
+#include <stdbool.h>
+#include <stdio.h>
+#include <stdlib.h>
+#include <string.h>
+#include <sys/types.h>
+#include <unistd.h>
+
+#include "../kselftest.h"
+#include "../pidfd/pidfd.h"
+#include "cgroup_util.h"
+
+/*
+ * Kill the given cgroup and wait for the inotify signal.
+ * If there are no events in 10 seconds, treat this as an error.
+ * Then check that the cgroup is in the desired state.
+ */
+static int cg_kill_wait(const char *cgroup)
+{
+	int fd, ret = -1;
+
+	fd = cg_prepare_for_wait(cgroup);
+	if (fd < 0)
+		return fd;
+
+	ret = cg_write(cgroup, "cgroup.kill", "1");
+	if (ret)
+		goto out;
+
+	ret = cg_wait_for(fd);
+	if (ret)
+		goto out;
+
+out:
+	close(fd);
+	return ret;
+}
+
+/*
+ * A simple process running in a sleep loop until being
+ * re-parented.
+ */
+static int child_fn(const char *cgroup, void *arg)
+{
+	int ppid = getppid();
+
+	while (getppid() == ppid)
... (truncated)
```

### File: `include/linux/cgroup.h`

**Changed lines:**
```diff
-static inline bool cgroup_task_freeze(struct task_struct *task)
-{
-	bool ret;
-
-	if (task->flags & PF_KTHREAD)
-		return false;
-
-	rcu_read_lock();
-	ret = test_bit(CGRP_FREEZE, &task_dfl_cgroup(task)->flags);
-	rcu_read_unlock();
-
-	return ret;
-}
-
-static inline bool cgroup_task_freeze(struct task_struct *task)
-{
-	return false;
-}
```

### File: `kernel/cgroup/cgroup.c`

**Changed lines:**
```diff
-	if (unlikely(cgroup_task_freeze(tsk)))
+	if (unlikely(!(tsk->flags & PF_KTHREAD) &&
+		     test_bit(CGRP_FREEZE, &task_dfl_cgroup(tsk)->flags)))
```

### File: `kernel/cgroup/cgroup.c`

**Changed lines:**
```diff
- * cgroup_taskset_migrate - migrate a taskset
+ * cgroup_migrate_execute - migrate a taskset
```

### File: `kernel/cgroup/rstat.c`

**Changed lines:**
```diff
- * cgroup_rstat_flush_begin - flush stats in @cgrp's subtree and hold
+ * cgroup_rstat_flush_hold - flush stats in @cgrp's subtree and hold
```

### File: `Documentation/admin-guide/kernel-parameters.txt`

**Changed lines:**
```diff
-	cgroup_disable=	[KNL] Disable a particular controller
-			Format: {name of the controller(s) to disable}
+	cgroup_disable=	[KNL] Disable a particular controller or optional feature
+			Format: {name of the controller(s) or feature(s) to disable}
+			- if foo is an optional feature then the feature is
+			  disabled and corresponding cgroup files are not
+			  created
+			Specifying "pressure" disables per-cgroup pressure
+			stall information accounting feature
```

### File: `include/linux/cgroup-defs.h`

**Changed lines:**
```diff
+	CFTYPE_PRESSURE		= (1 << 6),	/* only if pressure feature is enabled */
```

### File: `include/linux/cgroup.h`

**Changed lines:**
```diff
+bool cgroup_psi_enabled(void);
+
+static inline bool cgroup_psi_enabled(void)
+{
+	return false;
+}
+
```

### File: `kernel/cgroup/cgroup.c`

**Changed lines:**
```diff
+/* cgroup optional features */
+enum cgroup_opt_features {
+#ifdef CONFIG_PSI
+	OPT_FEATURE_PRESSURE,
+#endif
+	OPT_FEATURE_COUNT
+};
+
+static const char *cgroup_opt_feature_names[OPT_FEATURE_COUNT] = {
+#ifdef CONFIG_PSI
+	"pressure",
+#endif
+};
+
+static u16 cgroup_feature_disable_mask __read_mostly;
+
+
+bool cgroup_psi_enabled(void)
+{
+	return (cgroup_feature_disable_mask & (1 << OPT_FEATURE_PRESSURE)) == 0;
+}
+
+#else /* CONFIG_PSI */
+bool cgroup_psi_enabled(void)
+{
+	return false;
+}
+
+		if ((cft->flags & CFTYPE_PRESSURE) && !cgroup_psi_enabled())
+			continue;
+		if ((cft->flags & CFTYPE_PRESSURE) && !cgroup_psi_enabled())
+			continue;
+
+		.flags = CFTYPE_PRESSURE,
+		.flags = CFTYPE_PRESSURE,
+		.flags = CFTYPE_PRESSURE,
+
+		for (i = 0; i < OPT_FEATURE_COUNT; i++) {
+			if (strcmp(token, cgroup_opt_feature_names[i]))
+				continue;
+			cgroup_feature_disable_mask |= 1 << i;
+			pr_info("Disabling %s control group feature\n",
+				cgroup_opt_feature_names[i]);
+			break;
+		}
+		if ((cft->flags & CFTYPE_PRESSURE) && !cgroup_psi_enabled())
+			continue;
+
```

### File: `kernel/sched/psi.c`

**Changed lines:**
```diff
+DEFINE_STATIC_KEY_TRUE(psi_cgroups_enabled);
+	if (!cgroup_psi_enabled())
+		static_branch_disable(&psi_cgroups_enabled);
+
+	if (*iter == &psi_system)
+		return NULL;
+
-	struct cgroup *cgroup = NULL;
+	if (static_branch_likely(&psi_cgroups_enabled)) {
+		struct cgroup *cgroup = NULL;
-	if (!*iter)
-		cgroup = task->cgroups->dfl_cgrp;
-	else if (*iter == &psi_system)
-		return NULL;
-	else
-		cgroup = cgroup_parent(*iter);
+		if (!*iter)
+			cgroup = task->cgroups->dfl_cgrp;
+		else
+			cgroup = cgroup_parent(*iter);
-	if (cgroup && cgroup_parent(cgroup)) {
-		*iter = cgroup;
-		return cgroup_psi(cgroup);
+		if (cgroup && cgroup_parent(cgroup)) {
+			*iter = cgroup;
+			return cgroup_psi(cgroup);
+		}
-#else
-	if (*iter)
-		return NULL;
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ff1176468d368232b684f75e82563369208bc371

### Commit Message
```
[PATCH] Linux 5.14-rc3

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
