# Patch Context: SYZBOT-c715e1bd8dfbcb1a

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=2e846cd83f6285f4fee49389954b1b1215f5e504

### Commit Message
```
[PATCH] Bluetooth: ISO: Add support for connecting multiple BISes

It is required for some configurations to have multiple BISes as part
of the same BIG.

Similar to the flow implemented for unicast, DEFER_SETUP will also be
used to bind multiple BISes for the same BIG, before starting Periodic
Advertising and creating the BIG.

The user will have to open a new socket for each BIS. By setting the
BT_DEFER_SETUP socket option and calling connect, a new connection
will be added for the BIG and advertising handle set by the socket
QoS parameters. Since all BISes will be bound for the same BIG and
advertising handle, the socket QoS options and base parameters should
match for all connections.

By calling connect on a socket that does not have the BT_DEFER_SETUP
option set, periodic advertising will be started and the BIG will
be created, with a BIS for each previously bound connection. Since
a BIG cannot be reconfigured with additional BISes after creation,
no more connections can be bound for the BIG after the start periodic
advertising and create BIG commands have been queued.

The bis_cleanup function has also been updated, so that the advertising
set and the BIG will not be terminated unless there are no more
bound or connected BISes.

The HCI_CONN_BIG_CREATED connection flag has been added to indicate
that the BIG has been successfully created. This flag is checked at
bis_cleanup, so that the BIG is only terminated if the
HCI_LE_Create_BIG_Complete has been received.

This implementation has been tested on hardware, using the "isotest"
tool with an additional command line option, to specify the number of
BISes to create as part of the desired BIG:

    tools/isotest -i hci0 -s 00:00:00:00:00:00 -N 2 -G 1 -T 1

The btmon log shows that a BIG containing 2 BISes has been created:

< HCI Command: LE Create Broadcast Isochronous Group (0x08|0x0068) plen 31
        Handle: 0x01
        Advertising Handle: 0x01
        Number of BIS: 2
        SDU Interval: 10000 us (0x00
```

### File: `include/net/bluetooth/hci_core.h`

**Changed lines:**
```diff
+	HCI_CONN_BIG_CREATED,
+static inline struct hci_conn *
+hci_conn_hash_lookup_per_adv_bis(struct hci_dev *hdev,
+				 bdaddr_t *ba,
+				 __u8 big, __u8 bis)
+{
+	struct hci_conn_hash *h = &hdev->conn_hash;
+	struct hci_conn  *c;
+
+	rcu_read_lock();
+
+	list_for_each_entry_rcu(c, &h->list, list) {
+		if (bacmp(&c->dst, ba) || c->type != ISO_LINK ||
+			!test_bit(HCI_CONN_PER_ADV, &c->flags))
+			continue;
+
+		if (c->iso_qos.bcast.big == big &&
+		    c->iso_qos.bcast.bis == bis) {
+			rcu_read_unlock();
+			return c;
+		}
+	}
+	rcu_read_unlock();
+
+	return NULL;
+}
+
+struct hci_conn *hci_bind_bis(struct hci_dev *hdev, bdaddr_t *dst,
+			      struct bt_iso_qos *qos,
+			      __u8 base_len, __u8 *base);
```

### File: `net/bluetooth/hci_conn.c`

