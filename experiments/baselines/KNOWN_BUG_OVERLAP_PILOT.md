# Known-Bug Overlap Pilot

This note defines a small overlap experiment for dynamic kernel-concurrency tools. The goal is not to run the dynamic tools on our benchmark, but to use their own public known-bug evidence as a target set and ask whether ConGQL can statically report the same bug classes.

## Comparison Rule

For each known bug, count ConGQL as an overlap hit only if a warning:

- is produced on the vulnerable code version or a close pre-fix version,
- touches the affected file/function from the public fix/reproducer,
- and matches the bug mechanism described by the dynamic-tool artifact or paper.

This should be reported as `detected / applicable known bugs`, not as general recall. Dynamic fuzzing artifacts usually do not provide a complete "all bugs" denominator.

## Pilot Set

### 1. Snowboard #1: RCU dereference race in rhashtable

- Source: Snowboard fixed-bug list.
- Ground truth: Linux commit `1748f6a2cbc4694523f16da1c892b59861045b9d`.
- Summary: `rhashtable: Fix unprotected RCU dereference in __rht_ptr`.
- Affected code: `include/linux/rhashtable.h`.
- Bug type: data race / missing RCU accessor.
- ConGQL feasibility: high as a manual overlap target because the pattern library has RCU pointer contract checks (`q28_rcu_pointer_contract.concord`, `q4_missing_rcu_protection.concord`). It is less convenient as an automated module run because the affected code is a shared header rather than a module directory.

### 2. Snowboard #9: net device MAC address race

- Source: Snowboard fixed-bug list.
- Ground truth: Linux commit `3b23a32a63219f51a5298bc55a65ecee866e79d0`.
- Summary: `net: fix dev_ifsioc_locked() race condition`.
- Affected code: `net/core/dev.c`, `net/core/dev_ioctl.c`, `net/core/rtnetlink.c`, `drivers/net/tun.c`, `drivers/net/tap.c`.
- Bug type: data race between `dev_ifsioc_locked()` and `eth_commit_mac_addr_change()` / MAC address mutation.
- ConGQL feasibility: medium. The target is in existing/easy modules (`net/core`, `drivers/net_root`), but the current pattern library does not appear to have a specific "field copy versus field update needs shared lock" pattern. It may be partially covered by field-access race patterns.

### 3. Snowboard #11: configfs lookup/list race

- Source: Snowboard fixed-bug list.
- Ground truth: Linux commit `c42dd069be8dfc9b2239a5c89e73bbd08ab35de0`.
- Summary: `configfs: fix a race in configfs_lookup()`.
- Affected code: `fs/configfs/dir.c`.
- Bug type: data race / missing lock around list traversal; `configfs_lookup()` iterates `s_children` while `configfs_dir_lseek()` can delete from the list.
- ConGQL feasibility: medium-low. This is a clean concurrency bug but our current patterns are not strongly list-iteration-lock specific. It is still a good negative/partial case for the pilot.

### 4. Snowboard #12: L2TP publish-before-init

- Source: Snowboard fixed-bug list.
- Ground truth: Linux commit `69e16d01d1de4f1249869de342915f608feb55d5`.
- Summary: `net: fix a concurrency bug in l2tp_tunnel_register()`.
- Affected code: `net/l2tp/l2tp_core.c`.
- Bug type: order violation / publish before initialization. `list_add_rcu()` published a tunnel before `tunnel->sock` was initialized.
- ConGQL feasibility: high. This matches existing L2TP/tunnel and publish-before-init patterns (`q16_publish_before_init.concord`, `q25_tunnel_session_lifecycle.concord`) and the module is already part of our paper-style evaluation set.

### 5. Snowboard #15: ALSA control add/remove race

- Source: Snowboard fixed-bug list and syzbot record.
- Ground truth: Snowboard links Linaro patch `421808`; syzbot maps the same `snd_ctl_elem_add` UAF to upstream fix `e1a7bfe38079`.
- Summary: data race / UAF in `snd_ctl_elem_add()`.
- Affected code: `sound/core/control.c`.
- Bug type: use-after-free caused by racing add/remove of user controls.
- ConGQL feasibility: high. The current pattern library explicitly names this case in `q29_sound_subsystem_race.concord`.

### 6. Snowboard #17: packet fanout RCU race

