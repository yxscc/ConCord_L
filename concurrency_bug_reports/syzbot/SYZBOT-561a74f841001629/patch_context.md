# Patch Context: SYZBOT-561a74f841001629

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=e918188611f073063415f40fae568fa4d86d9044

### Commit Message
```
[PATCH] locking: More accurate annotations for read_lock()

On the archs using QUEUED_RWLOCKS, read_lock() is not always a recursive
read lock, actually it's only recursive if in_interrupt() is true. So
change the annotation accordingly to catch more deadlocks.

Note we used to treat read_lock() as pure recursive read locks in
lib/locking-seftest.c, and this is useful, especially for the lockdep
development selftest, so we keep this via a variable to force switching
lock annotation for read_lock().

Signed-off-by: Boqun Feng <boqun.feng@gmail.com>
Signed-off-by: Peter Zijlstra (Intel) <peterz@infradead.org>
Link: https://lkml.kernel.org/r/20200807074238.1632519-2-boqun.feng@gmail.com
---
 include/linux/lockdep.h  | 23 ++++++++++++++++++++++-
 kernel/locking/lockdep.c | 14 ++++++++++++++
 lib/locking-selftest.c   | 11 +++++++++++
 3 files changed, 47 insertions(+), 1 deletion(-)
```

### File: `include/linux/lockdep.h`

**Changed lines:**
```diff
+/* Variable used to make lockdep treat read_lock() as recursive in selftests */
+#ifdef CONFIG_DEBUG_LOCKING_API_SELFTESTS
+extern unsigned int force_read_lock_recursive;
+#else /* CONFIG_DEBUG_LOCKING_API_SELFTESTS */
+#define force_read_lock_recursive 0
+#endif /* CONFIG_DEBUG_LOCKING_API_SELFTESTS */
+
+#ifdef CONFIG_LOCKDEP
+extern bool read_lock_is_recursive(void);
+#else /* CONFIG_LOCKDEP */
+/* If !LOCKDEP, the value is meaningless */
+#define read_lock_is_recursive() 0
+#endif
+
-#define rwlock_acquire_read(l, s, t, i)		lock_acquire_shared_recursive(l, s, t, NULL, i)
+#define rwlock_acquire_read(l, s, t, i)					\
+do {									\
+	if (read_lock_is_recursive())					\
+		lock_acquire_shared_recursive(l, s, t, NULL, i);	\
+	else								\
+		lock_acquire_shared(l, s, t, NULL, i);			\
+} while (0)
+
```

### File: `kernel/locking/lockdep.c`

**Changed lines:**
```diff
+/*
+ * read_lock() is recursive if:
+ * 1. We force lockdep think this way in selftests or
+ * 2. The implementation is not queued read/write lock or
+ * 3. The locker is at an in_interrupt() context.
+ */
+bool read_lock_is_recursive(void)
+{
+	return force_read_lock_recursive ||
+	       !IS_ENABLED(CONFIG_QUEUED_RWLOCKS) ||
+	       in_interrupt();
+}
+EXPORT_SYMBOL_GPL(read_lock_is_recursive);
+
```

### File: `lib/locking-selftest.c`