**Changed lines:**
```diff
+	bool big_term;
-	/* Check if ISO connection is a BIS and terminate BIG if there are
-	 * no other connections using it.
-	 */
-	hci_conn_hash_list_state(hdev, find_bis, ISO_LINK, BT_CONNECTED, d);
-	if (d->count)
+	/* Only terminate BIG if it has been created */
+	if (!d->big_term)
-static int hci_le_terminate_big(struct hci_dev *hdev, u8 big, u8 bis)
+static int hci_le_terminate_big(struct hci_dev *hdev, struct hci_conn *conn)
-	bt_dev_dbg(hdev, "big 0x%2.2x bis 0x%2.2x", big, bis);
+	bt_dev_dbg(hdev, "big 0x%2.2x bis 0x%2.2x", conn->iso_qos.bcast.big,
+		   conn->iso_qos.bcast.bis);
-	d->big = big;
-	d->bis = bis;
+	d->big = conn->iso_qos.bcast.big;
+	d->bis = conn->iso_qos.bcast.bis;
+	d->big_term = test_and_clear_bit(HCI_CONN_BIG_CREATED, &conn->flags);
+	struct hci_conn *bis;
-		hci_le_terminate_big(hdev, conn->iso_qos.bcast.big,
-				     conn->iso_qos.bcast.bis);
+		/* Check if ISO connection is a BIS and terminate advertising
+		 * set and BIG if there are no other connections using it.
+		 */
+		bis = hci_conn_hash_lookup_bis(hdev, BDADDR_ANY,
+					       conn->iso_qos.bcast.big,
+					       conn->iso_qos.bcast.bis);
+		if (bis)
+			return;
+
+		hci_le_terminate_big(hdev, conn);
-				    struct bt_iso_qos *qos)
+				    struct bt_iso_qos *qos, __u8 base_len,
+				    __u8 *base)
-	struct iso_list_data data;
-	data.big = qos->bcast.big;
-	data.bis = qos->bcast.bis;
-	data.count = 0;
-
-	/* Check if there is already a matching BIG/BIS */
-	hci_conn_hash_list_state(hdev, bis_list, ISO_LINK, BT_BOUND, &data);
-	if (data.count)
+	/* Check if the LE Create BIG command has already been sent */
+	conn = hci_conn_hash_lookup_per_adv_bis(hdev, dst, qos->bcast.big,
+						qos->bcast.big);
+	if (conn)
-	conn = hci_conn_hash_lookup_bis(hdev, dst, qos->bcast.big, qos->bcast.bis);
-	if (conn)
+	/* Check BIS settings against other bound BISes, since all
+	 * BISes in a BIG must have the same value for all parameters
... (truncated)
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
+	__u8 bis_idx = 0;
+	rcu_read_lock();
-	conn = hci_conn_hash_lookup_big(hdev, ev->handle);
-	if (!conn)
-		goto unlock;
+	/* Connect all BISes that are bound to the BIG */
+	list_for_each_entry_rcu(conn, &hdev->conn_hash.list, list) {
+		if (bacmp(&conn->dst, BDADDR_ANY) ||
+		    conn->type != ISO_LINK ||
+		    conn->iso_qos.bcast.big != ev->handle)
+			continue;
-	if (conn->type != ISO_LINK) {
-		bt_dev_err(hdev,
-			   "Invalid connection link type handle 0x%2.2x",
-			   ev->handle);
-		goto unlock;
-	}
+		conn->handle = __le16_to_cpu(ev->bis_handle[bis_idx++]);
-	if (ev->num_bis)
-		conn->handle = __le16_to_cpu(ev->bis_handle[0]);
+		if (!ev->status) {
+			conn->state = BT_CONNECTED;
+			set_bit(HCI_CONN_BIG_CREATED, &conn->flags);
+			rcu_read_unlock();
+			hci_debugfs_create_conn(conn);
+			hci_conn_add_sysfs(conn);
+			hci_iso_setup_path(conn);
+			rcu_read_lock();
+			continue;
+		}
-	if (!ev->status) {
-		conn->state = BT_CONNECTED;
-		hci_debugfs_create_conn(conn);
-		hci_conn_add_sysfs(conn);
-		hci_iso_setup_path(conn);
-		goto unlock;
+		hci_connect_cfm(conn, ev->status);
+		rcu_read_unlock();
+		hci_conn_del(conn);
+		rcu_read_lock();
-	hci_connect_cfm(conn, ev->status);
-	hci_conn_del(conn);
+	if (!ev->status && !bis_idx)
+		/* If no BISes have been connected for the BIG,
+		 * terminate. This is in case all bound connections
+		 * have been closed before the BIG creation
+		 * has completed.
+		 */
+		hci_le_terminate_big_sync(hdev, ev->handle,
+					  HCI_ERROR_LOCAL_HOST_TERM);
... (truncated)
```

