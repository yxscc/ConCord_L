# Patch Context: SYZBOT-b825d87fe2d043e3

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git//commit/?id=d12d7e1cfe38e0c36d28c7a9fbbc436ad0d17c14

### Commit Message
```
[PATCH] Add linux-next specific files for 20220411

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  344 +++
 Next/Trees        |  346 +++
 Next/merge.log    | 5755 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 6446 insertions(+)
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
+origin		8b57b3046107b50ebecb65537a172ef3d6cec673
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	3123109284176b1532874591f7c81f3837bbdc17
+arc-current	e783362eb54cd99b2cac8b3a9aeac942e6f6ac07
+arm-current	9be4c88bb7924f68f88cfd47d925c2d046f51a73
+arm64-fixes	d02b4dd84e1a90f7f1444d027c0289bf355b0d5a
+arm-soc-fixes	475acef9ed480818aab223addfff1636af0d1915
+drivers-memory-fixes	dd8adc713b1656ce469702eba8fc1adc4db91dc4
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	0d52a01a266ba21840c7cb02e1de39c503759dda
+powerpc-fixes	1ff5c8e8c835e8a81c0868e3050c76563dd56a2c
+s390-fixes	a25d5887821e242e5ea8388d8461ff20bedb0729
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		8d3a6c37d50d5a0504c126c932cc749e6dd9c78f
+bpf		8de8b71b787f38983d414d2dba169a3bfefa668a
+ipsec		748b82c23e25310fec54e1eff2cb63936f391b24
+netfilter	dea2d93a8ba437460c5f21bdfa4ada57fa1d2179
+ipvs		277f2bb14361790a70e4b3c649e794b75a91a597
+wireless	5a6b06f5927c940fa44026695779c30b7536474c
+rdma-fixes	2bbac98d0930e8161b1957dc0ec99de39ade1b3c
+sound-current	fee2ec8cceb33b8886bc5894fb07e0b2e34148af
+sound-asoc-fixes	ed0f1955658272d531cdd06ba9d800a96c4fbddb
+regmap-fixes	3123109284176b1532874591f7c81f3837bbdc17
+regulator-fixes	908b768f9a8ffca2ef69f3145e23a6a259f99ac3
+spi-fixes	2c7d1b281286c46049cd22b43435cecba560edde
+pci-current	3123109284176b1532874591f7c81f3837bbdc17
+driver-core.current	cdb4f26a63c391317e335e6e683a614358e70aeb
+tty.current	dbf3f09322141b6f04a33949453b7626f62d9e0b
+usb.current	b3fa25de31fb7e9afebe9599b8ff32eda13d7c94
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	3123109284176b1532874591f7c81f3837bbdc17
+phy		3123109284176b1532874591f7c81f3837bbdc17
+staging.current	20314bacd2f9b1b8fc10895417e6db0dc85f8248
+iio-fixes	de3b9fe9609a05d3c354c6718ca657962d11d9fe
+counter-fixes	4a14311a3b935b62b33e665a97ecaaf2f078228a
+char-misc.current	94865e2dcb46c1c852c881cfa769cec4947d8f28
+soundwire-fixes	3123109284176b1532874591f7c81f3837bbdc17
+thunderbolt-fixes	3123109284176b1532874591f7c81f3837bbdc17
+input-current	fd0a4b39870d49ff15f6966470185409e261f20f
+crypto-current	aa8e73eed7d3084c18dd16d195748661c7e881b5
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	79ee8aa31d518c1fd5f3b1b1ac39dd1fb4dc7039
+modules-fixes	dc0ce6cc4b133f5f2beb8b47dacae13a7d283c2c
+dmaengine-fixes	12e45e89556d7a532120f976081e9e7582addd2b
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	9fe4e0d3cbfe90152137963cc024ecb63db6e8e6
+mfd-fixes	a61f4661fba404418a7c77e86586dc52a58a93c6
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
+wireless	git	git git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#main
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
+counter-fixes	git	https://gitlab.com/vilhelmgray/counter.git#fixes-togreg
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
+backlight-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/lee/backlight.git#for-backlight-fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 11 Apr 2022 07:52:45 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 42e7a03d3bad Merge tag 'hyperv-fixes-signed-20220407' of git://git.kernel.org/pub/scm/linux/kernel/git/hyperv/linux
+Merging origin/master (8b57b3046107 Merge tag 'tty-5.18-rc2' of git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 42e7a03d3bad..8b57b3046107
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   4 +
+ Documentation/dev-tools/kunit/start.rst            |  11 +-
+ .../bindings/display/bridge/chipone,icn6211.yaml   |   1 -
+ .../bindings/display/bridge/toshiba,tc358762.yaml  |   1 -
+ .../bindings/display/panel/panel-mipi-dbi-spi.yaml |   2 +
+ .../bindings/net/ethernet-controller.yaml          |   6 +
+ Documentation/devicetree/bindings/net/micrel.txt   |  17 -
+ .../devicetree/bindings/net/xilinx_axienet.txt     |   8 +-
+ Documentation/driver-api/dma-buf.rst               |   6 +
+ Documentation/networking/dsa/dsa.rst               |  64 +--
+ MAINTAINERS                                        |  18 +-
+ arch/arm64/include/asm/cputype.h                   |   2 +
+ arch/arm64/include/asm/el2_setup.h                 |   2 +-
+ arch/arm64/kernel/alternative.c                    |   6 +-
+ arch/arm64/kernel/elfcore.c                        |  47 +-
+ arch/arm64/kernel/hw_breakpoint.c                  |   2 +-
+ arch/arm64/kernel/module-plts.c                    |   2 +-
+ arch/arm64/kernel/patching.c                       |   4 +-
+ arch/arm64/kernel/proton-pack.c                    |   1 +
+ arch/arm64/kernel/smp.c                            |   2 +-
+ arch/arm64/kernel/suspend.c                        |   2 +-
+ arch/arm64/mm/init.c                               |   4 +-
+ arch/powerpc/include/asm/kvm_book3s_64.h           |  12 -
+ arch/powerpc/include/asm/kvm_ppc.h                 |  12 +
+ arch/powerpc/include/asm/page.h                    |   6 +-
+ arch/powerpc/include/asm/setup.h                   |   2 +
+ arch/powerpc/include/asm/static_call.h             |   1 +
+ arch/powerpc/kernel/exceptions-64s.S               |   4 +
+ arch/powerpc/kernel/setup_64.c                     |  28 +
+ arch/powerpc/kvm/Kconfig                           |   9 +
+ arch/powerpc/kvm/book3s_64_entry.S                 |  10 +-
+ arch/powerpc/kvm/book3s_hv.c                       |  41 +-
+ arch/powerpc/kvm/book3s_pr.c                       |  26 +-
+ arch/powerpc/kvm/book3s_pr_papr.c                  |  20 +
+ arch/powerpc/kvm/powerpc.c                         |  17 +
+ arch/powerpc/mm/mem.c                              |   2 +-
+ arch/powerpc/mm/numa.c                             |   2 +-
+ arch/powerpc/platforms/pseries/setup.c             |  13 +-
+ arch/powerpc/platforms/pseries/vas-sysfs.c         |   6 +-
+ arch/x86/events/intel/core.c                       |   9 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220411
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=92b8aa6d18f7a9ae36a0f71d31742aeef201207a

### Commit Message
```
[PATCH] Bluetooth: fix dangling sco_conn and use-after-free in
 sco_sock_timeout

