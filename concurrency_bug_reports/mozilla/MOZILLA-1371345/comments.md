# Comments for MOZILLA-1371345

## Comment 0 by bugzilla@dblohm7.ca
*2017-06-08T17:29:14Z*

This happens when GetInitialInterceptorForIID has to fallback and call GetInterceptorForIID(). The latter function needs to run some stuff on the main thread, so we should release the live set lock before doing that.

---

## Comment 1 by bugzilla@dblohm7.ca
*2017-06-08T17:53:59Z*

Created attachment 8875811
Release live set lock before posting work to main thread

---

## Comment 2 by bugzilla@dblohm7.ca
*2017-06-08T18:00:45Z*

Created attachment 8875812
Release live set lock before posting work to main thread (r2)

Some minor cleanup, basically the same patch

---

## Comment 3 by bugzilla@dblohm7.ca
*2017-06-08T20:59:42Z*

Created attachment 8875890
Release live set lock before posting work to main thread (r3)

Pretty silly of me to write an AutoLock class that doesn't... umm... lock! ;-)

---

## Comment 4 by bugzilla@dblohm7.ca
*2017-06-08T21:34:09Z*

Created attachment 8875909
Release live set lock before posting work to main thread (r4)

I missed another location where main thread activity could occur. I had to add a new function to weak reference support so that I could separate locking a strong ref from doing a subsequent QI on that strong ref.

---

## Comment 5 by jmathies@mozilla.com
*2017-06-08T21:55:08Z*

Comment on attachment 8875909
Release live set lock before posting work to main thread (r4)

Review of attachment 8875909:
-----------------------------------------------------------------

been testing with this, lock up appears fixed.

---

## Comment 6 by bugzilla@dblohm7.ca
*2017-06-08T21:57:36Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/acbfbde0a7d20e741a347e121c0a34aa938a474a
Bug 1371345: Fix deadlock caused by holding mscom Interceptor live set lock while posting work to the main thread; r=jimm

---

## Comment 7 by bugzilla@dblohm7.ca
*2017-06-08T23:47:26Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=a6214f85b69caf3a9885ab21c764302f38e0c785

---

## Comment 8 by cbook@mozilla.com
*2017-06-09T11:04:13Z*

https://hg.mozilla.org/mozilla-central/rev/acbfbde0a7d2

---
