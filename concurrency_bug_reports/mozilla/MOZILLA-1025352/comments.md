# Comments for MOZILLA-1025352

## Comment 0 by drno@ohlmeier.org
*2014-06-13T23:29:44Z*

Tests can currently pass the checkMediaTracks verification, but still later get terminated by the addStreamTimeout.

---

## Comment 1 by drno@ohlmeier.org
*2014-06-13T23:46:09Z*

Created attachment 8440187
bug_1025352_fix_checkMediaTracks_race_condition.patch

Rather then trying to prevent the race condition this patch should make the ok() test in the timeout function succeed in case the media tracks got verified before the timeout handler got setup.

---

## Comment 2 by gmealer@mozilla.com
*2014-06-14T01:01:16Z*

In the original code,

var addStreamTimeout = null;

    function _checkMediaTracks(constraintsRemote, onSuccess) {

      if (self.addStreamTimeout !== null) {
        clearTimeout(self.addStreamTimeout);

But where the timeout is set...

 addStreamTimeout = setTimeout(function () {
        ok(false, self + " checkMediaTracks() timed out waiting for onaddstream event to fire");

...which modified the var addStreamTimeout at the top.

Isn't the problem that we're checking self.addStreamTimeout instead of the var addStreamTimeout you declared? 

My guess is that the check passes (because undefined !== null) but then we proceed to clearTimeout(undefined) because it's still using self.

I suspect we might just need to remove the self. from those two usages in _checkMediaTracks().

---

## Comment 3 by drno@ohlmeier.org
*2014-06-16T19:43:12Z*

(In reply to Geo Mealer [:geo] from comment #2)
> Isn't the problem that we're checking self.addStreamTimeout instead of the
> var addStreamTimeout you declared? 
> 
> My guess is that the check passes (because undefined !== null) but then we
> proceed to clearTimeout(undefined) because it's still using self.
> 
> I suspect we might just need to remove the self. from those two usages in
> _checkMediaTracks().

You are absolutely right. Thanks for catching that!

New patch coming...

---

## Comment 4 by drno@ohlmeier.org
*2014-06-16T19:44:36Z*

Created attachment 8440878
bug_1025352_fix_checkMediaTracks_race_condition.patch

This patch fixes a couple of issues around the checkMediaTracks timeout.

---

## Comment 5 by gmealer@mozilla.com
*2014-06-16T20:03:26Z*

Comment on attachment 8440878
bug_1025352_fix_checkMediaTracks_race_condition.patch

Review of attachment 8440878:
-----------------------------------------------------------------

Looks fine. The logic around onAddStreamFired is starting to get a little complex, though, and you have a lot commented with a "TODO: Remove..." making me wonder how much we want to lean on the flag.

r+, but something we might want to think about refactoring a bit.

---

## Comment 6 by ryanvm@gmail.com
*2014-06-17T02:47:34Z*

Can you please run this through Try and post a link to the results? Thanks :)

---

## Comment 7 by drno@ohlmeier.org
*2014-06-17T03:55:10Z*

Created attachment 8441126
bug_1025352_fix_checkMediaTracks_race_condition.patch

Updated against latest m-c.
Carrying forward r+=geo

I thought this is low risk enough to have only try it locally, but it looks like I'm getting too lazy ;-)
Try run: https://tbpl.mozilla.org/?tree=Try&rev=022ead66723d

---

## Comment 8 by drno@ohlmeier.org
*2014-06-18T02:12:35Z*

I don't see any new problems in the test run :-)

---

## Comment 9 by cbook@mozilla.com
*2014-06-18T07:17:58Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/3be598cf0653

---

## Comment 10 by cbook@mozilla.com
*2014-06-18T12:25:45Z*

https://hg.mozilla.org/mozilla-central/rev/3be598cf0653

---