Connecting the same socket twice consecutively in sco_sock_connect()
could lead to a race condition where two sco_conn objects are created
but only one is associated with the socket. If the socket is closed
before the SCO connection is established, the timer associated with the
dangling sco_conn object won't be canceled. As the sock object is being
freed, the use-after-free problem happens when the timer callback
function sco_sock_timeout() accesses the socket. Here's the call trace:

dump_stack+0x107/0x163
? refcount_inc+0x1c/
print_address_description.constprop.0+0x1c/0x47e
? refcount_inc+0x1c/0x7b
kasan_report+0x13a/0x173
? refcount_inc+0x1c/0x7b
check_memory_region+0x132/0x139
refcount_inc+0x1c/0x7b
sco_sock_timeout+0xb2/0x1ba
process_one_work+0x739/0xbd1
? cancel_delayed_work+0x13f/0x13f
? __raw_spin_lock_init+0xf0/0xf0
? to_kthread+0x59/0x85
worker_thread+0x593/0x70e
kthread+0x346/0x35a
? drain_workqueue+0x31a/0x31a
? kthread_bind+0x4b/0x4b
ret_from_fork+0x1f/0x30

Link: https://syzkaller.appspot.com/bug?extid=2bef95d3ab4daa10155b
Reported-by: syzbot+2bef95d3ab4daa10155b@syzkaller.appspotmail.com
Fixes: e1dee2c1de2b ("Bluetooth: fix repeated calls to sco_sock_kill")
Signed-off-by: Ying Hsu <yinghsu@chromium.org>
Reviewed-by: Joseph Hwang <josephsih@chromium.org>
Signed-off-by: Marcel Holtmann <marcel@holtmann.org>
---
 net/bluetooth/sco.c | 21 +++++++++++++--------
 1 file changed, 13 insertions(+), 8 deletions(-)
