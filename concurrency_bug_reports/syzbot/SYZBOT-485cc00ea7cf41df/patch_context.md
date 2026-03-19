# Patch Context: SYZBOT-485cc00ea7cf41df

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=fbf252e0967821ce890e23359d00c30132876014

### Commit Message
```
[PATCH] Add linux-next specific files for 20211216

Signed-off-by: Mark Brown <broonie@kernel.org>
---
 Next/SHA1s        |   349 ++
 Next/Trees        |   350 ++
 Next/merge.log    | 11339 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12039 insertions(+)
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
+origin		2b14864acbaaf03d9c01982e243a84632524c3ac
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	e851dfae4371d3c751f1e18e8eb5eba993de1467
+arc-current	b9cac915c541749864acf02fa7f1b675d6048374
+arm-current	418ace9992a7647c446ed3186df40cf165b67298
+arm64-fixes	4bfe24b6beb3f2d9426f8ee7b1946dc967a9d0a9
+arm-soc-fixes	865ed67ab955428b9aa771d8b4f1e4fb7fd08945
+drivers-memory-fixes	8c5ba21c16bd7f8e23b8740dead6eaf164b8caa0
+tee-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+m68k-current	8a3c0a74ae87473589cb881a3854948d40000b7a
+powerpc-fixes	8734b41b3efe0fc6082c1937b0e88556c396dc96
+s390-fixes	85bf17b28f97ca2749968d8786dc423db320d9c2
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		ef8a0f6eab1ca5d1a75c242c5c7b9d386735fa0a
+bpf		e523102cb719cbad1673b6aa2a4d5c1fa6f13799
+ipsec		7770a39d7c63faec6c4f33666d49a8cb664d0482
+netfilter	ebb966d3bdfed581ecccbb4a7432341baf7619b4
+ipvs		a50e659b2a1be14784e80f8492aab177e67c53a2
+wireless-drivers	f7d55d2e439fa4430755d69a5d7ad16d43a5ebe6
+mac80211	3dd7d40b43663f58d11ee7a3d3798813b26a48f1
+rdma-fixes	10467ce09fefa2e74359f5b2ab1efb8909402f19
+sound-current	f7ac570d0f026cf5475d4cc4d8040bd947980b3a
+sound-asoc-fixes	0d8c447c77f08414fff7c30963a240f654acb12b
+regmap-fixes	459e1cd0d5ec360fb7e601701fbc1179e33de517
+regulator-fixes	85223d609c99eaa07cc598632b426cb33753526f
+spi-fixes	ca0911ee2b35e7ad62ecb629befaf3f78d00923a
+pci-current	87620512681a20ef24ece85ac21ff90c9efed37d
+driver-core.current	136057256686de39cc3a07c2e39ef6bc43003ff6
+tty.current	6c33ff728812aa18792afffaf2c9873b898e7512
+usb.current	ca4d8344a72b91fb9d4c8bfbc22204b4c09c5d8f
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	2b503c8598d1b232e7fc7526bce9326d92331541
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		f0ae8685b2858fc1dabf5ea743642abb5f242375
+staging.current	d58071a8a76d779eedab38033ae4c821c30295a5
+iio-fixes	893621e0606747c5bbefcaf2794d12c7aa6212b7
+char-misc.current	2585cf9dfaaddf00b069673f27bb3f8530e2039c
+soundwire-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+thunderbolt-fixes	2585cf9dfaaddf00b069673f27bb3f8530e2039c
+input-current	12f247ab590a08856441efdbd351cf2cc8f60a2d
+crypto-current	beaaaa37c664e9afdf2913aee19185d8e3793b50
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+modules-fixes	2a987e65025e2b79c6d453b78cb5985ac6e5eb26
+dmaengine-fixes	822c9f2b833c53fc67e8adf6f63ecc3ea24d502c
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	27a030e8729255b2068f35c1cd609b532b263311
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
+wireless-drivers	git	git://git.kernel.org/pub/scm/linux/kernel/git/kvalo/wireless-drivers.git#master
+mac80211	git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#for-usb-fixes
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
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
+Thu, 16 Dec 2021 05:52:36 +0000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  65% (4775/7248)
+HEAD is now at 5472f14a37421 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost
+Merging origin/master (2b14864acbaaf Merge tag 'ceph-for-5.16-rc6' of git://github.com/ceph/ceph-client)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 5472f14a37421..2b14864acbaaf
+Fast-forward (no commit created; -m option ignored)
+ arch/s390/configs/debug_defconfig     |  2 ++
+ arch/s390/configs/defconfig           |  2 ++
+ arch/s390/kernel/ftrace.c             |  2 --
+ arch/s390/kernel/irq.c                |  9 +++++----
+ arch/s390/kernel/machine_kexec_file.c | 38 +++++++++++++++++++++++++++++++----
+ drivers/hv/Kconfig                    |  1 +
+ fs/ceph/caps.c                        | 16 +++++++--------
+ fs/ceph/file.c                        | 20 ++++++++++++++----
+ fs/ceph/mds_client.c                  |  3 +--
+ scripts/recordmcount.pl               |  2 +-
+ 10 files changed, 70 insertions(+), 25 deletions(-)
+Merging fixes/fixes (d06c942efea40 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging kbuild-current/fixes (e851dfae4371d Merge tag 'kgdb-5.16-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/danielt/linux)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (b9cac915c5417 ARC: thread_info.h: correct two typos in a comment)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Merge made by the 'recursive' strategy.
+ arch/arc/include/asm/thread_info.h | 4 ++--
+ 1 file changed, 2 insertions(+), 2 deletions(-)
+Merging arm-current/fixes (418ace9992a76 ARM: 9156/1: drop cc-option fallbacks for architecture selection)
+$ git merge -m Merge branch 'fixes' of git://git.armlinux.org.uk/~rmk/linux-arm.git arm-current/fixes
+Already up to date.
+Merging arm64-fixes/for-next/fixes (4bfe24b6beb3f arm64: kexec: Fix missing error code 'ret' warning in load_other_segments())
+$ git merge -m Merge branch 'for-next/fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux arm64-fixes/for-next/fixes
+Merge made by the 'recursive' strategy.
+ arch/arm64/kernel/machine_kexec_file.c | 1 +
+ arch/arm64/mm/mmu.c                    | 7 +++++++
+ 2 files changed, 8 insertions(+)
+Merging arm-soc-fixes/arm/fixes (865ed67ab9554 firmware: arm_scpi: Fix string overflow in SCPI genpd driver)
+$ git merge -m Merge branch 'arm/fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git arm-soc-fixes/arm/fixes
+Auto-merging arch/arm64/boot/dts/apple/t8103.dtsi
+Merge made by the 'recursive' strategy.
+ .../devicetree/bindings/i2c/apple,i2c.yaml         |  8 +++---
+ arch/arm/boot/dts/imx6qp-prtwd3.dts                |  2 ++
+ arch/arm/boot/dts/imx6ull-pinfunc.h                |  2 +-
+ arch/arm/boot/dts/ls1021a-tsn.dts                  |  2 ++
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20211216
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=c97a747efc93f94a4ad6c707972dfbf8d774edf9

### Commit Message
```
[PATCH] Bluetooth: btusb: Cancel sync commands for certain URB errors

