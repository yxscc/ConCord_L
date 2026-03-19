# Patch Context: SYZBOT-6e5c88838328e99c

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git//commit/?id=8515d05bf6bcdc8873c576ae6a721985389a3bd1

### Commit Message
```
[PATCH] Add linux-next specific files for 20220328

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  347 ++
 Next/Trees        |  349 ++
 Next/merge.log    | 9454 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10151 insertions(+)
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
+origin		50d602d81f35621042fa0cdae25808662caffda8
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	754e0b0e35608ed5206d6a67a791563c631cec07
+arc-current	e783362eb54cd99b2cac8b3a9aeac942e6f6ac07
+arm-current	7b83299e5b9385943a857d59e15cba270df20d7e
+arm64-fixes	316e46f65a5497839857db08b6fbf60f568b165a
+arm-soc-fixes	6a2f0b2d3b74e3e4002dc4143887637cd216e531
+drivers-memory-fixes	e783362eb54cd99b2cac8b3a9aeac942e6f6ac07
+tee-fixes	6d8df1f9e8aed0cf370753a2b60a79e8ffec9ae9
+m68k-current	1a0ae068bf6b6f4233b1f31bf48bcbc47b111ef2
+powerpc-fixes	48015b632f770c401f3816f144499a39f2884677
+s390-fixes	f443e374ae131c168a065ea1748feac6b2e76613
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		bcb74e132a76ce0502bb33d5b65533a4ed72d159
+bpf		169e77764adc041b1dacba84ea90516a895d43b2
+ipsec		4db4075f92af2b28f415fc979ab626e6b37d67b6
+netfilter	dea2d93a8ba437460c5f21bdfa4ada57fa1d2179
+ipvs		277f2bb14361790a70e4b3c649e794b75a91a597
+wireless	24b488061b97a6c6ff82c433e6843eaf54f41f3c
+rdma-fixes	7e57714cd0ad2d5bb90e50b5096a0e671dec1ef3
+sound-current	0112f822f8a6d8039c94e0bc9b264d7ffc5d4704
+sound-asoc-fixes	b0793cb5c40ed6fb3da33dc2e64d17b2f76b0033
+regmap-fixes	d04ad245d67a3991dfea5e108e4c452c2ab39bac
+regulator-fixes	78beedbc6af3eb0cc581af6b9e2b6416deb938f4
+spi-fixes	d583fe25614fa95293df55f23a95764d8501dcf8
+pci-current	5949965ec9340cfc0e65f7d8a576b660b26e2535
+driver-core.current	7e57714cd0ad2d5bb90e50b5096a0e671dec1ef3
+tty.current	7e57714cd0ad2d5bb90e50b5096a0e671dec1ef3
+usb.current	16b1941eac2bd499f065a6739a40ce0011a3d740
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	7e57714cd0ad2d5bb90e50b5096a0e671dec1ef3
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		9a8406ba1a9a2965c27e0db1d7753471d12ee9ff
+staging.current	09688c0166e76ce2fb85e86b9d99be8b0084cdf9
+iio-fixes	123d838c4e7deedebe29cc63c1098db1a810f1f8
+counter-fixes	4a14311a3b935b62b33e665a97ecaaf2f078228a
+char-misc.current	01b44ef2bf6bc83df8a4703029fd611fbfc31c60
+soundwire-fixes	e783362eb54cd99b2cac8b3a9aeac942e6f6ac07
+thunderbolt-fixes	f443e374ae131c168a065ea1748feac6b2e76613
+input-current	5600f6986628dde8881734090588474f54a540a8
+crypto-current	7ed7aa4de9421229be6d331ed52d5cd09c99f409
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	6fec1ab67f8d60704cc7de64abcfd389ab131542
+modules-fixes	a8e8f851e8299703a005cf23dfb9ec854a2611e5
+dmaengine-fixes	cfb92440ee71adcc2105b0890bb01ac3cddb8507
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	42da5a4ba17070e9d99abf375a5bd70e85d2a6b8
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#for-usb-fixes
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Mon, 28 Mar 2022 08:44:26 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  95% (6031/6324)
+HEAD is now at 52deda9551a0 Merge branch 'akpm' (patches from Andrew)
+Merging origin/master (50d602d81f35 Merge tag 'mailbox-v5.18' of git://git.linaro.org/landing-teams/working/fujitsu/integration)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 52deda9551a0..50d602d81f35
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/removed/sysfs-mce                |     37 +
+ Documentation/ABI/testing/configfs-usb-gadget-uac1 |      5 +-
+ Documentation/ABI/testing/configfs-usb-gadget-uac2 |      7 +-
+ Documentation/ABI/testing/sysfs-bus-cxl            |     36 +
+ Documentation/ABI/testing/sysfs-bus-papr-pmem      |     12 +
+ .../ABI/testing/sysfs-class-firmware-attributes    |     45 +
+ Documentation/ABI/testing/sysfs-class-power        |      8 +-
+ Documentation/ABI/testing/sysfs-driver-eud         |      9 +
+ Documentation/ABI/testing/sysfs-driver-intel_sdsi  |     77 +
+ .../testing/sysfs-firmware-papr-energy-scale-info  |     29 +
+ Documentation/ABI/testing/sysfs-mce                |     32 -
+ Documentation/ABI/testing/sysfs-platform-lg-laptop |      1 +
+ Documentation/admin-guide/laptops/lg-laptop.rst    |      2 +-
+ Documentation/core-api/dma-attributes.rst          |      8 +
+ Documentation/dev-tools/kasan.rst                  |     17 +-
+ Documentation/devicetree/bindings/Makefile         |     49 +-
+ .../devicetree/bindings/arm/arm,cci-400.yaml       |      5 +
+ .../devicetree/bindings/arm/cpu-capacity.txt       |      4 +-
+ Documentation/devicetree/bindings/arm/cpus.yaml    |     12 +-
+ Documentation/devicetree/bindings/arm/fw-cfg.txt   |     38 -
+ .../devicetree/bindings/arm/idle-states.yaml       |     80 +-
+ .../devicetree/bindings/arm/linux,dummy-virt.yaml  |     20 +
+ Documentation/devicetree/bindings/arm/pmu.yaml     |      2 +
+ .../devicetree/bindings/ata/ahci-platform.txt      |     79 -
+ .../devicetree/bindings/ata/ahci-platform.yaml     |    189 +
+ .../bindings/ata/cortina,gemini-sata-bridge.txt    |     55 -
+ .../bindings/ata/cortina,gemini-sata-bridge.yaml   |    109 +
+ .../devicetree/bindings/ata/sata_highbank.yaml     |      3 +
+ .../bindings/bus/allwinner,sun50i-a64-de2.yaml     |      5 +-
+ .../devicetree/bindings/clock/microchip,mpfs.yaml  |     58 +
+ .../devicetree/bindings/clock/ti/ti,clksel.yaml    |     51 +
+ .../bindings/connector/usb-connector.yaml          |      3 +-
+ .../bindings/crypto/atmel,at91sam9g46-aes.yaml     |     66 +
+ .../bindings/crypto/atmel,at91sam9g46-sha.yaml     |     60 +
+ .../bindings/crypto/atmel,at91sam9g46-tdes.yaml    |     64 +
+ .../devicetree/bindings/crypto/atmel-crypto.txt    |     68 -
+ .../bindings/crypto/intel,ixp4xx-crypto.yaml       |     15 +-
+ .../allwinner,sun4i-a10-display-engine.yaml        |      2 +
+ .../bindings/display/brcm,bcm2711-hdmi.yaml        |      3 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220328
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=7f5985b0b3f6cf1e808773927423bbe5999f8953

### Commit Message
```
[PATCH 01/22] io_uring: recycle provided before arming poll

