# Comments for MOZILLA-1278927

## Comment 0 by jseward@acm.org
*2016-06-08T15:26:01Z*

TSan reports races on hasCheckedOptimised (and, probably, indirectly,
on gDisableOptimize).  These are reported very quickly when doing any
surfing with a TSan-enabled build, presumably after encountering
images for the first time.

The race is trivial and (probably!) harmless, but it is unnecessary
and causes noise which makes it harder to spot other races.
gDisableOptimize is only used in one place, imgFrame::Optimize(), and
only on the main thread, so we can simply move the check to there
instead.  Also, placing the test at the single point of use seems more
logical than having it in imgFrame::imgFrame for no obvious reason.

---

## Comment 1 by jseward@acm.org
*2016-06-08T15:29:31Z*

Created attachment 8761256
Proposed fix

---

## Comment 2 by jseward@acm.org
*2016-06-08T15:30:36Z*

Created attachment 8761257
TSan complaint

---

## Comment 3 by seth.bugzilla@blackhail.net
*2016-06-09T20:25:05Z*

Comment on attachment 8761256
Proposed fix

Review of attachment 8761256:
-----------------------------------------------------------------

Thanks for fixing this issue!

::: image/imgFrame.cpp
@@ +330,5 @@
>    MOZ_ASSERT(mLockCount == 1,
>               "Should only optimize when holding the lock exclusively");
>  
> +  // Check whether image optimization is disabled.  This isn't thread-safe,
> +  // but this function runs only on the main thread, so we're OK.

I'd just leave it at "Check whether image optimization is disabled. (Not thread safe.)" or something similar. This method asserts "NS_IsMainThread()" just a few lines up, and I think that's self-documenting enough.

---

## Comment 4 by pulsebot@bmo.tld
*2016-06-20T13:48:48Z*

Pushed by jseward@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/b64db3b38fd8
TSan: data race image/imgFrame.cpp on hasCheckedOptimize.  r=seth.

---

## Comment 5 by cbook@mozilla.com
*2016-06-21T09:59:12Z*

https://hg.mozilla.org/mozilla-central/rev/b64db3b38fd8

---