- Source: Snowboard fixed-bug list.
- Ground truth: Linux commit `94f633ea8ade8418634d152ad0931133338226f6`.
- Summary: `net/packet: remove data races in fanout operations`.
- Affected code: `net/packet/af_packet.c`, `net/packet/internal.h`.
- Bug type: data race / missing RCU accessors around `packet_fanout->arr`.
- ConGQL feasibility: high-medium. The mechanism is directly about missing `rcu_dereference()` / `rcu_assign_pointer()`, which matches RCU contract patterns. The exact module `net/packet` is not in the current 8-module paper config but should be runnable as an added target.

### 7. CARDSHARK CVE-2017-2636: n_hdlc double free

- Source: CARDSHARK reproducer `src/lib/lib_cve-2017-2636.c`.
- Ground truth: Linux commit `82f2341c94d270421f383641b7cd670e474db56b`.
- Summary: `tty: n_hdlc: get rid of racy n_hdlc.tbuf`.
- Affected code: `drivers/tty/n_hdlc.c`.
- Bug type: race leading to double free / UAF in N_HDLC transmit-buffer handling.
- ConGQL feasibility: medium-low. It is a real concurrency lifetime bug, but it is list/buffer ownership specific and not obviously covered by current higher-level UAF patterns.

### 8. CARDSHARK CVE-2017-15265: ALSA sequencer port UAF

- Source: CARDSHARK reproducer `src/lib/lib_cve-2017-15265.c`.
- Ground truth: Linux commit `71105998845fb012937332fe2e806d443c09e026`.
- Summary: `ALSA: seq: Fix use-after-free at creating a port`.
- Affected code: `sound/core/seq/seq_clientmgr.c`, `sound/core/seq/seq_ports.c`.
- Bug type: use-after-free between port creation and deletion through `/dev/snd/seq` ioctls.
- ConGQL feasibility: high. This belongs to `sound/core`, and `q29_sound_subsystem_race.concord` contains sequencer-port race patterns.

### 9. CARDSHARK CVE-2021-26708: AF_VSOCK transport UAF

- Source: CARDSHARK reproducer `src/lib/lib_cve-2021-26708.c`.
- Ground truth: Linux commit `c518adafa39f37858697ac9309c6cf1805581446`.
- Summary: `vsock: fix the race conditions in multi-transport support`.
- Affected code: `net/vmw_vsock/af_vsock.c`.
- Bug type: use-after-free / stale pointer caused by copying `vsk->transport` before `lock_sock()`.
- ConGQL feasibility: medium. The bug has a clear stale-pointer-after-lock pattern, and socket syscall race patterns may partially apply (`q26_socket_syscall_race.concord`). It likely needs a specific pattern for "cached field before lock, use after lock".

### 10. CARDSHARK CVE-2022-1729: perf event group race

- Source: CARDSHARK reproducer `src/lib/lib_cve-2022-1729.c`.
- Ground truth: Linux commit `3ac6487e584a1eb54071dbe1212e05b884136704`.
- Summary: `perf: Fix sys_perf_event_open() race against self`.
- Affected code: `kernel/events/core.c`.
- Bug type: race in `perf_event_open()` group/context validation; can lead to UAF.
- ConGQL feasibility: low-medium. It is a strong known bug, but it is outside the current module set and relies on subtle lock/revalidation semantics. It is useful as a hard negative or future-pattern case.

## First-Pass Expectation

This pilot should not promise that all 10 are directly runnable today. A realistic first pass is:

- likely overlap hits: Snowboard #12, Snowboard #15, Snowboard #17, CARDSHARK CVE-2017-15265;
- plausible/partial: Snowboard #1, Snowboard #9, Snowboard #11, CARDSHARK CVE-2021-26708;
- likely misses or future work: CARDSHARK CVE-2017-2636, CARDSHARK CVE-2022-1729.

The rebuttal framing can be: we used public dynamic-tool bug ground truth, not our own curated benchmark, and tested whether ConGQL's static patterns overlap with bugs that dynamic systems found or stabilized.

## Next Concrete Step

Create a small evaluation config with runnable target directories for the high-confidence cases first:

- `net/l2tp` at `69e16d01d1de4f1249869de342915f608feb55d5^`;
- `sound/core` at `e1a7bfe38079^` and `71105998845fb012937332fe2e806d443c09e026^`;
- `net/packet` at `94f633ea8ade8418634d152ad0931133338226f6^`;
- optionally `net/vmw_vsock` at `c518adafa39f37858697ac9309c6cf1805581446^`.

Then run ConGQL on these modules and score each known bug as `hit`, `partial`, `miss`, or `not runnable`.
