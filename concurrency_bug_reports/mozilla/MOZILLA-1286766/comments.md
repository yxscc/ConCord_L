# Comments for MOZILLA-1286766

## Comment 0 by suro001@gmail.com
*2016-07-14T07:28:20Z*

sSuspendBackgroundVideoDelay is read in VisibilityChanged() off the main thread and written in the every constructor of MDSM.

---

## Comment 1 by suro001@gmail.com
*2016-07-14T07:51:06Z*

Created attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

Review commit: https://reviewboard.mozilla.org/r/64182/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/64182/

---

## Comment 2 by mozbugz@squelart.com
*2016-07-14T08:18:12Z*

Comment on attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

https://reviewboard.mozilla.org/r/64182/#review61224

LGTM as it solves the race.
But I think Dan should have a look too, as this change means the pref will only be read once per Firefox session.

---

## Comment 3 by suro001@gmail.com
*2016-07-14T09:18:17Z*

Do we have use cases that need this pref value to change on the fly?

---

## Comment 4 by u480271@disabled.tld
*2016-07-15T06:23:42Z*

https://reviewboard.mozilla.org/r/64182/#review61474

::: dom/media/MediaDecoderStateMachine.cpp:212
(Diff revision 1)
> -static TimeDuration sSuspendBackgroundVideoDelay;
> -
> +static TimeDuration
> +SuspendBackgroundVideoDelay()
> -static void
> -InitSuspendBackgroundPref()
>  {
> -  MOZ_ASSERT(NS_IsMainThread(), "Must be on main thread.");
> +  static TimeDuration sDelay = TimeDuration::FromMilliseconds(

Is it possible to remove static here? Can we only call MediaPrefs from the MainThread?

The reason is that I'd like to make it possible to change the value of the pref and have immediate effect, with out requiring a browser restart.

(This was uncovered in writing mochitests and trying to change the pref to different values for testing.)

---

## Comment 5 by suro001@gmail.com
*2016-07-15T06:50:53Z*

PrefAddVarCache() employed by MediaPrefs changes |mValue| on the main thread whenever the pref changes. However, reading it off the main thread is a data race without synchronization.

In fact, MediaPrefs is race-free only when you never change the prefs.

Btw, do you mean your test needs the pref change to take effect for the same MDSM instance or a new MDSM object?

---

## Comment 6 by suro001@gmail.com
*2016-07-19T06:46:20Z*

https://reviewboard.mozilla.org/r/64182/#review61474

> Is it possible to remove static here? Can we only call MediaPrefs from the MainThread?
> 
> The reason is that I'd like to make it possible to change the value of the pref and have immediate effect, with out requiring a browser restart.
> 
> (This was uncovered in writing mochitests and trying to change the pref to different values for testing.)

I make it a class member instead of a static so the pref change can take effect in the mochitest.

---

## Comment 7 by suro001@gmail.com
*2016-07-19T06:48:12Z*

https://reviewboard.mozilla.org/r/64182/#review62188

---

## Comment 8 by u480271@disabled.tld
*2016-07-20T01:18:22Z*

(In reply to JW Wang [:jwwang] from comment #5)
> Btw, do you mean your test needs the pref change to take effect for the same
> MDSM instance or a new MDSM object?

I originally meant take effect with the same MDSM instance, but I think I can work with the time out taking effect on new MDSMs.

---

## Comment 9 by suro001@gmail.com
*2016-07-20T02:09:26Z*

Per comment 5, there is no way for pref change to take effect off the main thread without incurring data race as far as current pref APIs are concerned. My last patch should be good enough to change the pref dynamically (in the beginning) for a mochitest. Can you review the patch for me? Thanks!

---

## Comment 10 by u480271@disabled.tld
*2016-07-20T06:18:13Z*

Comment on attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

https://reviewboard.mozilla.org/r/64182/#review62440

---

## Comment 11 by u480271@disabled.tld
*2016-07-20T07:15:31Z*

Comment on attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

https://reviewboard.mozilla.org/r/64182/#review62454

![Ship it!](https://qph.ec.quoracdn.net/main-qimg-0bf1d3de309a89d9ed70ae91f6271a7f)

---

## Comment 12 by suro001@gmail.com
*2016-07-20T07:39:24Z*

Just found out we have Preferences::AddAtomicUintVarCache() to register an atomic to be modified when the pref value changes. We can use this API to implement the requirement of comment 8.

---

## Comment 13 by suro001@gmail.com
*2016-07-20T07:42:41Z*

Comment on attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

https://reviewboard.mozilla.org/r/64182/#review62460

Hi Gerald,
Can you review the patch again? Thanks!

---

## Comment 14 by suro001@gmail.com
*2016-07-20T07:44:06Z*

Btw, I have some problems in resetting review flags in mozreview.

---

## Comment 15 by suro001@gmail.com
*2016-07-21T05:27:37Z*

Comment on attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/64182/diff/1-2/

---

## Comment 16 by mozbugz@squelart.com
*2016-07-21T05:40:24Z*

Comment on attachment 8770853
Bug 1286766 - make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache().

https://reviewboard.mozilla.org/r/64182/#review62782

---

## Comment 17 by suro001@gmail.com
*2016-07-21T05:44:44Z*

Thanks!

---

## Comment 18 by pulsebot@bmo.tld
*2016-07-21T06:00:16Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d4ec1b2cf832
make MediaPrefs::MDSMSuspendBackgroundVideoDelay() safe to read off main thread using Preferences::AddAtomicUintVarCache(). r=gerald,kamidphish

---

## Comment 19 by cbook@mozilla.com
*2016-07-21T14:31:38Z*

https://hg.mozilla.org/mozilla-central/rev/d4ec1b2cf832

---