```

### File: `net/bluetooth/sco.c`

**Changed lines:**
```diff
-	if (sk->sk_state != BT_OPEN && sk->sk_state != BT_BOUND)
-		return -EBADFD;
+	lock_sock(sk);
+	if (sk->sk_state != BT_OPEN && sk->sk_state != BT_BOUND) {
+		err = -EBADFD;
+		goto done;
+	}
-	if (sk->sk_type != SOCK_SEQPACKET)
-		return -EINVAL;
+	if (sk->sk_type != SOCK_SEQPACKET) {
+		err = -EINVAL;
+		goto done;
+	}
-	if (!hdev)
-		return -EHOSTUNREACH;
+	if (!hdev) {
+		err = -EHOSTUNREACH;
+		goto done;
+	}
-	lock_sock(sk);
-
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c9c3395d5e3dcc6daee66c6908354d47bf98cb0c

### Commit Message
```
[PATCH] Linux 6.2

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc8
+EXTRAVERSION =
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e4cf7c25bae5c3b5089a3c23a897f450149caef2

### Commit Message
```
[PATCH 1/8] kconfig: Add static text for search information in help
 menu

Add few static text to explain how one can bring up the search dialog
box by pressing the forward slash key anywhere on this interface.

Signed-off-by: Bhaskar Chowdhury <unixbhaskar@gmail.com>
Acked-by: Randy Dunlap <rdunlap@infradead.org>
Signed-off-by: Masahiro Yamada <masahiroy@kernel.org>
---
 scripts/kconfig/mconf.c | 6 ++++++
 1 file changed, 6 insertions(+)
```

### File: `scripts/kconfig/mconf.c`

**Changed lines:**
```diff
+
+"Search\n"
+"-------\n"
+"Pressing the forward-slash (/) anywhere brings up a search dialog box.\n"
+"\n"
+
```

### File: `include/asm-generic/vmlinux.lds.h`

**Changed lines:**
```diff
+/*
+ * Discard .note.GNU-stack, which is emitted as PROGBITS by the compiler.
+ * Otherwise, the type of .notes section would become PROGBITS instead of NOTES.
+ */
+	/DISCARD/ : { *(.note.GNU-stack) }				\
```

### File: `.gitignore`

**Changed lines:**
```diff
+*.rpm
```

### File: `scripts/Makefile.package`

**Changed lines:**
```diff
+	@echo '  srcrpm-pkg          - Build only the source kernel RPM package'
```

### File: `scripts/Makefile.modpost`

**Changed lines:**
```diff
+ifneq ($(KBUILD_MODPOST_WARN)$(missing-input),)
+modpost-args += -w
+endif
+
+# Read out modules.order to pass in modpost.
+# Otherwise, allmodconfig would fail with "Argument list too long".
+ifdef KBUILD_MODULES
+modpost-args += -T $(MODORDER)
+modpost-deps += $(MODORDER)
+endif
+
-ifneq ($(KBUILD_MODPOST_WARN)$(missing-input),)
-modpost-args += -w
-endif
-
-ifdef KBUILD_MODULES
-modpost-args += -T $(MODORDER)
-modpost-deps += $(MODORDER)
-endif
-
-# Read out modules.order to pass in modpost.
-# Otherwise, allmodconfig would fail with "Argument list too long".
```

### File: `scripts/package/mkspec`

**Changed lines:**
```diff
-$S	BuildRequires: bc binutils bison dwarves elfutils-libelf-devel flex
+$S	BuildRequires: bc binutils bison dwarves
+$S	BuildRequires: (elfutils-libelf-devel or libelf-devel) flex
```

### File: `Makefile`

**Changed lines:**
```diff
-single-targets := %.a %.i %.rsi %.ko %.lds %.ll %.lst %.mod %.o %.s %.symtypes %/
+single-targets := %.a %.i %.ko %.lds %.ll %.lst %.mod %.o %.rsi %.s %.symtypes %/
```

### File: `scripts/basic/fixdep.c`

**Changed lines:**
```diff
-#include <stdarg.h>
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a2ac591cb4d83e1f2d4b4adb3c14b2c79764650a