**Changed lines:**
```diff
+unsigned int force_read_lock_recursive;
+	/*
+	 * treats read_lock() as recursive read locks for testing purpose
+	 */
+	force_read_lock_recursive = 1;
+
+	force_read_lock_recursive = 0;
+	/*
+	 * queued_read_lock() specific test cases can be put here
+	 */
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=dff9f829e5b0181d4ed9d35aa62d695292399b54

### Commit Message
```
[PATCH] Add linux-next specific files for 20200908

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   329 ++
 Next/Trees        |   331 ++
 Next/merge.log    | 10433 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11094 insertions(+)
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
+origin		f4d51dffc6c01a9e94650d95ce0104964f8ae822
+fixes		9123e3a74ec7b934a4a099e98af6a61c2f80bbf5
+kbuild-current	f4d51dffc6c01a9e94650d95ce0104964f8ae822
+arc-current	26907eb605fbc3ba9dbf888f21d9d8d04471271d
+arm-current	5c6360ee4a0e7f62de34341ad5d3c936f49b391d
+arm64-fixes	e0328feda79d9681b3e3245e6e180295550c8ee9
+arm-soc-fixes	9c8b0a9c37b757ae06f382668d5a80eae4921339
+uniphier-fixes	48778464bb7d346b47157d21ffde2af6b2d39110
+drivers-memory-fixes	7ff3a2a626f7161c94fb58a0058dbdaedaa9d166
+m68k-current	382f429bb559fe991b1ece2e5e58c812e28b3ad8
+powerpc-fixes	4c62285439f80f8996c38e0bda79b1125a192365
+s390-fixes	5c60ed283e1d87e161441bb273541a948ee96f6a
+sparc		0a95a6d1a4cd6e10e70f8a6c93dc2ecd02e7d6ab
+fscrypt-current	2b4eae95c7361e0a147b838715c8baa1380a428f
+net		e1f469cd5866499ac40bfdca87411e1c525a10c7
+bpf		e6135df45e21f1815a5948f452593124b1544a3e
+ipsec		45a36a18d01907710bad5258d81f76c18882ad88
+netfilter	6b6382a857d824c0866056d5736bbcb597a922ed
+ipvs		7c7ab580db49cc7befe5f4b91bb1920cd6b07575
+wireless-drivers	1264c1e0cfe55e2d6c35e869244093195529af37
+mac80211		c8146fe292a726d71e302719df90b53e2f84f7a5
+rdma-fixes	28b0865714b315e318ac45c4fc9156f3d4649646
+sound-current	c3cdf189276c2a63da62ee250615bd55e3fb680d
+sound-asoc-fixes	e81118864f25a65a9e974de5f99317ccb53e87f1
+regmap-fixes	f75aef392f869018f78cfedf3c320a6b3fcfda6b
+regulator-fixes	b40d843b2186b6cbd23bfb6664cfc1385f3c6028
+spi-fixes	0b49be756fa822d31cb82d76052dd5fbe18f6477
+pci-current	7c2308f79fc81ba0bf24ccd2429fb483a91bcd51
+driver-core.current	1c30474826682bc970c3200700d8bcfa2b771278
+tty.current	f75aef392f869018f78cfedf3c320a6b3fcfda6b
+usb.current	7c6bbdf086ac7f1374bcf1ef0994b15109ecaf48
+usb-gadget-fixes	bc9a2e226ea95e1699f7590845554de095308b75
+usb-serial-fixes	2bb70f0a4b238323e4e2f392fc3ddeb5b7208c9e
+usb-chipidea-fixes	2d79b3360dcc0a842398e2231d5cffb2c5d60cac
+phy		ad7a7acaedcf45071c822b6c983f9c1e084041c9
+staging.current	a139ffa40f0c24b753838b8ef3dcf6ad10eb7854
+char-misc.current	bd018a6a75cebb511bb55a0e7690024be975fe93
+soundwire-fixes	3fbbf2148a406b3e350fe91e6fdd78eb42ecad24
+thunderbolt-fixes	813050e0a9b871ac575abfd3d321f74916df609d
+input-current	9e8238020c5beba64e7ffafbb7ea0fb02fe68270
+crypto-current	1b0df11fde0f14a269a181b3b7f5122415bc5ed7
+ide		6800cd8cbc6e35989f8d1aa20fac58031231b90f
+vfio-fixes	aae7a75a821a793ed6b8ad502a5890fb8e8f172d
+kselftest-fixes	5c1e4f7e9e49b6925b1fb5c507d2c614f3edb292
+modules-fixes	57baec7b1b0459ef885e816d8c28a9d9a62bb8de
+dmaengine-fixes	f4d51dffc6c01a9e94650d95ce0104964f8ae822
+backlight-fixes	219d54332a09e8d8741c1e1982f5eae56099de85
+mtd-fixes	f7e6b19bc76471ba03725fe58e0c218a3d6266c3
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
+uniphier-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-uniphier.git#fixes
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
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
+mac80211		git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#ci-for-usb-stable
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+ide		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/ide.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jeyu/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Tue, 08 Sep 2020 08:43:39 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  97% (5445/5570)
+HEAD is now at fc3abb53250a Merge branch 'for-linus' of git://git.kernel.org/pub/scm/linux/kernel/git/hid/hid
+Merging origin/master (f4d51dffc6c0 Linux 5.9-rc4)
+$ git merge origin/master
+Updating fc3abb53250a..f4d51dffc6c0
+Fast-forward
+ .clang-format                                      |  12 ++
+ Documentation/admin-guide/pm/intel_pstate.rst      |   4 +-
+ Documentation/devicetree/bindings/net/dsa/dsa.txt  |   2 +-
+ Documentation/filesystems/affs.rst                 |  16 +-
+ Documentation/kbuild/llvm.rst                      |  26 +--
+ Documentation/kbuild/makefiles.rst                 |  18 +-
+ Documentation/networking/dsa/configuration.rst     |   2 +-
+ Documentation/sound/cards/audigy-mixer.rst         |   2 +-
+ Documentation/sound/cards/sb-live-mixer.rst        |   2 +-
+ Documentation/sound/designs/timestamping.rst       |   2 +-
+ MAINTAINERS                                        |  51 +++--
+ Makefile                                           |   2 +-
+ arch/arc/boot/dts/hsdk.dts                         |   6 +-
+ arch/arc/include/asm/pgalloc.h                     |   4 +-
+ arch/arc/kernel/perf_event.c                       |  14 +-
+ arch/arc/kernel/troubleshoot.c                     |  77 +++----
+ arch/arc/mm/init.c                                 |  27 ++-
+ arch/arc/plat-eznps/include/plat/ctop.h            |   1 -
+ arch/arm64/kernel/module-plts.c                    |   3 +-
+ arch/arm64/kernel/setup.c                          |   1 -
+ arch/ia64/kernel/ia64_ksyms.c                      |   2 +-
+ arch/microblaze/mm/init.c                          |   3 +
+ .../asm/mach-loongson64/cpu-feature-overrides.h    |   2 -
+ arch/mips/include/asm/mach-loongson64/irq.h        |   2 -
+ arch/mips/include/asm/mach-loongson64/mmzone.h     |   1 -
+ arch/mips/kernel/perf_event_mipsxx.c               |   4 +-
+ arch/mips/kernel/smp-bmips.c                       |   2 +
+ arch/mips/kernel/traps.c                           |  12 ++
+ arch/mips/mm/c-r4k.c                               |   4 +
+ arch/mips/oprofile/op_model_mipsxx.c               |   4 +-
+ arch/mips/sni/a20r.c                               |   4 +-
+ arch/s390/Kconfig                                  |   2 +-
+ arch/s390/configs/debug_defconfig                  |   4 +
+ arch/s390/configs/defconfig                        |   3 +
+ arch/s390/configs/zfcpdump_defconfig               |   1 +
+ arch/x86/entry/common.c                            |  29 ++-
+ arch/x86/include/asm/entry-common.h                |  12 +-
+ arch/x86/include/asm/ptrace.h                      |   2 +-
+ arch/x86/kernel/traps.c                            |  65 +++---
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20200908
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6564d0ad67efb2d977e130e7448505ee538af016