### File: `net/bluetooth/iso.c`

**Changed lines:**
```diff
-	hcon = hci_connect_bis(hdev, &iso_pi(sk)->dst,
-			       le_addr_type(iso_pi(sk)->dst_type),
-			       &iso_pi(sk)->qos, iso_pi(sk)->base_len,
-			       iso_pi(sk)->base);
-	if (IS_ERR(hcon)) {
-		err = PTR_ERR(hcon);
-		goto unlock;
+	/* Just bind if DEFER_SETUP has been set */
+	if (test_bit(BT_SK_DEFER_SETUP, &bt_sk(sk)->flags)) {
+		hcon = hci_bind_bis(hdev, &iso_pi(sk)->dst,
+				    &iso_pi(sk)->qos, iso_pi(sk)->base_len,
+				    iso_pi(sk)->base);
+		if (IS_ERR(hcon)) {
+			err = PTR_ERR(hcon);
+			goto unlock;
+		}
+	} else {
+		hcon = hci_connect_bis(hdev, &iso_pi(sk)->dst,
+				       le_addr_type(iso_pi(sk)->dst_type),
+				       &iso_pi(sk)->qos, iso_pi(sk)->base_len,
+				       iso_pi(sk)->base);
+		if (IS_ERR(hcon)) {
+			err = PTR_ERR(hcon);
+			goto unlock;
+		}
+	} else if (test_bit(BT_SK_DEFER_SETUP, &bt_sk(sk)->flags)) {
+		iso_sock_clear_timer(sk);
+		sk->sk_state = BT_CONNECT;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=acab8ff29a2a226409cfe04e6d2e0896928c1b3a

### Commit Message
```
[PATCH] Bluetooth: ISO: Fix invalid context error

This moves the hci_le_terminate_big_sync call from rx_work
to cmd_sync_work, to avoid calling sleeping function from
an invalid context.

Reported-by: syzbot+c715e1bd8dfbcb1ab176@syzkaller.appspotmail.com
Fixes: a0bfde167b50 ("Bluetooth: ISO: Add support for connecting multiple BISes")
Signed-off-by: Iulia Tanasescu <iulia.tanasescu@nxp.com>
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 net/bluetooth/hci_event.c | 15 ++++++++++++---
 1 file changed, 12 insertions(+), 3 deletions(-)
```

### File: `net/bluetooth/hci_event.c`

**Changed lines:**
```diff
+static int hci_iso_term_big_sync(struct hci_dev *hdev, void *data)
+{
+	u8 handle = PTR_UINT(data);
+
+	return hci_le_terminate_big_sync(hdev, handle,
+					 HCI_ERROR_LOCAL_HOST_TERM);
+}
+
+	rcu_read_unlock();
+
-		hci_le_terminate_big_sync(hdev, ev->handle,
-					  HCI_ERROR_LOCAL_HOST_TERM);
+		hci_cmd_sync_queue(hdev, hci_iso_term_big_sync,
+				   UINT_PTR(ev->handle), NULL);
-	rcu_read_unlock();
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=56585460cc2ec44fc5d66924f0a116f57080f0dc