### Commit Message
```
[PATCH] Bluetooth: Fix UAF in hci_conn_hash_flush again

Commit 06149746e720 ("Bluetooth: hci_conn: Add support for linking
multiple hcon") reintroduced a previously fixed bug [1] ("KASAN:
slab-use-after-free Read in hci_conn_hash_flush"). This bug was
originally fixed by commit 5dc7d23e167e ("Bluetooth: hci_conn: Fix
possible UAF").

The hci_conn_unlink function was added to avoid invalidating the link
traversal caused by successive hci_conn_del operations releasing extra
connections. However, currently hci_conn_unlink itself also releases
extra connections, resulted in the reintroduced bug.

This patch follows a more robust solution for cleaning up all
connections, by repeatedly removing the first connection until there are
none left. This approach does not rely on the inner workings of
hci_conn_del and ensures proper cleanup of all connections.

Meanwhile, we need to make sure that hci_conn_del never fails. Indeed it
doesn't, as it now always returns zero. To make this a bit clearer, this
patch also changes its return type to void.

Reported-by: syzbot+8bb72f86fc823817bc5d@syzkaller.appspotmail.com
Closes: https://lore.kernel.org/linux-bluetooth/000000000000aa920505f60d25ad@google.com/
Fixes: 06149746e720 ("Bluetooth: hci_conn: Add support for linking multiple hcon")
Signed-off-by: Ruihan Li <lrh2000@pku.edu.cn>
Co-developed-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 include/net/bluetooth/hci_core.h |  2 +-
 net/bluetooth/hci_conn.c         | 33 +++++++++++++++++++++-----------
 2 files changed, 23 insertions(+), 12 deletions(-)
```

### File: `include/net/bluetooth/hci_core.h`

**Changed lines:**
```diff
-int hci_conn_del(struct hci_conn *conn);
+void hci_conn_del(struct hci_conn *conn);
```

### File: `net/bluetooth/hci_conn.c`

**Changed lines:**
```diff
+			/* If hdev is down it means
+			 * hci_dev_close_sync/hci_conn_hash_flush is in progress
+			 * and links don't need to be cleanup as all connections
+			 * would be cleanup.
+			 */
+			if (!test_bit(HCI_UP, &hdev->flags))
+				continue;
+
-int hci_conn_del(struct hci_conn *conn)
+void hci_conn_del(struct hci_conn *conn)
-
-	return 0;
-	struct hci_conn_hash *h = &hdev->conn_hash;
-	struct hci_conn *c, *n;
+	struct list_head *head = &hdev->conn_hash.list;
+	struct hci_conn *conn;
-	list_for_each_entry_safe(c, n, &h->list, list) {
-		c->state = BT_CLOSED;
-
-		hci_disconn_cfm(c, HCI_ERROR_LOCAL_HOST_TERM);
+	/* We should not traverse the list here, because hci_conn_del
+	 * can remove extra links, which may cause the list traversal
+	 * to hit items that have already been released.
+	 */
+	while ((conn = list_first_entry_or_null(head,
+						struct hci_conn,
+						list)) != NULL) {
+		conn->state = BT_CLOSED;
+		hci_disconn_cfm(conn, HCI_ERROR_LOCAL_HOST_TERM);
-		hci_conn_unlink(c);
-		hci_conn_del(c);
+		hci_conn_unlink(conn);
+		hci_conn_del(conn);
```
