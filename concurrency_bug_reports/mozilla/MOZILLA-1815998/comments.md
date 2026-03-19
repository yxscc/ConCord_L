# Comments for MOZILLA-1815998

## Comment 0 by ryanvm@gmail.com
*2023-02-09T21:59:36Z*

Created attachment 9316898
tsan log

+++ This bug was initially created as a clone of Bug #1808816 +++

We've made a few attempts to fix this in bug 1808816, but it's still hitting around 25% of the time.

https://treeherder.mozilla.org/logviewer?job_id=405180880&repo=try&lineNumber=3125

---

## Comment 1 by orangefactor@bots.tld
*2023-02-13T06:49:03Z*

5 failures in 3766 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 5

Platform and build breakdown:
* linux1804-64-tsan-qr: 5
  * opt: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1815998&startday=2023-02-06&endday=2023-02-12&tree=all

---

## Comment 2 by dkeeler@mozilla.com
*2023-02-21T21:55:20Z*

Created attachment 9319073
Bug 1815998 - look for client certificates on the socket thread in IPCClientCertsParent::RecvFindObjects r?jschanck

---

## Comment 3 by pulsebot@bmo.tld
*2023-02-23T00:58:38Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4b9778ee0f64
look for client certificates on the socket thread in IPCClientCertsParent::RecvFindObjects r=jschanck

---

## Comment 4 by chorotan@mozilla.com
*2023-02-23T09:45:05Z*

https://hg.mozilla.org/mozilla-central/rev/4b9778ee0f64

---