### Commit Message
```
[PATCH] Add linux-next specific files for 20230830

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   367 +
 Next/Trees        |   369 +
 Next/merge.log    | 17094 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 17831 insertions(+)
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
+origin		b96a3e9142fdf346b05b20e867b4f0dfca119e96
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
+net		bd6c11bc43c496cddfc6cf603b5d45365606dbd5
+bpf		90ca51e8c654699b672ba61aeaa418dfb3252e5e
+ipsec		f3ec2b5d879ef5bbcb24678914641343cb6399a2
+netfilter	931abcdcad1024df0cdcd9d7d114c4d3a28bc09c
+ipvs		931abcdcad1024df0cdcd9d7d114c4d3a28bc09c
+wireless	b98c16107cc1647242abbd11f234c05a3a5864f6
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+sound-current	358040e3807754944dbddf948a23c6d914297ed7
+sound-asoc-fixes	9ff9bd9ce7f3dfabd5e0e85c3f770f4858037fea
+regmap-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+regulator-fixes	35d0d2350d774fecf596cfb2fb050559fe5e1850
+spi-fixes	1690a28dff8b9598d1938e2f0d7dc771bd3f60a7
+pci-current	cc22522fd55e257c86d340ae9aedc122e705a435
+driver-core.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+tty.current	b320441c04c9bea76cbee1196ae55c20288fd7a6
+usb.current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+usb-serial-fixes	706a741595047797872e669b3101429ab8d378ef
+phy		52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+staging.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+iio-fixes	34477b2d710ad203eb67103806970b2c21e718ec
+counter-current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+char-misc.current	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+soundwire-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+thunderbolt-fixes	706a741595047797872e669b3101429ab8d378ef
+input-current	eb09074bdb05ffd6bfe77f8b4a41b76ef78c997b
+crypto-current	85b9bf9a514d991fcecb118d0a8a35e754ff9265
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
+Wed, 30 Aug 2023 08:09:42 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  48% (6461/13247)
+HEAD is now at 6f49693a6c85 Merge tag 'smp-core-2023-08-28' of git://git.kernel.org/pub/scm/linux/kernel/git/tip/tip
+Merging origin/master (b96a3e9142fd Merge tag 'mm-stable-2023-08-28-18-26' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 6f49693a6c85..b96a3e9142fd
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/debugfs-driver-qat       |   61 +
+ Documentation/ABI/testing/sysfs-driver-ccp         |   18 +
+ .../ABI/testing/sysfs-driver-chromeos-acpi         |   17 +-
+ Documentation/ABI/testing/sysfs-kernel-mm-damon    |   40 +-
+ .../ABI/testing/sysfs-memory-page-offline          |    4 +-
+ .../ABI/testing/sysfs-platform-power-on-reason     |   12 +
+ Documentation/admin-guide/cgroup-v1/memory.rst     |    2 -
+ Documentation/admin-guide/kdump/vmcoreinfo.rst     |   14 +-
+ Documentation/admin-guide/kernel-parameters.txt    |   15 +-
+ Documentation/admin-guide/mm/damon/usage.rst       |   76 +-
+ Documentation/admin-guide/mm/ksm.rst               |   27 +-
+ Documentation/admin-guide/mm/memory-hotplug.rst    |   14 +-
+ Documentation/admin-guide/mm/userfaultfd.rst       |   15 +
+ Documentation/admin-guide/mm/zswap.rst             |   14 +-
+ Documentation/arch/arm64/silicon-errata.rst        |   19 +-
+ Documentation/arch/arm64/sme.rst                   |    2 +-
+ Documentation/arch/index.rst                       |    2 +-
+ Documentation/{ => arch}/s390/3270.ChangeLog       |    0
+ Documentation/{ => arch}/s390/3270.rst             |    4 +-
+ Documentation/{ => arch}/s390/cds.rst              |    2 +-
+ Documentation/{ => arch}/s390/common_io.rst        |    2 +-
+ Documentation/{ => arch}/s390/config3270.sh        |    0
+ Documentation/{ => arch}/s390/driver-model.rst     |    0
+ Documentation/{ => arch}/s390/features.rst         |    0
+ Documentation/{ => arch}/s390/index.rst            |    0
+ Documentation/{ => arch}/s390/monreader.rst        |    0
+ Documentation/{ => arch}/s390/pci.rst              |    2 +-
+ Documentation/{ => arch}/s390/qeth.rst             |    0
+ Documentation/{ => arch}/s390/s390dbf.rst          |    0
+ Documentation/{ => arch}/s390/text_files.rst       |    0
+ Documentation/{ => arch}/s390/vfio-ap-locking.rst  |    0
+ Documentation/{ => arch}/s390/vfio-ap.rst          |    0
+ Documentation/{ => arch}/s390/vfio-ccw.rst         |    2 +-
+ Documentation/{ => arch}/s390/zfcpdump.rst         |    0
+ Documentation/arch/x86/boot.rst                    |    2 +-
+ Documentation/block/biovecs.rst                    |    1 +
+ Documentation/bpf/bpf_design_QA.rst                |    5 -
+ Documentation/bpf/bpf_devel_QA.rst                 |   10 +-
+ Documentation/bpf/btf.rst                          |    4 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230830
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1f6ce8392d6ff486af5ca96df9ded5882c4b6977

### Commit Message
```
[PATCH] Add linux-next specific files for 20230613

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   365 ++
 Next/Trees        |   367 ++
 Next/merge.log    | 13605 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14338 insertions(+)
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
+origin		fb054096aea0576f0c0a61c598e5e9676443ee86
+fixes		ac9a78681b921877518763ba0e89202254349d1b
+mm-hotfixes	10c34df9fc008c0ed0a81fdaf4288ea6c5e29297
+kbuild-current	f1fcbaa18b28dec10281551dfe6ed3a3ed80e3d6
+arc-current	30a0b95b1335e12efef89dd78518ed3e4a71a763
+arm-current	2b951b0efbaa6c805854b60c11f08811054d50cd
+arm64-fixes	0e2aba694866b451db0932a6706683c48379134c
+arm-soc-fixes	5cdd5ec176544a3f5b18591577cfab2fcdc13c79
+davinci-current	ac9a78681b921877518763ba0e89202254349d1b
+drivers-memory-fixes	ac9a78681b921877518763ba0e89202254349d1b
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	b845b574f86dcb6a70dfa698aa87a237b0878d2a
+powerpc-fixes	719dfd5925e186e09a2a6f23016936ac436f3d78
+s390-fixes	03c5c83b70dca3729a3eb488e668e5044bd9a5ea
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		75e6def3b26736e7ff80639810098c9074229737
+bpf		ad96f1c9138e0897bee7f7c5e54b3e24f8b62f57
+ipsec		842665a9008a53ff13ac22a4e4b8ae2f10e92aca
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		ab39b113e74751958aac1b125a14ee42bd7d3efd
+wireless	d094482c9974a543851a18a1c587a7d132a81659
+wpan		bd4e3d82f4ccb422672029b099e402e5b3acd5ee
+rdma-fixes	fd06a5925e47732175fcaed39d7ed5012e99f56b
+sound-current	74d00abbe9f9b15e686109d82fcf5293ab902586
+sound-asoc-fixes	ad24919540fb4df83981d469b5253cc1aecca939
+regmap-fixes	0cc6578048e0980d254aee345130cced4912f723
+regulator-fixes	b00de0000a69579f4d730077fe3ea8ca31404255
+spi-fixes	c5c31fb71f16ba75bad4ade208abbae225305b65
+pci-current	40994ce0ea010b1843e620bacc26d29ddebfc08d
+driver-core.current	9561de3a55bed6bdd44a12820ba81ec416e705a7
+tty.current	306320034e8fbe7ee1cc4f5269c55658b4612048
+usb.current	7b672f282cf4712cb392ef798f0305cc4de32454
+usb-serial-fixes	f1832e2b5e498e258b090af3b065b85cf8cc5161
+phy		9561de3a55bed6bdd44a12820ba81ec416e705a7
+staging.current	b3dad076a058916c443c93074dc3ee80baaff4ea
+iio-fixes	c57fa0037024c92c2ca34243e79e857da5d2c0a9
+counter-current	ac9a78681b921877518763ba0e89202254349d1b
+char-misc.current	9561de3a55bed6bdd44a12820ba81ec416e705a7
+soundwire-fixes	858fd168a95c5b9669aac8db6c14a9aeab446375
+thunderbolt-fixes	9f9666e65359d5047089aef97ac87c50f624ecb0
+input-current	feee70f4568650cf44c573488798ffc0a2faeea3
+crypto-current	6ab39f99927eed605728b02d512438d828183c97
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	dbcf76390eb9a65d5d0c37b0cd57335218564e37
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	e14fd2af7a1d621c167dad761f729135a7a76ff4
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
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf.git#master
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
+Tue, 13 Jun 2023 09:35:37 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  59% (5140/8596)
+HEAD is now at 8d15d5e1851b Merge tag 'arm64-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux
+Merging origin/master (fb054096aea0 Merge tag 'mm-hotfixes-stable-2023-06-12-12-22' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 8d15d5e1851b..fb054096aea0
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   1 +
+ Documentation/admin-guide/cgroup-v2.rst            |  22 ++--
+ .../devicetree/bindings/cache/qcom,llcc.yaml       |   1 +
+ .../devicetree/bindings/power/qcom,rpmpd.yaml      |   1 +
+ MAINTAINERS                                        |  12 ++-
+ Makefile                                           |   2 +-
+ arch/arm/boot/dts/am57xx-cl-som-am57x.dts          |   2 +-
+ arch/arm/boot/dts/at91-sama7g5ek.dts               |   2 +-
+ arch/arm/boot/dts/at91sam9261ek.dts                |   2 +-
+ arch/arm/boot/dts/imx7d-pico-hobbit.dts            |   2 +-
+ arch/arm/boot/dts/imx7d-sdb.dts                    |   2 +-
+ arch/arm/boot/dts/omap3-cm-t3x.dtsi                |   2 +-
+ arch/arm/boot/dts/omap3-devkit8000-lcd-common.dtsi |   2 +-
+ arch/arm/boot/dts/omap3-lilly-a83x.dtsi            |   2 +-
+ arch/arm/boot/dts/omap3-overo-common-lcd35.dtsi    |   2 +-
+ arch/arm/boot/dts/omap3-overo-common-lcd43.dtsi    |   2 +-
+ arch/arm/boot/dts/omap3-pandora-common.dtsi        |   2 +-
+ arch/arm/boot/dts/omap5-cm-t54.dts                 |   2 +-
+ arch/arm/boot/dts/qcom-apq8026-asus-sparrow.dts    |   2 -
+ arch/arm/boot/dts/qcom-apq8026-huawei-sturgeon.dts |   1 -
+ arch/arm/boot/dts/qcom-apq8026-lg-lenok.dts        |   3 -
+ arch/arm/boot/dts/qcom-apq8064.dtsi                |   1 +
+ arch/arm/boot/dts/qcom-apq8084.dtsi                |   1 +
+ arch/arm/boot/dts/qcom-ipq4019.dtsi                |   1 +
+ arch/arm/boot/dts/qcom-ipq8064.dtsi                |   1 +
+ .../boot/dts/qcom-mdm9615-wp8548-mangoh-green.dts  |   1 -
+ arch/arm/boot/dts/qcom-msm8660.dtsi                |   1 +
+ arch/arm/boot/dts/qcom-msm8960.dtsi                |   1 +
+ .../dts/qcom-msm8974-lge-nexus5-hammerhead.dts     |   2 -
+ .../boot/dts/qcom-msm8974-sony-xperia-rhine.dtsi   |   1 -
+ arch/arm/boot/dts/qcom-msm8974.dtsi                |   1 +
+ .../arm/boot/dts/qcom-msm8974pro-oneplus-bacon.dts |   1 -
+ arch/arm/boot/dts/qcom-msm8974pro-samsung-klte.dts |   4 -
+ .../qcom-msm8974pro-sony-xperia-shinano-castor.dts |   1 -
+ arch/arm/mach-at91/pm.c                            |  20 ++--
+ arch/arm64/boot/dts/freescale/imx8-ss-dma.dtsi     |   8 ++
+ .../dts/freescale/imx8mn-beacon-baseboard.dtsi     |   4 +-
+ arch/arm64/boot/dts/freescale/imx8qm-mek.dts       |   4 +-
+ arch/arm64/boot/dts/qcom/ipq5332.dtsi              |   1 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230613
```
