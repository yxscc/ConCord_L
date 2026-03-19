# Patch Context: SYZBOT-3a0ebe8a52b89c63

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=7271b2a530428b879443b274c191b34536a4ea11

### Commit Message
```
[PATCH] Add linux-next specific files for 20230818

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   366 +
 Next/Trees        |   368 +
 Next/merge.log    | 16374 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 17109 insertions(+)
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
+origin		16931859a6500d360b90aeacab3b505a3560a3ed
+fixes		d528014517f2b0531862c02865b9d4c908019dc4
+mm-hotfixes	795208ee483a985a9479bfb58385afc7454c471e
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
+net		820a38d8f2cb3a749ffb7bbde206acec9a387411
+bpf		23d775f12dcd23d052a4927195f15e970e27ab26
+ipsec		f3ec2b5d879ef5bbcb24678914641343cb6399a2
+netfilter	de4c5efeeca7172306bdc2e3efc0c6c3953bb338
+ipvs		de4c5efeeca7172306bdc2e3efc0c6c3953bb338
+wireless	609a1bcd7bebac90a1b443e9fed47fd48dac5799
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	2ccdd1b13c591d306f0401d98dedc4bdcd02b421
+sound-current	46cdff2369cbdf8d78081a22526e77bd1323f563
+sound-asoc-fixes	19cf853660c2ed1a405ecef46846cbfb2b66dbda
+regmap-fixes	52a93d39b17dc7eb98b6aa3edb93943248e03b2f
+regulator-fixes	d116c647655108e6f8eb5398e371d5fa24555bbd
+spi-fixes	71a158b9fe091f6b70582f19350d35b998489414
+pci-current	cc22522fd55e257c86d340ae9aedc122e705a435
+driver-core.current	5d0c230f1de8c7515b6567d9afba1f196fb4e2f4
+tty.current	04c7f60ca477ffbf7b7910320482335050f0d23a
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
+crypto-current	0b7ec177b589842c0abf9e91459c83ba28d32452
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
+Fri, 18 Aug 2023 09:18:58 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  50% (5654/11230)
+HEAD is now at 4853c74bd7ab Merge tag 'parisc-for-6.5-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/deller/parisc-linux
+Merging origin/master (16931859a650 Merge tag 'nfsd-6.5-4' of git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 4853c74bd7ab..16931859a650
+Fast-forward (no commit created; -m option ignored)
+ net/sunrpc/svcsock.c | 3 +++
+ 1 file changed, 3 insertions(+)
+Merging fixes/fixes (d528014517f2 Revert ".gitignore: ignore *.cover and *.mbx")
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (795208ee483a mm: multi-gen LRU: don't spin during memcg release)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Auto-merging mm/memory.c
+Merge made by the 'ort' strategy.
+ arch/powerpc/mm/book3s64/subpage_prot.c    |  1 +
+ arch/riscv/mm/pageattr.c                   |  1 +
+ arch/s390/mm/gmap.c                        |  5 +++++
+ fs/nilfs2/segment.c                        |  5 +++++
+ fs/proc/task_mmu.c                         |  8 +++++--
+ include/linux/huge_mm.h                    |  3 ---
+ include/linux/mm.h                         | 21 ++++++++++++-----
+ include/linux/mm_types.h                   |  9 ++++++++
+ include/linux/pagewalk.h                   | 11 +++++++++
+ lib/radix-tree.c                           |  1 -
+ mm/damon/vaddr.c                           |  2 ++
+ mm/gup.c                                   | 30 ++++++++++++++++++++-----
+ mm/hmm.c                                   |  1 +
+ mm/huge_memory.c                           |  5 ++---
+ mm/internal.h                              | 17 ++++++++++++++
+ mm/ksm.c                                   | 25 +++++++++++++--------
+ mm/madvise.c                               |  9 +++++---
+ mm/memcontrol.c                            |  2 ++
+ mm/memory-failure.c                        | 12 ++++++----
+ mm/memory.c                                |  3 +++
+ mm/mempolicy.c                             | 22 +++++++++++-------
+ mm/migrate_device.c                        |  1 +
+ mm/mincore.c                               |  1 +
+ mm/mlock.c                                 |  1 +
+ mm/mprotect.c                              |  1 +
+ mm/pagewalk.c                              | 36 +++++++++++++++++++++++++++---
+ mm/shmem.c                                 | 19 +++++++++++++++-
+ mm/vmalloc.c                               |  4 ++++
+ mm/vmscan.c                                | 14 +++++++-----
+ tools/testing/selftests/cgroup/test_kmem.c |  4 ++--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230818
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dd613a4e45f8d35f49a63a2064e5308fa5619e29

### Commit Message
```
[PATCH] HID: uclogic: Correct devm device reference for hidinput
 input_dev name