Cancel sync commands when transmission of URBs fail. This is done for
both failures to send a command URB and also when the interrupt URB used
to retrieve a response fails.

This approach is sufficient to quickly deal with certain errors such as
a device being disconnected while synchronous commands are done during
initialization.

Signed-off-by: Benjamin Berg <bberg@redhat.com>
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 drivers/bluetooth/btusb.c | 11 +++++++++--
 1 file changed, 9 insertions(+), 2 deletions(-)
```

### File: `drivers/bluetooth/btusb.c`

**Changed lines:**
```diff
+		if (err != -EPERM)
+			hci_cmd_sync_cancel(hdev, -err);
+		if (err != -EPERM)
+			hci_cmd_sync_cancel(hdev, -err);
-	if (!urb->status)
+	if (!urb->status) {
-	else
+	} else {
+		if (hci_skb_pkt_type(skb) == HCI_COMMAND_PKT)
+			hci_cmd_sync_cancel(hdev, -urb->status);
+	}
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=744451c162a514044a912cbbd64b7a386035cc5b

### Commit Message
```
[PATCH] Bluetooth: hci_sync: Push sync command cancellation to
 workqueue

syzbot reported that hci_cmd_sync_cancel may sleep from the wrong
context. To avoid this, create a new work item that pushes the relevant
parts into a different context.

Note that we keep the old implementation with the name
__hci_cmd_sync_cancel as the sleeping behaviour is desired in some
cases.

Reported-and-tested-by: syzbot+485cc00ea7cf41dfdbf1@syzkaller.appspotmail.com
Fixes: c97a747efc93 ("Bluetooth: btusb: Cancel sync commands for certain URB errors")
Signed-off-by: Benjamin Berg <bberg@redhat.com>
Signed-off-by: Marcel Holtmann <marcel@holtmann.org>
---
 include/net/bluetooth/hci_core.h |  1 +
 include/net/bluetooth/hci_sync.h |  1 +
 net/bluetooth/hci_core.c         |  2 +-
 net/bluetooth/hci_request.c      |  2 +-
 net/bluetooth/hci_sync.c         | 27 ++++++++++++++++++++++++++-
 5 files changed, 30 insertions(+), 3 deletions(-)
```

