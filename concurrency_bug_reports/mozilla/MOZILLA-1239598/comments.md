# Comments for MOZILLA-1239598

## Comment 0 by suro001@gmail.com
*2016-01-14T06:25:11Z*

Hit this assertion when running media tests on emulator-x86-kk.

###!!! ERROR: Potential deadlock detected:
=== Cyclical dependency starts at
--- ReentrantMonitor : MediaSystemResourceManager.mReentrantMonitor calling context
  [stack trace unavailable]
--- Next dependency:
--- Mutex : MediaCodecProxy::mMediaCodecLock (currently acquired)
 calling context
  [stack trace unavailable]
=== Cycle completed at
--- ReentrantMonitor : MediaSystemResourceManager.mReentrantMonitor calling context
  [stack trace unavailable]
Deadlock may happen for some other execution

---

## Comment 1 by sotaro.ikeda.g@gmail.com
*2016-01-14T07:09:43Z*

The problem seems to happen when codec allocation failed.

---

## Comment 2 by sotaro.ikeda.g@gmail.com
*2016-01-14T07:11:34Z*

(In reply to Sotaro Ikeda [:sotaro] from comment #1)
> The problem seems to happen when codec allocation failed.

cycle could happen only during callback of MediaSystemResourceClient.

---

## Comment 3 by sotaro.ikeda.g@gmail.com
*2016-01-14T07:16:11Z*

From the source ,the problem does not exit to OMXCodecProxy.

---

## Comment 4 by sotaro.ikeda.g@gmail.com
*2016-01-14T07:22:16Z*

Created attachment 8707782
patch - Do not call ReleaseMediaCodec() during callback

---

## Comment 5 by bechen@mozilla.com
*2016-01-14T08:34:04Z*

Comment on attachment 8707782
patch - Do not call ReleaseMediaCodec() during callback

Review of attachment 8707782:
-----------------------------------------------------------------

I'm a little worried about the |ReleaseMediaCodec| will be invoked on other thread when destroy MediaCodecProxy object.
Since the ImageBridge thread doesn't support tail dispatch, is it possible the |ReleaseMediaCodec| and |ResourceReserved| run simultaneously when the promise be rejected?

---

## Comment 6 by blakewu0205@gmail.com
*2016-01-15T02:07:40Z*

Comment on attachment 8707782
patch - Do not call ReleaseMediaCodec() during callback

Forward this review to :bechen since he is also looking into this bug.

---

## Comment 7 by sotaro.ikeda.g@gmail.com
*2016-01-15T03:03:56Z*

I rechecked the code. mMediaCodecLock seems unnecessary anymore that was added by Bug 1132832.

---

## Comment 8 by sotaro.ikeda.g@gmail.com
*2016-01-15T03:08:51Z*

(In reply to Benjamin Chen [:bechen] from comment #5)
> 
> Review of attachment 8707782:
> -----------------------------------------------------------------
> 
> I'm a little worried about the |ReleaseMediaCodec| will be invoked on other
> thread when destroy MediaCodecProxy object.
> Since the ImageBridge thread doesn't support tail dispatch, is it possible
> the |ReleaseMediaCodec| and |ResourceReserved| run simultaneously when the
> promise be rejected?

Current implementation seems to have a problem. I am going to update MediaCodecProxy::ReleaseMediaCodec().

---

## Comment 9 by bechen@mozilla.com
*2016-01-15T03:21:05Z*

(In reply to JW Wang [:jwwang] from comment #0)
> Hit this assertion when running media tests on emulator-x86-kk.
> 
> ###!!! ERROR: Potential deadlock detected:
> === Cyclical dependency starts at
> --- ReentrantMonitor : MediaSystemResourceManager.mReentrantMonitor calling
> context
>   [stack trace unavailable]
> --- Next dependency:
> --- Mutex : MediaCodecProxy::mMediaCodecLock (currently acquired)
>  calling context
>   [stack trace unavailable]
> === Cycle completed at
> --- ReentrantMonitor : MediaSystemResourceManager.mReentrantMonitor calling
> context
>   [stack trace unavailable]
> Deadlock may happen for some other execution

mReentrantMonitor is a reentrantMonitor, so the codec allocation failed won't deadlock.

---

## Comment 10 by sotaro.ikeda.g@gmail.com
*2016-01-15T04:00:58Z*

From code, it would cause deadlock. lock is held opposite order like the following.

// MediaCodecProxy::ReleaseMediaCodec()
[1] MediaCodecProxy::mMediaCodecLock
[2] MediaSystemResourceManager.mReentrantMonitor

// MediaCodecProxy::ResourceReserved() // callback
[1] MediaSystemResourceManager.mReentrantMonitor is already held
[2] MediaCodecProxy::mMediaCodecLock

---

## Comment 11 by sotaro.ikeda.g@gmail.com
*2016-01-15T04:35:07Z*

Created attachment 8708192
patch - Do not call ReleaseMediaCodec() during callback

---

## Comment 12 by sotaro.ikeda.g@gmail.com
*2016-01-15T04:37:37Z*

Created attachment 8708193
patch - Fix potential deadlock and race condition

---

## Comment 13 by bechen@mozilla.com
*2016-01-15T07:15:50Z*

Comment on attachment 8708193
patch - Fix potential deadlock and race condition

Review of attachment 8708193:
-----------------------------------------------------------------

::: dom/media/omx/MediaCodecProxy.cpp
@@ +89,5 @@
>                                   bool aEncoder)
>    : mCodecLooper(aLooper)
>    , mCodecMime(aMime)
>    , mCodecEncoder(aEncoder)
> +  , mPromiseMonitor("MediaCodecProxy::::mPromiseMonitor")

Too many colons.

---

## Comment 14 by sotaro.ikeda.g@gmail.com
*2016-01-15T14:57:52Z*

Created attachment 8708393
patch - Fix potential deadlock and race conditio

Apply the comment. Carry "r=bechen".

---

## Comment 15 by sotaro.ikeda.g@gmail.com
*2016-01-15T15:05:34Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=86bbf77c8a7b

---

## Comment 16 by pulsebot@bmo.tld
*2016-01-18T01:04:33Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/10e7bf5884cf

---

## Comment 17 by cbook@mozilla.com
*2016-01-18T13:27:12Z*

https://hg.mozilla.org/mozilla-central/rev/10e7bf5884cf

---
