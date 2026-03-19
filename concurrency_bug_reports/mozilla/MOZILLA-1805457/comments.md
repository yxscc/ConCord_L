# Comments for MOZILLA-1805457

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-12-13T16:16:04Z*

**Filed by:** jcoppeard [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=399099761&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ZUuY22JWTci9hu_prlPsfA/runs/0/artifacts/public/logs/live_backing.log

---
```
As reported by RyanVM when running mochitest-devtools tests under TSAN.

https://treeherder.mozilla.org/logviewer?job_id=399099761&repo=try&lineNumber=4463-4693
```

---

## Comment 1 by jcoppeard@mozilla.com
*2022-12-14T09:31:35Z*

Created attachment 9308204
Bug 1805457 - Don't trace Wasm instance's object_ edge more than once r?sfink


Previously this traced wasm::Instance's object_ edge when it needed to trace
the WasmInstanceObject. That was kind of wrong but it worked except for the
fact that it meant that this edge could be traced from different threads at the
same time during compacting (and probably in parallel marking too).

It's clearer to get the object and trace that if that is what is required.

I removed the comment from Instance::tracePrivate because it makes it sound
like you can get away without tracing every edge if there's some justification.
This is potentially confusing. All edges must be traced.

---

## Comment 2 by pulsebot@bmo.tld
*2022-12-14T20:57:26Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/3bea0e8a2bc0
Don't trace Wasm instance's object_ edge more than once r=sfink

---

## Comment 3 by smolnar@mozilla.com
*2022-12-15T09:32:15Z*

https://hg.mozilla.org/mozilla-central/rev/3bea0e8a2bc0

---

## Comment 4 by jcoppeard@mozilla.com
*2022-12-15T14:06:27Z*

This failure is still showing up when running TSAN tests on try.

---

## Comment 5 by pulsebot@bmo.tld
*2022-12-15T14:38:03Z*

Backout by sstanca@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/9838c03ad213
Backed out changeset 3bea0e8a2bc0 as requested by jonco. CLOSED TREE

---

## Comment 6 by jcoppeard@mozilla.com
*2022-12-15T17:39:20Z*

Created attachment 9308550
Bug 1805457 - Add TraceInstanceEdge to trace edges from GC things to wasm::Instances r?sfink


The previous attempt was still a data race because it read the object pointer
out of the Instance during compacting when it could be being updated on a
separate thread.

This skips tracing these edges in compacting and makes it clear that this is
unnecessary for edges to non-GC-thing Instance objects.

---

## Comment 7 by pulsebot@bmo.tld
*2022-12-15T18:14:08Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d0a3f49a57f4
Add TraceInstanceEdge to trace edges from GC things to wasm::Instances r=sfink

---

## Comment 8 by aryx.bugmail@gmx-topmail.de
*2022-12-15T19:59:28Z*

Backout merged to central: https://hg.mozilla.org/mozilla-central/rev/9838c03ad213

---

## Comment 9 by nfay@mozilla.com
*2022-12-16T09:43:50Z*

https://hg.mozilla.org/mozilla-central/rev/d0a3f49a57f4

---
