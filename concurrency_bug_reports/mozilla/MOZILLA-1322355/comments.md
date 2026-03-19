# Comments for MOZILLA-1322355

## Comment 0 by honzab.moz@firemni.cz
*2016-12-07T15:28:07Z*

Cause:
a vetoed redirect (redirectTo - as described at [1]) leads to double notification.  first comes from HttpBaseChannel::DoNotifyListener, when rv = failure, second comes from the regular nsHttpChannel::ContinueProcessNormal -> nsHttpChannel::CallOnStartRequest sequence when we continue processing the channel.

Solution:
cancel the channel and not call onstart/onstop when there is a pump to resume after the redirect.

[1] https://bugzilla.mozilla.org/show_bug.cgi?id=1322346#c1

---

## Comment 1 by honzab.moz@firemni.cz
*2016-12-08T09:31:16Z*

Created attachment 8817366
v1 (avoid duplicate onstartrequest notify)

This doesn't fix any crash, just the assertion failure and is not critical to land.  I want this to land separately from bug 1318759.

---

## Comment 2 by honzab.moz@firemni.cz
*2016-12-08T09:31:29Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=29602bb0fbe6d048e0a8aaff5f550142b386d347

---

## Comment 3 by honzab.moz@firemni.cz
*2016-12-08T09:32:29Z*

*** Bug 1322346 has been marked as a duplicate of this bug. ***

---

## Comment 4 by honzab.moz@firemni.cz
*2016-12-08T09:34:52Z*

(find reviewer after bug 1318759 baked)

---

## Comment 5 by honzab.moz@firemni.cz
*2016-12-15T17:08:17Z*

Comment on attachment 8817366
v1 (avoid duplicate onstartrequest notify)

The actual change is in nsHttpChannel::StartRedirectChannelToURI only.  The rest just adds useful LOGs that helped me to identify the issue here.

Michal, feel free to bounce back the r? request, I'm not sure who should do this.

---

## Comment 6 by michal.novotny@gmail.com
*2017-01-17T15:03:16Z*

Comment on attachment 8817366
v1 (avoid duplicate onstartrequest notify)

Review of attachment 8817366:
-----------------------------------------------------------------

Looks good to me, but I'm not sure I understand this code enough to reveal a potential problem.

---

## Comment 7 by honzab.moz@firemni.cz
*2017-02-16T14:13:39Z*

Created attachment 8838027
v1 [merged] (avoid duplicate onstartrequest notify)

https://treeherder.mozilla.org/#/jobs?repo=try&revision=bbb07e0f92c916176b47ba46a164617f84ac346c

---

## Comment 8 by honzab.moz@firemni.cz
*2017-02-16T14:21:21Z*

Created attachment 8838028
v1 [merged, commit message] (avoid duplicate onstartrequest notify)

---

## Comment 9 by honzab.moz@firemni.cz
*2017-02-21T19:30:21Z*

Created attachment 8839624
v1 [merged again, commit message] (avoid duplicate onstartrequest notify)

---

## Comment 10 by pulsebot@bmo.tld
*2017-02-21T20:24:06Z*

Pushed by ryanvm@gmail.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/a93c0f43ccf8
Cancel http:// channel when secure update (redirect) to https:// is vetoed to avoid duplicate OnStartRequest notification + added logs. r=michal

---

## Comment 11 by kwierso@gmail.com
*2017-02-21T20:38:09Z*

I had to back this out for android build bustage like https://treeherder.mozilla.org/logviewer.html#?job_id=79155484&repo=mozilla-inbound

https://hg.mozilla.org/integration/mozilla-inbound/rev/bc401cae3a90

---

## Comment 12 by honzab.moz@firemni.cz
*2017-02-22T13:29:32Z*

(In reply to Wes Kocher (:KWierso) from comment #11)
> I had to back this out for android build bustage like
> https://treeherder.mozilla.org/logviewer.html#?job_id=79155484&repo=mozilla-
> inbound
> 
> https://hg.mozilla.org/integration/mozilla-inbound/rev/bc401cae3a90

Thanks.  It needs the new printf-fu apparently.

---

## Comment 13 by honzab.moz@firemni.cz
*2017-02-22T13:38:51Z*

Created attachment 8839910
v1.1 [fixed build issue on And4.2x86] (avoid duplicate onstartrequest notify)

https://treeherder.mozilla.org/#/jobs?repo=try&revision=6737c2d791a48d3583ce1dfc0feff1ead795b5ce

---

## Comment 14 by honzab.moz@firemni.cz
*2017-02-22T17:10:42Z*

Created attachment 8839996
v1.2 [one more build fix]

https://treeherder.mozilla.org/#/jobs?repo=try&revision=9b578cd9716d30f73444c768238895f36bd93617

---

## Comment 15 by honzab.moz@firemni.cz
*2017-02-22T17:46:50Z*

Passed!

---

## Comment 16 by pulsebot@bmo.tld
*2017-02-22T19:55:16Z*

Pushed by ryanvm@gmail.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/b77ceef12298
Cancel http:// channel when secure update (redirect) to https:// is vetoed to avoid duplicate OnStartRequest notification + added logs. r=michal

---

## Comment 17 by cbook@mozilla.com
*2017-02-23T14:11:05Z*

https://hg.mozilla.org/mozilla-central/rev/b77ceef12298

---
