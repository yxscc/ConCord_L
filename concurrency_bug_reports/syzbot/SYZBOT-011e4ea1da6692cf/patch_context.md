# Patch Context: SYZBOT-011e4ea1da6692cf

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=fa7d0c17278644aa691f96d08bef8001b762f9cd

### Commit Message
```
[PATCH] Add linux-next specific files for 20231101

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   371 +
 Next/Trees        |   373 +
 Next/merge.log    | 16591 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 17336 insertions(+)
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
+origin		5a6a09e97199d6600d31383055f9d43fbbcbe86f
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	2037364ec54f5d411208b590b47d43f91ebc7dff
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
+crypto-current	b11950356c4b416d2e87941f3aa7a8bf089db72b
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
+Wed, 01 Nov 2023 08:20:22 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  50% (6042/12068)
+HEAD is now at 14ab6d425e80 Merge tag 'vfs-6.7.ctime' of gitolite.kernel.org:pub/scm/linux/kernel/git/vfs/vfs
+Merging origin/master (5a6a09e97199 Merge tag 'cgroup-for-6.7' of git://git.kernel.org/pub/scm/linux/kernel/git/tj/cgroup)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 14ab6d425e80..5a6a09e97199
+Fast-forward (no commit created; -m option ignored)
+ .../Expedited-Grace-Periods.rst                    |    2 +-
+ .../Memory-Ordering/TreeRCU-callback-registry.svg  |    9 -
+ .../RCU/Design/Memory-Ordering/TreeRCU-gp-fqs.svg  |    4 +-
+ .../RCU/Design/Memory-Ordering/TreeRCU-gp.svg      |   13 +-
+ .../RCU/Design/Memory-Ordering/TreeRCU-hotplug.svg |    4 +-
+ .../RCU/Design/Requirements/Requirements.rst       |    4 +-
+ Documentation/RCU/listRCU.rst                      |    9 +
+ Documentation/RCU/whatisRCU.rst                    |    4 +-
+ Documentation/admin-guide/cgroup-v2.rst            |  130 +-
+ Documentation/admin-guide/hw-vuln/srso.rst         |   24 +-
+ Documentation/admin-guide/kernel-parameters.txt    |   87 +-
+ Documentation/admin-guide/pm/intel_idle.rst        |   17 +-
+ Documentation/admin-guide/pstore-blk.rst           |    8 +-
+ Documentation/admin-guide/sysctl/kernel.rst        |    3 +-
+ Documentation/arch/x86/amd-memory-encryption.rst   |    2 +-
+ Documentation/arch/x86/iommu.rst                   |    2 +-
+ Documentation/arch/x86/resctrl.rst                 |   38 +-
+ Documentation/arch/x86/topology.rst                |   12 +-
+ .../memory-controllers/xlnx,versal-ddrmc-edac.yaml |   57 +
+ .../bindings/timer/cirrus,ep9301-timer.yaml        |   49 +
+ .../devicetree/bindings/timer/renesas,rz-mtu3.yaml |   67 +-
+ Documentation/filesystems/fscrypt.rst              |  109 +-
+ Documentation/filesystems/nfs/exporting.rst        |    7 +
+ Documentation/memory-barriers.txt                  |    7 +
+ Documentation/netlink/specs/nfsd.yaml              |   89 +
+ Documentation/process/changes.rst                  |    2 +-
+ Documentation/rust/index.rst                       |   19 +
+ Documentation/scheduler/sched-capacity.rst         |   13 +-
+ Documentation/scheduler/sched-energy.rst           |   29 +-
+ Documentation/scheduler/sched-rt-group.rst         |   40 +-
+ MAINTAINERS                                        |   39 +-
+ arch/alpha/include/asm/local.h                     |   33 +-
+ arch/alpha/kernel/syscalls/syscall.tbl             |    4 +
+ arch/arm/configs/hardening.config                  |    7 +
+ arch/arm/tools/syscall.tbl                         |    3 +
+ arch/arm64/configs/hardening.config                |   22 +
+ arch/arm64/include/asm/unistd.h                    |    2 +-
+ arch/arm64/include/asm/unistd32.h                  |    6 +
+ arch/arm64/kernel/smp.c                            |    4 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20231101
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=055ca83559912f2cfd91c9441427bac4caf3c74e

### Commit Message
```
[PATCH] fs/pipe: Fix lockdep false-positive in watchqueue
 pipe_write()

