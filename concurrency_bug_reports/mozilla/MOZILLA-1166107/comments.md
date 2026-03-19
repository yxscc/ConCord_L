# Comments for MOZILLA-1166107

## Comment 0 by karlt@mozbugz.karlt.net
*2015-05-18T23:56:13Z*

https://crash-stats.mozilla.com/report/index/930399a3-9302-499f-a7b6-deb492150517#allthreads

SharedDecoderManager::SetIdle() is holding its monitor while calling Flush().
http://hg.mozilla.org/releases/mozilla-aurora/annotate/b03c5f1a77a1/dom/media/fmp4/SharedDecoderManager.cpp#l173

WMFMediaDataDecoder::Flush() waits to run a task on the same queue as
DrainComplete() runs.

SharedDecoderManager::DrainComplete() is waiting for the monitor held by
SharedDecoderManager::SetIdle().
http://hg.mozilla.org/releases/mozilla-aurora/annotate/b03c5f1a77a1/dom/media/fmp4/SharedDecoderManager.cpp#l196

Holding the lock during Flush() is a regression from
http://hg.mozilla.org/releases/mozilla-aurora/rev/380b0a052ef0

I suspect there was an incomplete external Drain before SetIdle() set
mWaitForInternalDrain.  The wait for the internal drain has picked up the
DrainComplete() from the external Drain and the DrainComplete() from the
internal Drain runs after the Wait() acquires the monitor again.

---

## Comment 1 by karlt@mozbugz.karlt.net
*2015-05-18T23:57:21Z*

[Tracking Requested - why for this release]:
Recently introduced cause of video playback failure and shutdown hang.

---

## Comment 2 by inkpixelspaper@gmail.com
*2015-05-19T16:38:59Z*

Enabled tracking for 40 and 41 — because what Karl said. :)

---

## Comment 3 by karlt@mozbugz.karlt.net
*2015-05-22T02:48:37Z*

Created attachment 8609159
release internal drain monitor before calling Flush()

The DrainComplete() caught with mWaitForInternalDrain still won't necessarily
be from the internal Drain(), but all we need is that one DrainComplete() is
caught for the internal Drain() because one more will be generated if there is
a Drain() in progress.

What protecting mWaitForInternalDrain access with the monitor provides here is
that the compiler won't use its address for storage of other data meaningless
in the context of mWaitForInternalDrain and so, for example, two
DrainComplete() calls won't unintentionally think that they are both for one
internal drain.
And TSan warnings.

---

## Comment 4 by karlt@mozbugz.karlt.net
*2015-05-22T02:49:42Z*

Created attachment 8609160
documentation of mWaitForInternalDrain thread access

---

## Comment 5 by mozbugz@squelart.com
*2015-05-22T02:54:43Z*

Comment on attachment 8609159
release internal drain monitor before calling Flush()

Review of attachment 8609159:
-----------------------------------------------------------------

r+.
Optional: Fix typo if easy enough (not your typo, but we might as well correct it while we're nearby).

::: dom/media/platforms/SharedDecoderManager.cpp
@@ +169,1 @@
>        // We don't want to hold the lock while calling Drain() has some

"has" -> "as"

---

## Comment 6 by blakewu0205@gmail.com
*2015-05-22T03:45:49Z*

Comment on attachment 8609159
release internal drain monitor before calling Flush()

Review of attachment 8609159:
-----------------------------------------------------------------

::: dom/media/platforms/SharedDecoderManager.cpp
@@ +173,2 @@
>      if (NS_SUCCEEDED(rv)) {
> +      MonitorAutoLock mon(mMonitor);

Is it possible that this monitor might make DrainComplete() unable to acquire the lock and cause a dead lock in next while below?

---

## Comment 7 by jya-moz@avenard.org
*2015-05-22T04:20:14Z*

Comment on attachment 8609159
release internal drain monitor before calling Flush()

Review of attachment 8609159:
-----------------------------------------------------------------

::: dom/media/platforms/SharedDecoderManager.cpp
@@ +173,2 @@
>      if (NS_SUCCEEDED(rv)) {
> +      MonitorAutoLock mon(mMonitor);

wait() releases the lock

---

## Comment 8 by blakewu0205@gmail.com
*2015-05-22T04:45:58Z*

(In reply to Jean-Yves Avenard [:jya] from comment #7)
> Comment on attachment 8609159
> release internal drain monitor before calling Flush()
> 
> Review of attachment 8609159:
> -----------------------------------------------------------------
> 
> ::: dom/media/platforms/SharedDecoderManager.cpp
> @@ +173,2 @@
> >      if (NS_SUCCEEDED(rv)) {
> > +      MonitorAutoLock mon(mMonitor);
> 
> wait() releases the lock
Oh,my bad! I read it carelessly...XD

---

## Comment 9 by pulsebot@bmo.tld
*2015-05-24T21:09:38Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/8da84460924f
https://hg.mozilla.org/integration/mozilla-inbound/rev/afb28a3157b3

---

## Comment 10 by pulsebot@bmo.tld
*2015-05-25T05:17:35Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/9d1051881bfb
https://hg.mozilla.org/integration/mozilla-inbound/rev/334877fc5309

---

## Comment 11 by philringnalda@gmail.com
*2015-05-26T02:14:48Z*

https://hg.mozilla.org/mozilla-central/rev/8da84460924f
https://hg.mozilla.org/mozilla-central/rev/9d1051881bfb
https://hg.mozilla.org/mozilla-central/rev/334877fc5309

---

## Comment 12 by karlt@mozbugz.karlt.net
*2015-05-28T01:29:26Z*

Created attachment 8611598
40 branch patch

Approval Request Comment
[Feature/regressing bug #]: bug 1161443
[User impact if declined]: video playback failure and shutdown hang
[Describe test coverage new/current, TreeHerder]:
no new tests; this is a potential cause of intermittent failure in existing tests.
[Risks and why]: low risk because the deviation from existing code is very small.
[String/UUID change made/needed]: none

---

## Comment 13 by sledru@mozilla.com
*2015-05-28T12:55:33Z*

Comment on attachment 8611598
40 branch patch

Shutdown hangs are a pain. Taking it.

---

## Comment 14 by ryanvm@gmail.com
*2015-05-28T16:22:29Z*

applying 1166107-8611598
failed to synchronize metadata for "dom/media/fmp4/SharedDecoderManager.cpp"

---

## Comment 15 by karlt@mozbugz.karlt.net
*2015-05-28T22:39:54Z*

Created attachment 8612591
40 branch patch (with adjustments in the diff comment)

In reply to Ryan VanderMeulen [:RyanVM UTC-4] from comment #14)
> applying 1166107-8611598
> failed to synchronize metadata for "dom/media/fmp4/SharedDecoderManager.cpp"

Thanks.
I guess something was being fussy about the arguments listed against diff.

---

## Comment 16 by ryanvm@gmail.com
*2015-05-29T14:48:52Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/ed87acf8cc92

---
