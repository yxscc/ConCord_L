# Comments for MOZILLA-1880590

## Comment 0 by jld@mozilla.com
*2024-02-16T04:04:53Z*

[Seen in a Try run][try] with the forkserver pref flipped.  There's a race between `ProcessWatcher` checking if the fork server is in use (via `ForkServiceChild::Get`) and the fork server shutdown path (`ForkServerLauncher::Observe` → `StopForkServer`).  The race seems to be benign, but it causes test failures.  I have an idea for a simple fix.

[try]: https://treeherder.mozilla.org/logviewer?job_id=447415982&repo=try&lineNumber=2550

---

## Comment 1 by jld@mozilla.com
*2024-02-29T04:42:31Z*

Created attachment 9388295
Bug 1880590 - Fix benign data race during fork server shutdown.

There's a race between `ProcessWatcher` checking if the fork server is
in use (via `ForkServiceChild::Get`) and the fork server shutdown path
(`ForkServerLauncher::Observe` calling `StopForkServer`).  The race
seems to be benign, but it causes test failures under TSan.

As a relatively simple fix, this patch changes `ProcessWatcher` to check
an atomic flag which is true if the fork server has ever been run.
(This also means that, in the case where the fork server has been shut
down but some of its child processes are still running, we will continue
to use the `kill(pid, 0)` fallback.)

---

## Comment 2 by pulsebot@bmo.tld
*2024-03-02T08:46:59Z*

Pushed by jedavis@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/5a7ed47d6d46
Fix benign data race during fork server shutdown. r=nika

---

## Comment 3 by nfay@mozilla.com
*2024-03-02T21:59:09Z*

https://hg.mozilla.org/mozilla-central/rev/5a7ed47d6d46

---
