# Patch Context: SYZBOT-140186ceba0c4961

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=697fb80a53642be624f5121b6ca9d66769c180e0

### Commit Message
```
[PATCH] bpf: Fix sockmap calling sleepable function in teardown path

syzbot reproduced the bug ...

 BUG: sleeping function called from invalid context at kernel/workqueue.c:3010

... with the following stack trace fragment ...

 start_flush_work kernel/workqueue.c:3010 [inline]
 __flush_work+0x109/0xb10 kernel/workqueue.c:3074
 __cancel_work_timer+0x3f9/0x570 kernel/workqueue.c:3162
 sk_psock_stop+0x4cb/0x630 net/core/skmsg.c:802
 sock_map_destroy+0x333/0x760 net/core/sock_map.c:1581
 inet_csk_destroy_sock+0x196/0x440 net/ipv4/inet_connection_sock.c:1130
 __tcp_close+0xd5b/0x12b0 net/ipv4/tcp.c:2897
 tcp_close+0x29/0xc0 net/ipv4/tcp.c:2909

... introduced by d8616ee2affc. Do a quick trace of the code path and the
bug is obvious:

   inet_csk_destroy_sock(sk)
     sk_prot->destroy(sk);      <--- sock_map_destroy
        sk_psock_stop(, true);   <--- true so cancel workqueue
          cancel_work_sync()     <--- splat, because *_bh_disable()

We can not call cancel_work_sync() from inside destroy path. So mark
the sk_psock_stop call to skip this cancel_work_sync(). This will avoid
the BUG, but means we may run sk_psock_backlog after or during the
destroy op. We zapped the ingress_skb queue in sk_psock_stop (safe to
do with local_bh_disable) so its empty and the sk_psock_backlog work
item will not find any pkts to process here. However, because we are
not going to wait for it or clear its ->state its possible it kicks off
or is already running. This should be 'safe' up until psock drops its
refcnt to psock->sk. The sock_put() that drops this reference is only
done at psock destroy time from sk_psock_destroy(). This is done through
workqueue when sk_psock_drop() is called on psock refnt reaches 0.
And importantly sk_psock_destroy() does a cancel_work_sync(). So trivial
fix works.

I've had hit or miss luck reproducing this caught it once or twice with
the provided reproducer when running with many runners. However, syzkaller
is very good at reproducing so relying on s
```

### File: `net/core/sock_map.c`

**Changed lines:**
```diff
-	sk_psock_stop(psock, true);
+	sk_psock_stop(psock, false);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=d8616ee2affcff37c5d315310da557a694a3303d

### Commit Message
```
[PATCH] bpf, sockmap: Fix sk->sk_forward_alloc warn_on in
 sk_stream_kill_queues

During TCP sockmap redirect pressure test, the following warning is triggered:

WARNING: CPU: 3 PID: 2145 at net/core/stream.c:205 sk_stream_kill_queues+0xbc/0xd0
CPU: 3 PID: 2145 Comm: iperf Kdump: loaded Tainted: G        W         5.10.0+ #9
Call Trace:
 inet_csk_destroy_sock+0x55/0x110
 inet_csk_listen_stop+0xbb/0x380
 tcp_close+0x41b/0x480
 inet_release+0x42/0x80
 __sock_release+0x3d/0xa0
 sock_close+0x11/0x20
 __fput+0x9d/0x240
 task_work_run+0x62/0x90
 exit_to_user_mode_prepare+0x110/0x120
 syscall_exit_to_user_mode+0x27/0x190
 entry_SYSCALL_64_after_hwframe+0x44/0xa9

The reason we observed is that:

When the listener is closing, a connection may have completed the three-way
handshake but not accepted, and the client has sent some packets. The child
sks in accept queue release by inet_child_forget()->inet_csk_destroy_sock(),
but psocks of child sks have not released.

To fix, add sock_map_destroy to release psocks.

Signed-off-by: Wang Yufen <wangyufen@huawei.com>
Signed-off-by: Daniel Borkmann <daniel@iogearbox.net>
Signed-off-by: Andrii Nakryiko <andrii@kernel.org>
Acked-by: Jakub Sitnicki <jakub@cloudflare.com>
Acked-by: John Fastabend <john.fastabend@gmail.com>
Link: https://lore.kernel.org/bpf/20220524075311.649153-1-wangyufen@huawei.com
---
 include/linux/bpf.h   |  1 +
 include/linux/skmsg.h |  1 +
 net/core/skmsg.c      |  1 +
 net/core/sock_map.c   | 23 +++++++++++++++++++++++
 net/ipv4/tcp_bpf.c    |  1 +
 5 files changed, 27 insertions(+)
```

### File: `include/linux/bpf.h`

**Changed lines:**
```diff
+void sock_map_destroy(struct sock *sk);
```

### File: `include/linux/skmsg.h`

**Changed lines:**
```diff
+	void (*saved_destroy)(struct sock *sk);
```

### File: `net/core/skmsg.c`

**Changed lines:**
```diff
+	psock->saved_destroy = prot->destroy;
```

### File: `net/core/sock_map.c`

**Changed lines:**
```diff
+void sock_map_destroy(struct sock *sk)
+{
+	void (*saved_destroy)(struct sock *sk);
+	struct sk_psock *psock;
+
+	rcu_read_lock();
+	psock = sk_psock_get(sk);
+	if (unlikely(!psock)) {
+		rcu_read_unlock();
+		if (sk->sk_prot->destroy)
+			sk->sk_prot->destroy(sk);
+		return;
+	}
+
+	saved_destroy = psock->saved_destroy;
+	sock_map_remove_links(sk, psock);
+	rcu_read_unlock();
+	sk_psock_stop(psock, true);
+	sk_psock_put(sk, psock);
+	saved_destroy(sk);
+}
+EXPORT_SYMBOL_GPL(sock_map_destroy);
+
```

### File: `net/ipv4/tcp_bpf.c`

**Changed lines:**
```diff
+	prot[TCP_BPF_BASE].destroy		= sock_map_destroy;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ff539ac73ea559a8c146d99ab14bfcaddd30547a