We currently have a race where we recycle the selected buffer if poll
returns IO_APOLL_OK. But that's too late, as the poll could already be
triggering or have triggered. If that race happens, then we're putting a
buffer that's already being used.

Fix this by recycling before we arm poll. This does mean that we'll
sometimes almost instantly re-select the buffer, but it's rare enough in
testing that it should not pose a performance issue.

Fixes: b1c62645758e ("io_uring: recycle provided buffers if request goes async")
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 fs/io_uring.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+	io_kbuf_recycle(req);
+
-		io_kbuf_recycle(req);
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-	if (req->rw.kiocb.ki_flags & IOCB_WRITE)
+	if (req->rw.kiocb.ki_flags & IOCB_WRITE) {
+		fsnotify_modify(req->file);
+	} else {
+		fsnotify_access(req->file);
+	}
+	else
+		fsnotify_modify(req->file);
```

### File: `drivers/block/xen-blkback/blkback.c`

**Changed lines:**
```diff
-	for (n = 0, i = 0; n < nseg; n++) {
+	for (n = 0; n < nseg; n++) {
```

### File: `drivers/block/xen-blkfront.c`

**Changed lines:**
```diff
-	/* Only used when persistent grant is used and it's a read request */
+	/* Only used when persistent grant is used and it's a write request */
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+
+				/*
+				 * Ensure the store of the wakeup flag is not
+				 * reordered with the load of the SQ tail
+				 */
+				smp_mb();
+
```

### File: `drivers/block/n64cart.c`

**Changed lines:**
```diff
-	struct device *dev = bio->bi_disk->private_data;
+	struct device *dev = bio->bi_bdev->bd_disk->private_data;
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+				hlist_del_init(&req->hash_node);
```

### File: `include/linux/sbitmap.h`

**Changed lines:**
```diff
-	kfree(sb->map);
+	kvfree(sb->map);
```

### File: `lib/sbitmap.c`

**Changed lines:**
```diff
-	sb->map = kcalloc_node(sb->map_nr, sizeof(*sb->map), flags, node);
+	sb->map = kvzalloc_node(sb->map_nr * sizeof(*sb->map), flags, node);
```

### File: `block/blk-cgroup.c`

**Changed lines:**
```diff
-/**
- * blkg_free - free a blkg
- * @blkg: blkg to free
- *
- * Free @blkg which may be partially allocated.
- */
-static void blkg_free(struct blkcg_gq *blkg)
+static void blkg_free_workfn(struct work_struct *work)
+	struct blkcg_gq *blkg = container_of(work, struct blkcg_gq,
+					     free_work);
-	if (!blkg)
-		return;
-
+/**
+ * blkg_free - free a blkg
+ * @blkg: blkg to free
+ *
+ * Free @blkg which may be partially allocated.
+ */
+static void blkg_free(struct blkcg_gq *blkg)
+{
+	if (!blkg)
+		return;
+
+	/*
+	 * Both ->pd_free_fn() and request queue's release handler may
+	 * sleep, so free us by scheduling one work func
+	 */
+	INIT_WORK(&blkg->free_work, blkg_free_workfn);
+	schedule_work(&blkg->free_work);
+}
+
```

### File: `include/linux/blk-cgroup.h`

**Changed lines:**
```diff
-	struct work_struct		async_bio_work;
+	union {
+		struct work_struct	async_bio_work;
+		struct work_struct	free_work;
+	};
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-#define IO_POLL_REF_MASK	((1u << 20)-1)
+#define IO_POLL_REF_MASK	GENMASK(30, 0)
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+#define wqe_to_req(wait)	((void *)((unsigned long) (wait)->private & ~1))
+#define wqe_is_double(wait)	((unsigned long) (wait)->private & 1)
+
-	struct io_kiocb *req = wait->private;
+	struct io_kiocb *req = wqe_to_req(wait);
-			req->flags &= ~REQ_F_SINGLE_POLL;
+			if (wqe_is_double(wait))
+				req->flags &= ~REQ_F_DOUBLE_POLL;
+			else
+				req->flags &= ~REQ_F_SINGLE_POLL;
+	unsigned long wqe_private = (unsigned long) req;
+		/* mark as double wq entry */
+		wqe_private |= 1;
-	poll->wait.private = req;
+	poll->wait.private = (void *) wqe_private;
-	poll->wait.private = req;
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-static void io_kbuf_recycle(struct io_kiocb *req)
+static void io_kbuf_recycle(struct io_kiocb *req, unsigned issue_flags)
+	if (issue_flags & IO_URING_F_UNLOCKED)
+		mutex_lock(&ctx->uring_lock);
+
+
+	if (issue_flags & IO_URING_F_UNLOCKED)
+		mutex_unlock(&ctx->uring_lock);
-	io_kbuf_recycle(req);
+	io_kbuf_recycle(req, issue_flags);
-		io_kbuf_recycle(req);
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+	size_t				done_io;
+	sr->done_io = 0;
+static bool io_net_retry(struct socket *sock, int flags)
+{
+	if (!(flags & MSG_WAITALL))
+		return false;
+	return sock->type == SOCK_STREAM || sock->type == SOCK_SEQPACKET;
+}
+
+	struct io_sr_msg *sr = &req->sr_msg;
+		if (ret > 0 && io_net_retry(sock, flags)) {
+			sr->done_io += ret;
+			return io_setup_async_msg(req, kmsg);
+		}
+	if (ret >= 0)
+		ret += sr->done_io;
+	else if (sr->done_io)
+		ret = sr->done_io;
+		if (ret > 0 && io_net_retry(sock, flags)) {
+			sr->len -= ret;
+			sr->buf += ret;
+			sr->done_io += ret;
+			return -EAGAIN;
+		}
+	if (ret >= 0)
+		ret += sr->done_io;
+	else if (sr->done_io)
+		ret = sr->done_io;
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+	REQ_F_PARTIAL_IO_BIT,
+	/* request has already done partial IO */
+	REQ_F_PARTIAL_IO	= BIT(REQ_F_PARTIAL_IO_BIT),
+	/* don't recycle if we already did IO to this buffer */
+	if (req->flags & REQ_F_PARTIAL_IO)
+		return;
+			req->flags |= REQ_F_PARTIAL_IO;
+			req->flags |= REQ_F_PARTIAL_IO;
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-	filled = io_fill_cqe_aux(target_ctx, msg->user_data, msg->len,
-					IORING_CQE_F_MSG);
+	filled = io_fill_cqe_aux(target_ctx, msg->user_data, msg->len, 0);
```

### File: `include/uapi/linux/io_uring.h`

**Changed lines:**
```diff
- * IORING_CQE_F_MSG	If set, CQE was generated with IORING_OP_MSG_RING
-#define IORING_CQE_F_MSG		(1U << 2)
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-	if (req->file->f_flags & O_NONBLOCK)
-		req->flags |= REQ_F_NOWAIT;
-
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-	struct io_kiocb			*link;
+	struct io_kiocb			*link;
+		prefetch(container_of(next, struct io_kiocb, io_task_work.node));
+
+		prefetch(container_of(next, struct io_kiocb, io_task_work.node));
+
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+	unsigned		poll_exclusive : 1;
+		.poll_exclusive		= 1,
-
+	if (def->poll_exclusive)
+		mask |= EPOLLEXCLUSIVE;
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
-	/* custom credentials, valid IFF REQ_F_CREDS is set */
+	/* linked requests, IFF REQ_F_HARDLINK or REQ_F_LINK are set */
+	/* custom credentials, valid IFF REQ_F_CREDS is set */
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+		lockdep_assert_held(&req->ctx->uring_lock);
+
-	io_req_complete_post(req, res, io_put_kbuf(req, 0));
+	io_req_complete_post(req, res, io_put_kbuf(req, IO_URING_F_UNLOCKED));
->completion_lock, however there is no such assumption in io_clean_op()
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+	lockdep_assert_held(&req->ctx->completion_lock);
+
+		/*
+		 * Selected buffer deallocation in io_clean_op() assumes that
+		 * we don't hold ->completion_lock. Clean them here to avoid
+		 * deadlocks.
+		 */
+		io_put_kbuf_comp(req);
-	if (req->flags & REQ_F_BUFFER_SELECTED)
+	if (req->flags & REQ_F_BUFFER_SELECTED) {
+		spin_lock(&req->ctx->completion_lock);
+		spin_unlock(&req->ctx->completion_lock);
+	}
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+		free_uid(fpl->user);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bc55cfd5718c7c23e5524582e9fa70b4d10f2433

### Commit Message
```
[PATCH] ALSA: pcm: Fix potential AB/BA lock with buffer_mutex and
 mmap_lock

syzbot caught a potential deadlock between the PCM
runtime->buffer_mutex and the mm->mmap_lock.  It was brought by the
recent fix to cover the racy read/write and other ioctls, and in that
commit, I overlooked a (hopefully only) corner case that may take the
revert lock, namely, the OSS mmap.  The OSS mmap operation
exceptionally allows to re-configure the parameters inside the OSS
mmap syscall, where mm->mmap_mutex is already held.  Meanwhile, the
copy_from/to_user calls at read/write operations also take the
mm->mmap_lock internally, hence it may lead to a AB/BA deadlock.

A similar problem was already seen in the past and we fixed it with a
refcount (in commit b248371628aa).  The former fix covered only the
call paths with OSS read/write and OSS ioctls, while we need to cover
the concurrent access via both ALSA and OSS APIs now.

This patch addresses the problem above by replacing the buffer_mutex
lock in the read/write operations with a refcount similar as we've
used for OSS.  The new field, runtime->buffer_accessing, keeps the
number of concurrent read/write operations.  Unlike the former
buffer_mutex protection, this protects only around the
copy_from/to_user() calls; the other codes are basically protected by
the PCM stream lock.  The refcount can be a negative, meaning blocked
by the ioctls.  If a negative value is seen, the read/write aborts
with -EBUSY.  In the ioctl side, OTOH, they check this refcount, too,
and set to a negative value for blocking unless it's already being
accessed.

Reported-by: syzbot+6e5c88838328e99c7e1c@syzkaller.appspotmail.com
Fixes: dca947d4d26d ("ALSA: pcm: Fix races among concurrent read/write and buffer changes")
Cc: <stable@vger.kernel.org>
Link: https://lore.kernel.org/r/000000000000381a0d05db622a81@google.com
Link: https://lore.kernel.org/r/20220330120903.4738-1-tiwai@suse.de
Signed-off-by: Takashi Iwai <tiwai@suse.de>
---
 include/sound/pcm.h     
```

### File: `include/sound/pcm.h`

**Changed lines:**
```diff
+	atomic_t buffer_accessing;	/* >0: in r/w operation, <0: blocked */
```

### File: `sound/core/pcm.c`

**Changed lines:**
```diff
+	atomic_set(&runtime->buffer_accessing, 0);
```

### File: `sound/core/pcm_lib.c`

**Changed lines:**
```diff
-		mutex_unlock(&runtime->buffer_mutex);
-		mutex_lock(&runtime->buffer_mutex);
-	mutex_lock(&runtime->buffer_mutex);
+		if (!atomic_inc_unless_negative(&runtime->buffer_accessing)) {
+			err = -EBUSY;
+			goto _end_unlock;
+		}
+		atomic_dec(&runtime->buffer_accessing);
-	mutex_unlock(&runtime->buffer_mutex);
```

### File: `sound/core/pcm_native.c`

**Changed lines:**
```diff
+/* acquire buffer_mutex; if it's in r/w operation, return -EBUSY, otherwise
+ * block the further r/w operations
+ */
+static int snd_pcm_buffer_access_lock(struct snd_pcm_runtime *runtime)
+{
+	if (!atomic_dec_unless_positive(&runtime->buffer_accessing))
+		return -EBUSY;
+	mutex_lock(&runtime->buffer_mutex);
+	return 0; /* keep buffer_mutex, unlocked by below */
+}
+
+/* release buffer_mutex and clear r/w access flag */
+static void snd_pcm_buffer_access_unlock(struct snd_pcm_runtime *runtime)
+{
+	mutex_unlock(&runtime->buffer_mutex);
+	atomic_inc(&runtime->buffer_accessing);
+}
+
-	int err = 0, usecs;
+	int err, usecs;
-	mutex_lock(&runtime->buffer_mutex);
+	err = snd_pcm_buffer_access_lock(runtime);
+	if (err < 0)
+		return err;
-	mutex_unlock(&runtime->buffer_mutex);
+	snd_pcm_buffer_access_unlock(runtime);
-	mutex_lock(&runtime->buffer_mutex);
+	result = snd_pcm_buffer_access_lock(runtime);
+	if (result < 0)
+		return result;
-	mutex_unlock(&runtime->buffer_mutex);
+	snd_pcm_buffer_access_unlock(runtime);
-	mutex_lock(&substream->runtime->buffer_mutex);
+	res = snd_pcm_buffer_access_lock(substream->runtime);
+	if (res < 0)
+		goto unlock;
-	mutex_unlock(&substream->runtime->buffer_mutex);
+	snd_pcm_buffer_access_unlock(substream->runtime);
+ unlock:
```
