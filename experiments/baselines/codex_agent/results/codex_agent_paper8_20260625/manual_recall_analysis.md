# Manual Recall Analysis for Codex Agent Baseline

Run directory: `experiments/baselines/codex_agent/results/codex_agent_paper8_20260625`

Judgment mode: internal manual/subagent review. A bug is counted as HIT only
when at least one Codex finding describes the same underlying concurrency bug
as the ground truth patch. Related but different root causes are counted as
MISS under the strict metric.

## Summary

| Module | Bugs | Reports | Case HITs | Unique TP Reports |
| --- | ---: | ---: | ---: | ---: |
| net/core | 16 | 3 | 1 | 1 |
| drivers/net_root | 8 | 5 | 0 | 0 |
| sound/core | 23 | 3 | 2 | 2 |
| drivers/usb/misc | 6 | 10 | 5 | 2 |
| net/tipc | 5 | 5 | 0 | 0 |
| net/xfrm | 3 | 1 | 0 | 0 |
| net/sctp | 1 | 4 | 0 | 0 |
| net/l2tp | 1 | 4 | 0 | 0 |
| **Total** | **63** | **35** | **8** | **5** |

Recall: `8/63 = 12.7%`

Strict precision: `5/35 = 14.3%`

Strict false-report rate: `30/35 = 85.7%`

## HIT Cases

| Module | Bug ID | Finding | Basis |
| --- | --- | ---: | --- |
| net/core | SYZBOT-779559d6503f3a56 | 3 | Same `drop_monitor` timer/work lifecycle cleanup bug around `send_timer` and `dm_alert_work`. |
| sound/core | SYZBOT-9437020c82413d00 | 2 | Same `snd_seq_port_get_subscription()` vs port-delete UAF on `struct snd_seq_subscribers`. |
| sound/core | SYZBOT-20ab495fadf081e8 | 3 | Same `seq_ports` subscribe/unsubscribe race around `unsubscribe_port()` and `grp->list_mutex`. |
| drivers/usb/misc | SYZBOT-0243cb250a51eeef | 10 | Same adutux disconnect/release UAF around `dev->udev` and `adu_delete()`. |
| drivers/usb/misc | SYZBOT-c3c1820847d4446b | 10 | Same adutux root cause and fix as above. |
| drivers/usb/misc | SYZBOT-cfe6d93e0abab9a0 | 2 | Same iowarrior disconnect/release race around `present`, `opened`, and `dev->mutex`. |
| drivers/usb/misc | SYZBOT-b29250c3325abff0 | 2 | Same iowarrior root cause and fix as above. |
| drivers/usb/misc | SYZBOT-a4021767a0770756 | 2 | Same iowarrior root cause and fix as above. |

## Strict MISS Notes

- `net/l2tp` is a borderline related case. The ground truth is early tunnel
  publication before the caller holds a reference; Codex finding 2 reports a
  same-socket double-create check/publish atomicity bug. It is related but not
  the same root cause under the strict metric.
- `sound/core` Codex finding 1 touches `rawmidi`, but the ground-truth rawmidi
  bugs in the eligible set concern `runtime->avail` data races, while the Codex
  finding describes a buffer resize/use-after-free pattern.
- `net/xfrm`, `net/sctp`, and `net/tipc` Codex findings are in related
  subsystems but do not match the specific ground-truth fixes.
