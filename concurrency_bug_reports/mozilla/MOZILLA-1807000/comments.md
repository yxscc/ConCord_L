# Comments for MOZILLA-1807000

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-12-22T13:53:55Z*

**Filed by:** rvandermeulen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=400445541&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/AEdpO3_3SaOXqwyA37OOqQ/runs/0/artifacts/public/logs/live_backing.log

---
```
Trying to enable wdspec-headless in TSAN mode, this race is hitting frequently.
```

---

## Comment 1 by ryanvm@gmail.com
*2022-12-22T13:59:57Z*

Created attachment 9309556
tsan output

Also one on line 31:
https://treeherder.mozilla.org/logviewer?job_id=400445549&repo=try&lineNumber=38376

---

## Comment 2 by ryanvm@gmail.com
*2022-12-22T14:01:23Z*

Created attachment 9309557
more tsan output

---

## Comment 3 by ryanvm@gmail.com
*2023-01-04T03:22:48Z*

*** Bug 1758056 has been marked as a duplicate of this bug. ***

---

## Comment 4 by emilio@crisal.io
*2023-01-04T15:15:56Z*

Created attachment 9310670
Bug 1807000 - Use a DataMutex in HeadlessCompositorWidget. r=stransky,#gfx-reviewers


Much like GtkCompositorWidget. Clean some stuff up while at it.

---

## Comment 5 by continuation@gmail.com
*2023-01-04T22:22:24Z*

Testing only, so I'm unhiding this.

---

## Comment 6 by pulsebot@bmo.tld
*2023-01-05T16:06:32Z*

Pushed by ealvarez@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6f811e87082a
Use a DataMutex in HeadlessCompositorWidget. r=gfx-reviewers,nical

---

## Comment 7 by nerli@mozilla.com
*2023-01-05T21:36:28Z*

https://hg.mozilla.org/mozilla-central/rev/6f811e87082a

---