### Commit Message
```
[PATCH] Add linux-next specific files for 20220609

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  353 ++++
 Next/Trees        |  355 ++++
 Next/merge.log    | 4026 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 4735 insertions(+)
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
+origin		6bfb56e93bcef41859c2d5ab234ffd80b691be35
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	4798f2befab95d579807a56bbb6f99effbdc94bf
+kbuild-current	c531e24c7011c68cf04bf46e997dbb632cc2e7ca
+arc-current	f978e8023f33d15fa17ea178021f4a0ab175ab4c
+arm-current	3cfb3019979666bdf33a1010147363cf05e0f17b
+arm64-fixes	f539316fe8106b4f4b4e95c1e70a31b545523b03
+arm-soc-fixes	609a097f5f0687539490625523ec3075b7d404b8
+drivers-memory-fixes	1332661e09304b7b8e84e5edc11811ba08d12abe
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	30b5e6ef4a32ea4985b99200e06d6660a69f9246
+powerpc-fixes	3e8635fb2e072672cbc650989ffedf8300ad67fb
+s390-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		a6958951ebe7db60e84b2437ee53aa4843028726
+bpf		7c217aca85dd31dd2c8f45f6a7520767c9fae766
+ipsec		f85daf0e725358be78dfd208dea5fd665d8cb901
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		05ae2fba821c4d122ab4ba3e52144e21586c4010
+wireless	58f9d52ff689a262bec7f5713c07f5a79e115168
+rdma-fixes	118f767413ada4eef7825fbd4af7c0866f883441
+sound-current	5f3d696eea916693b2d4ed7e62794653fcdd6ec0
+sound-asoc-fixes	d1d66d35fb70bc84f324d09d03cd28407b2e92c5
+regmap-fixes	cc993887f34785da663cf9f5a165410173b4eeac
+regulator-fixes	122e951eb8045338089b086c8bd9b0b9afb04a92
+spi-fixes	6aa27071e4354c351d98e345fc888b70f335f185
+pci-current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+driver-core.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+tty.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+usb.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+phy		f2906aa863381afb0015a9eb7fefad885d4e5a56
+staging.current	96f0a54e8e65a765b3a4ad4b53751581f23279f3
+iio-fixes	dee61a0ffff512c81a11c0082ccb076c168d784d
+counter-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+char-misc.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+soundwire-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+thunderbolt-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+input-current	6ab2e51898cd4343bbdf8587af8ce8fbabddbcb5
+crypto-current	e4e62bbc6aba49a5edb3156ec65f6698ff37d228
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+modules-fixes	7390b94a3c2d93272d6da4945b81a9cf78055b7b
+dmaengine-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	ba7542eb2dd5dfc75c457198b88986642e602065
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
+Thu, 09 Jun 2022 08:37:05 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 9886142c7a22 Merge tag 'input-for-v5.19-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input
+Merging origin/master (6bfb56e93bce cert host tools: Stop complaining about deprecated OpenSSL functions)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 9886142c7a22..6bfb56e93bce
+Fast-forward (no commit created; -m option ignored)
+ arch/x86/include/asm/kvm_host.h                   |  3 ++
+ arch/x86/include/asm/uaccess.h                    |  2 +-
+ arch/x86/kvm/mmu/mmu.c                            |  2 +-
+ arch/x86/kvm/mmu/tdp_iter.c                       |  9 +++++
+ arch/x86/kvm/mmu/tdp_iter.h                       |  1 +
+ arch/x86/kvm/mmu/tdp_mmu.c                        | 38 +++++++++++++++---
+ arch/x86/kvm/svm/nested.c                         |  4 +-
+ arch/x86/kvm/svm/svm.c                            | 34 ++++++++++------
+ arch/x86/kvm/svm/svm.h                            |  2 +-
+ arch/x86/kvm/vmx/vmx.c                            |  1 +
+ arch/x86/kvm/x86.c                                | 48 +++++++++++++++++------
+ arch/x86/kvm/xen.h                                |  6 ++-
+ certs/extract-cert.c                              |  7 ++++
+ kernel/entry/kvm.c                                |  6 ---
+ scripts/sign-file.c                               |  7 ++++
+ security/keys/trusted-keys/trusted_tpm2.c         |  4 +-
+ tools/testing/selftests/kvm/x86_64/hyperv_clock.c | 10 +++--
+ virt/kvm/kvm_main.c                               |  5 ++-
+ 18 files changed, 140 insertions(+), 49 deletions(-)
+Merging fixes/fixes (d06c942efea4 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (4798f2befab9 MAINTAINERS: add Miaohe Lin as a memory-failure reviewer)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ .mailmap            |  1 +
+ MAINTAINERS         |  1 +
+ kernel/kthread.c    | 14 +++++++-------
+ mm/damon/reclaim.c  |  8 ++++++++
+ mm/memory-failure.c |  8 ++++++++
+ mm/page_isolation.c |  2 ++
+ mm/swap.c           |  2 +-
+ mm/userfaultfd.c    |  2 +-
+ 8 files changed, 29 insertions(+), 9 deletions(-)
+Merging kbuild-current/fixes (c531e24c7011 scripts/check-local-export: avoid 'wait $!' for process substitution)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Merge made by the 'ort' strategy.
+ Documentation/process/changes.rst | 12 ++++++++++++
+ scripts/Makefile.build            |  4 ++--
+ scripts/check-local-export        | 36 +++++++++++++++++++++---------------
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220609
```
