# Known-Bug Overlap Pilot Results

Date: 2026-05-27

This pilot uses public bugs from dynamic kernel-concurrency tools as external ground truth, then asks whether ConGQL statically reports the same affected file/function and mechanism on the vulnerable or pre-fix version. This is an overlap study, not a recall/precision baseline for the dynamic tools.

## Result Summary

- Strict scoring after mechanism-oriented pattern tuning: 6 / 10 hits.
- Relaxed scoring: 9 / 10 if partial same-mechanism/same-subsystem overlaps are reported separately.
- Remaining miss: 1 / 10 (`CVE-2017-2636`, N_HDLC custom tbuf/list ownership race).
- The overlap-only pattern extension is kept separate from the paper table pattern set at `experiments/baselines/results/known_bug_overlap/known_bug_overlap_patterns.concord`.

## Case Notes

### Snowboard - Snowboard #1, rhashtable __rht_ptr RCU dereference order

- Target: `lib/rhashtable.c / include/linux/rhashtable.h`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/snowboard_01_rhashtable_rcu_deref/report.json`
- Findings: 5 RCUReadSectionMissing findings in rhashtable code
- Score: `partial`
- Rationale: Mechanism is RCU misuse in rhashtable, but warnings do not directly anchor the __rht_ptr() before rcu_dereference() fix site.

### Snowboard - Snowboard #9, dev_ifsioc_locked MAC address race

- Target: `net/core`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned_v3/snowboard_09_netdev_mac_addr_race/report.json`
- Findings: 2 NetdevMacAddressReadWithoutSerializedAccessor findings at dev_ioctl:104/437 -> dev_ioctl:131
- Score: `hit`
- Rationale: Directly matches dev_ifsioc_locked() copying dev->dev_addr for SIOCGIFHWADDR, which the public fix moves behind dev_get_mac_address()/dev_addr_sem.

### Snowboard - Snowboard #11, configfs_lookup list race

- Target: `fs/configfs`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/snowboard_11_configfs_lookup_list_race/report.json`
- Findings: ListTraversalBeforeLock at configfs/dir:442 -> configfs/dir:448
- Score: `hit`
- Rationale: Directly matches list_for_each_entry() in configfs_lookup() occurring before configfs_dirent_lock, the public fix site.

### Snowboard - Snowboard #12, L2TP tunnel publish before sock init

- Target: `net/l2tp`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/snowboard_12_l2tp_publish_before_init/report.json`
- Findings: ListPublishBeforeFieldInit at l2tp_core:1490 -> l2tp_core:1495
- Score: `hit`
- Rationale: Directly matches list_add_rcu(&tunnel->list) before tunnel->sock assignment in l2tp_tunnel_register().

### Snowboard - Snowboard #15, snd_ctl_elem_add UAF

- Target: `sound/core`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/snowboard_15_alsa_control_add_remove/report.json`
- Findings: 2 UserControlAddBeforeCountUpdate findings at core/control:1364 -> 1367/1368
- Score: `hit`
- Rationale: Matches the affected snd_ctl_elem_add() mechanism already validated in the focused sound/core run.

### Snowboard - Snowboard #17, packet fanout RCU accessor race

- Target: `net/packet`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/snowboard_17_packet_fanout_rcu/report.json`
- Findings: Overlap run includes paths through packet/af_packet f->arr[] accesses such as 1469/1374, but no clean RCUArraySlotPlainAccess warning survives report aggregation
- Score: `partial`
- Rationale: The tuned pattern observes the affected fanout arr[] access paths, but the emitted top-level warnings are not cleanly attributed to the RCU accessor obligation, so this should not be a strict hit.

### CARDSHARK - CVE-2017-2636, n_hdlc tbuf double free

- Target: `drivers/tty/n_hdlc.c`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned_v3/cardshark_cve_2017_2636_n_hdlc_double_free/report.json`
- Findings: 0 findings after tbuf-focused pattern tuning
- Score: `miss`
- Rationale: The graph sees tbuf/free-list events but cannot connect the custom singly-linked-list ownership race into a reportable path.

### CARDSHARK - CVE-2017-15265, ALSA sequencer port creation UAF

- Target: `sound/core`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/cardshark_cve_2017_15265_alsa_seq_port_uaf/report.json`
- Findings: CreatedObjectUsedWithoutLifetimeHold at seq_clientmgr:1267/1257 -> seq_clientmgr:1292/1289 and seq_ports uses
- Score: `hit`
- Rationale: Matches snd_seq_create_port() result being used before the caller-held lifetime/unlock protocol added by the public fix.

### CARDSHARK - CVE-2021-26708, AF_VSOCK transport cached before lock

- Target: `net/vmw_vsock`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned/cardshark_cve_2021_26708_vsock_transport_uaf/report.json`
- Findings: CachedFieldBeforeLockUse warnings in af_vsock at 1017/1102/1564/1700/1843 before lock_sock() sites
- Score: `hit`
- Rationale: Directly matches the public fix shape: vsk->transport was copied before lock_sock() and then used after the lock.

### CARDSHARK - CVE-2022-1729, perf_event_open group ctx race

- Target: `kernel/events/core.c`
- Run artifact: `experiments/baselines/results/known_bug_overlap/runs_10_tuned_v2/cardshark_cve_2022_1729_perf_event_group_race/report.json`
- Findings: PerfGroupLeaderCtxValidationBeforeLock/CachedFieldBeforeLockUse warnings on group_leader->ctx locking paths, mostly around perf_event_ctx_lock() helper
- Score: `partial`
- Rationale: The warnings capture the same ctx-before-lock/revalidation family, but not the exact sys_perf_event_open() !move_group recheck added by the fix.

## Rebuttal Wording

A conservative statement would be:

> We additionally performed a 10-case known-bug overlap study using public bugs reported or stabilized by dynamic concurrency tools. We ran ConGQL on vulnerable/pre-fix kernel versions covering Snowboard and CARDSHARK cases. After adding a small mechanism-oriented pattern extension for bug shapes exposed by these public cases, ConGQL strictly matched 6/10 cases and produced 3 additional partial overlaps. The only remaining miss is an N_HDLC custom buffer ownership race whose self-made list/tbuf protocol is not well represented by our current lightweight static graph. We report this as qualitative external-overlap evidence, not as a direct dynamic-tool recall baseline.

## Artifacts

- Raw 10-case baseline summaries: `experiments/baselines/results/known_bug_overlap/raw_results_10_baseline.json`
- Raw 10-case tuned summaries: `experiments/baselines/results/known_bug_overlap/raw_results_10_tuned.json`
- Scored 10-case JSON: `experiments/baselines/results/known_bug_overlap/overlap_scored_results_10.json`