### Commit Message
```
[PATCH] ALSA: ctl: Workaround for lockdep warning wrt
 card->ctl_files_rwlock

The recent change in lockdep for read lock caused the deadlock
warnings in ALSA control code which uses the read_lock() for
notification and else while write_lock_irqsave() is used for adding
and removing the list entry.  Although a deadlock would practically
never hit in a real usage (the addition and the deletion can't happen
with the notification), it's better to fix the read_lock() usage in a
semantically correct way.

This patch replaces the read_lock() calls with read_lock_irqsave()
version for avoiding a reported deadlock.  The notification code path
takes the irq disablement in anyway, and other code paths are very
short execution, hence there shouldn't be any big performance hit by
this change.

Fixes: e918188611f0 ("locking: More accurate annotations for read_lock()")
Reported-by: syzbot+561a74f84100162990b2@syzkaller.appspotmail.com
Link: https://lore.kernel.org/r/20200922084953.29018-1-tiwai@suse.de
Signed-off-by: Takashi Iwai <tiwai@suse.de>
---
 sound/core/control.c | 18 ++++++++++--------
 1 file changed, 10 insertions(+), 8 deletions(-)
```

### File: `sound/core/control.c`

**Changed lines:**
```diff
-	read_lock(&card->ctl_files_rwlock);
+	read_lock_irqsave(&card->ctl_files_rwlock, flags);
-		spin_lock_irqsave(&ctl->read_lock, flags);
+		spin_lock(&ctl->read_lock);
-		spin_unlock_irqrestore(&ctl->read_lock, flags);
+		spin_unlock(&ctl->read_lock);
-	read_unlock(&card->ctl_files_rwlock);
+	read_unlock_irqrestore(&card->ctl_files_rwlock, flags);
+	unsigned long flags;
-	read_lock(&card->ctl_files_rwlock);
+	read_lock_irqsave(&card->ctl_files_rwlock, flags);
-	read_unlock(&card->ctl_files_rwlock);
+	read_unlock_irqrestore(&card->ctl_files_rwlock, flags);
+	unsigned long flags;
-	read_lock(&card->ctl_files_rwlock);
+	read_lock_irqsave(&card->ctl_files_rwlock, flags);
-	read_unlock(&card->ctl_files_rwlock);
+	read_unlock_irqrestore(&card->ctl_files_rwlock, flags);
```