When you try to splice between a normal pipe and a notification pipe,
get_pipe_info(..., true) fails, so splice() falls back to treating the
notification pipe like a normal pipe - so we end up in
iter_file_splice_write(), which first locks the input pipe, then calls
vfs_iter_write(), which locks the output pipe.

Lockdep complains about that, because we're taking a pipe lock while
already holding another pipe lock.

I think this probably (?) can't actually lead to deadlocks, since you'd
need another way to nest locking a normal pipe into locking a
watch_queue pipe, but the lockdep annotations don't make that clear.

Bail out earlier in pipe_write() for notification pipes, before taking
the pipe lock.

Reported-and-tested-by: <syzbot+011e4ea1da6692cf881c@syzkaller.appspotmail.com>
Closes: https://syzkaller.appspot.com/bug?extid=011e4ea1da6692cf881c
Fixes: c73be61cede5 ("pipe: Add general notification queue support")
Signed-off-by: Jann Horn <jannh@google.com>
Link: https://lore.kernel.org/r/20231124150822.2121798-1-jannh@google.com
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 fs/pipe.c | 17 ++++++++++++-----
 1 file changed, 12 insertions(+), 5 deletions(-)
```

### File: `fs/pipe.c`

**Changed lines:**
```diff
+	/*
+	 * Reject writing to watch queue pipes before the point where we lock
+	 * the pipe.
+	 * Otherwise, lockdep would be unhappy if the caller already has another
+	 * pipe locked.
+	 * If we had to support locking a normal pipe and a notification pipe at
+	 * the same time, we could set up lockdep annotations for that, but
+	 * since we don't actually need that, it's simpler to just bail here.
+	 */
+	if (pipe_has_watch_queue(pipe))
+		return -EXDEV;
+
-	if (pipe_has_watch_queue(pipe)) {
-		ret = -EXDEV;
-		goto out;
-	}
-
```

## Section 3
- **Source**: https://github.com/thejh/linux/commit/56c486e681666d92da52d56fdf67d44564b76d50

### Commit Message
```
[PATCH] fs/pipe: Fix lockdep false-positive in watchqueue
 pipe_write()

When you try to splice between a normal pipe and a notification pipe,
get_pipe_info(..., true) fails, so splice() falls back to treating the
notification pipe like a normal pipe - so we end up in
iter_file_splice_write(), which first locks the input pipe, then calls
vfs_iter_write(), which locks the output pipe.

Lockdep complains about that, because we're taking a pipe lock while
already holding another pipe lock.

I think this probably (?) can't actually lead to deadlocks, since you'd
need another way to nest locking a normal pipe into locking a
watch_queue pipe, but the lockdep annotations don't make that clear.

Bail out earlier in pipe_write() for notification pipes, before taking
the pipe lock.

Reported-by: syzbot+011e4ea1da6692cf881c@syzkaller.appspotmail.com
Fixes: c73be61cede5 ("pipe: Add general notification queue support")
Signed-off-by: Jann Horn <jannh@google.com>
---
 fs/pipe.c | 17 ++++++++++++-----
 1 file changed, 12 insertions(+), 5 deletions(-)
```

### File: `fs/pipe.c`

**Changed lines:**
```diff
+	/*
+	 * Reject writing to watch queue pipes before the point where we lock
+	 * the pipe.
+	 * Otherwise, lockdep would be unhappy if the caller already has another
+	 * pipe locked.
+	 * If we had to support locking a normal pipe and a notification pipe at
+	 * the same time, we could set up lockdep annotations for that, but
+	 * since we don't actually need that, it's simpler to just bail here.
+	 */
+	if (pipe_has_watch_queue(pipe))
+		return -EXDEV;
+
-	if (pipe_has_watch_queue(pipe)) {
-		ret = -EXDEV;
-		goto out;
-	}
-
```