Reference the HID device rather than the input device for the devm
allocation of the input_dev name. Referencing the input_dev would lead to a
use-after-free when the input_dev was unregistered and subsequently fires a
uevent that depends on the name. At the point of firing the uevent, the
name would be freed by devres management.

Use devm_kasprintf to simplify the logic for allocating memory and
formatting the input_dev name string.

Reported-by: syzbot+3a0ebe8a52b89c63739d@syzkaller.appspotmail.com
Closes: https://lore.kernel.org/linux-input/ZOZIZCND+L0P1wJc@penguin/T/
Reported-by: Maxime Ripard <mripard@kernel.org>
Closes: https://lore.kernel.org/linux-input/ZOZIZCND+L0P1wJc@penguin/T/#m443f3dce92520f74b6cf6ffa8653f9c92643d4ae
Fixes: cce2dbdf258e ("HID: uclogic: name the input nodes based on their tool")
Suggested-by: Maxime Ripard <mripard@kernel.org>
Suggested-by: Dmitry Torokhov <dmitry.torokhov@gmail.com>
Signed-off-by: Rahul Rameshbabu <sergeantsagara@protonmail.com>
Reviewed-by: Maxime Ripard <mripard@kernel.org>
Link: https://lore.kernel.org/r/20230824061308.222021-2-sergeantsagara@protonmail.com
Signed-off-by: Benjamin Tissoires <bentiss@kernel.org>
---
 drivers/hid/hid-uclogic-core.c | 13 +++----------
 1 file changed, 3 insertions(+), 10 deletions(-)
```

### File: `drivers/hid/hid-uclogic-core.c`

**Changed lines:**
```diff
-	char *name;
-	size_t len;
-	if (suffix) {
-		len = strlen(hdev->name) + 2 + strlen(suffix);
-		name = devm_kzalloc(&hi->input->dev, len, GFP_KERNEL);
-		if (name) {
-			snprintf(name, len, "%s %s", hdev->name, suffix);
-			hi->input->name = name;
-		}
-	}
+	if (suffix)
+		hi->input->name = devm_kasprintf(&hdev->dev, GFP_KERNEL,
+						 "%s %s", hdev->name, suffix);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=699fb50d99039a50e7494de644f96c889279aca3

### Commit Message
```
[PATCH] drivers: base: Free devm resources when unregistering a
 device

In the current code, devres_release_all() only gets called if the device
has a bus and has been probed.

This leads to issues when using bus-less or driver-less devices where
the device might never get freed if a managed resource holds a reference
to the device. This is happening in the DRM framework for example.

We should thus call devres_release_all() in the device_del() function to
make sure that the device-managed actions are properly executed when the
device is unregistered, even if it has neither a bus nor a driver.

This is effectively the same change than commit 2f8d16a996da ("devres:
release resources on device_del()") that got reverted by commit
a525a3ddeaca ("driver core: free devres in device_release") over
memory leaks concerns.

This patch effectively combines the two commits mentioned above to
release the resources both on device_del() and device_release() and get
the best of both worlds.

Fixes: a525a3ddeaca ("driver core: free devres in device_release")
Signed-off-by: David Gow <davidgow@google.com>
Signed-off-by: Maxime Ripard <mripard@kernel.org>
Link: https://lore.kernel.org/r/20230720-kunit-devm-inconsistencies-test-v3-3-6aa7e074f373@kernel.org
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/base/core.c                      | 11 +++++++++++
 drivers/base/test/platform-device-test.c |  2 --
 drivers/base/test/root-device-test.c     |  2 --
 3 files changed, 11 insertions(+), 4 deletions(-)
```

### File: `drivers/base/core.c`

**Changed lines:**
```diff
+	/*
+	 * If a device does not have a driver attached, we need to clean
+	 * up any managed resources. We do this in device_release(), but
+	 * it's never called (and we leak the device) if a managed
+	 * resource holds a reference to the device. So release all
+	 * managed resources here, like we do in driver_detach(). We
+	 * still need to do so again in device_release() in case someone
+	 * adds a new resource after this point, though.
+	 */
+	devres_release_all(dev);
+
```

### File: `drivers/base/test/platform-device-test.c`

**Changed lines:**
```diff
-	kunit_skip(test, "This needs to be fixed in the core.");
-
```

### File: `drivers/base/test/root-device-test.c`

**Changed lines:**
```diff
-	kunit_skip(test, "This needs to be fixed in the core.");
-
```