### File: `include/net/bluetooth/hci_core.h`

**Changed lines:**
```diff
+	struct work_struct	cmd_sync_cancel_work;
```

### File: `include/net/bluetooth/hci_sync.h`

**Changed lines:**
```diff
+void __hci_cmd_sync_cancel(struct hci_dev *hdev, int err);
```

### File: `net/bluetooth/hci_core.c`

**Changed lines:**
```diff
-				hci_cmd_sync_cancel(hdev, -res);
+				__hci_cmd_sync_cancel(hdev, -res);
```

### File: `net/bluetooth/hci_request.c`

**Changed lines:**
```diff
-	hci_cmd_sync_cancel(hdev, ENODEV);
+	__hci_cmd_sync_cancel(hdev, ENODEV);
```

### File: `net/bluetooth/hci_sync.c`

**Changed lines:**
```diff
+static void hci_cmd_sync_cancel_work(struct work_struct *work)
+{
+	struct hci_dev *hdev = container_of(work, struct hci_dev, cmd_sync_cancel_work);
+
+	cancel_delayed_work_sync(&hdev->cmd_timer);
+	cancel_delayed_work_sync(&hdev->ncmd_timer);
+	atomic_set(&hdev->cmd_cnt, 1);
+
+	wake_up_interruptible(&hdev->req_wait_q);
+}
+
+
+	INIT_WORK(&hdev->cmd_sync_cancel_work, hci_cmd_sync_cancel_work);
-void hci_cmd_sync_cancel(struct hci_dev *hdev, int err)
+void __hci_cmd_sync_cancel(struct hci_dev *hdev, int err)
+
+void hci_cmd_sync_cancel(struct hci_dev *hdev, int err)
+{
+	bt_dev_dbg(hdev, "err 0x%2.2x", err);
+
+	if (hdev->req_status == HCI_REQ_PEND) {
+		hdev->req_result = err;
+		hdev->req_status = HCI_REQ_CANCELED;
+
+		queue_work(hdev->workqueue, &hdev->cmd_sync_cancel_work);
+	}
+}
```
