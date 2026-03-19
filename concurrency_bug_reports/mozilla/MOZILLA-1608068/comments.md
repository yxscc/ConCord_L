# Comments for MOZILLA-1608068

## Comment 0 by choller@mozilla.com
*2020-01-09T11:48:34Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 12fb5e522dd3.

Looks like another GC race.

### General information about TSan reports

#### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

#### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

#### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

#### Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in `mozglue/build/TsanOptions.cpp`. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by choller@mozilla.com
*2020-01-09T11:48:37Z*

Created attachment 9119711
Detailed Crash Information

---

## Comment 2 by jorendorff@mozilla.com
*2020-01-09T16:18:22Z*

Paul, please take a look and set a priority for this bug. Thanks.

---

## Comment 3 by pbone@mozilla.com
*2020-01-10T00:45:36Z*

It looks like the shape being manipulated is also being freed and the main thread races with background finalisation.  I'm more concerned that we're freeing an object that is in use (It isn't rooted, barrered or traced properly?) and that this could lead to a security exploit.

Decoder can you move this to the appropriate security group? I cannot.

---

## Comment 4 by jcoppeard@mozilla.com
*2020-01-13T15:22:51Z*

This is a race between the JSObject finalizer accessing the base shape of a dictionary-mode object (to get the slot span) and the base shape being changed from unowned to owned in Shape::makeOwnBaseShape.  The shape and base shape are not themselves being freed.

Looking at makeOwnBaseShape it seems like slotSpan_ won't be copied across to the new base shape.  Jan, do you know if that's right?

The slot span is used for memory accounting so it's not the end of the world if it's wrong.

---

## Comment 5 by jdemooij@mozilla.com
*2020-01-14T10:34:57Z*

(In reply to Jon Coppeard (:jonco) from comment #4)
> Looking at makeOwnBaseShape it seems like slotSpan_ won't be copied across to the new base shape.  Jan, do you know if that's right?

It's a bit obscure but I think that's because the BaseShape's slotSpan_ field is only used for BaseShapes for dictionary shapes. Dictionary objects have an owned BaseShape and makeOwnBaseShape starts with an unowned BaseShape so it's not a dictionary shape.

---

## Comment 6 by jcoppeard@mozilla.com
*2020-01-15T11:58:01Z*

(In reply to Jan de Mooij [:jandem] from comment #5)
The crash data suggests we're finalizing a dictionary mode object though so I don't understand what's going on here.

---

## Comment 7 by jcoppeard@mozilla.com
*2020-01-23T11:18:36Z*

Decoder, is there any way we can reproduce this?  I can't currently see how this can happen.

---

## Comment 8 by choller@mozilla.com
*2020-02-06T15:43:44Z*

I tried to find steps to reproduce, but failed so far.  All I can tell is that the race occurred in Mochitests, around `toolkit/components/extensions/test/mochitest/test_ext_webnavigation_incognito.html`. I ran Mochitests again with the suppression for this bug disabled and retriggered the chunk several times, no luck. Either the race is gone, it is suppressed by another (similar) rule or it is intermittent enough to not show up in 10 retriggers.

---

## Comment 9 by choller@mozilla.com
*2020-02-06T15:45:19Z*

Thinking about it, the chunking also heavily changed since I found that race and that very likely influences GC. Maybe it would make sense to combine gczeal with TSan on some Mochitests? We can also try fuzzing the JS shell with TSan soon, if this bug doesn't require some browser-only objects.

---

## Comment 10 by jcoppeard@mozilla.com
*2020-02-17T11:09:09Z*

*** Bug 1615655 has been marked as a duplicate of this bug. ***

---

## Comment 11 by choller@mozilla.com
*2020-03-12T19:52:56Z*

I'm adding a suppression here now to avoid further intermittent failures. But we should still try to reproduce this and find a proper solution.

---

## Comment 12 by choller@mozilla.com
*2020-03-12T19:53:39Z*

*** Bug 1617368 has been marked as a duplicate of this bug. ***

---

## Comment 13 by choller@mozilla.com
*2020-03-12T19:54:27Z*

Created attachment 9132986
Bug 1608068 - Add temporary TSan suppression for GC issue. r?jonco

---

## Comment 14 by aryx.bugmail@gmx-topmail.de
*2020-03-17T16:24:45Z*

https://hg.mozilla.org/integration/autoland/rev/96faa463ec39072269280e1e09e04dff7abbd227
https://hg.mozilla.org/mozilla-central/rev/96faa463ec39

---

## Comment 15 by sdetar@mozilla.com
*2020-04-08T19:48:31Z*

decoder, are you still working on this bug?

---

## Comment 16 by sphink@gmail.com
*2020-04-29T16:41:09Z*

Just wondering: is it possible to capture TSAN bugs in rr? I don't know if you have any automation around generating such traces for these bugs, but it could be very helpful here.

---

## Comment 17 by jcoppeard@mozilla.com
*2020-05-01T09:34:06Z*

(In reply to Jon Coppeard (:jonco) from comment #6)
My previous comments about dictionary mode objects are wrong.  I thought this was accessing the base shape in NativeObject::slotSpan because it was taking the if branch for dictionary mode object.  I just worked out that other branch accesses the base shape too, via Shape::slotSpan() / Shape::getObjectClass().

---

## Comment 18 by choller@mozilla.com
*2020-05-01T09:42:12Z*

(In reply to Steve Fink [:sfink] [:s:] from comment #16)
> Just wondering: is it possible to capture TSAN bugs in rr? I don't know if you have any automation around generating such traces for these bugs, but it could be very helpful here.

To be honest: I don't know. I have never tried it, but rr limits all code execution to a single core, so it might at least need a specific scheduling to reproduce under rr at all. We could try for this bug, but the problem is that we never managed to reproduce this at all by running the tests ourselves.

I was hoping that JS shell fuzzing with TSan might find us a reproducible test for this, but I'm hitting issues with shell-only races that need fixing first before we can go down that way.

---

## Comment 19 by jcoppeard@mozilla.com
*2020-05-01T10:41:46Z*

Created attachment 9144976
Bug 1608068 - Get the class pointer from the ObjectGroup in NativeObject::slotSpan r?jandem


This changes NativeObject::slotSpan() to get the class from the object group rather than getting it from the base shape to avoid this race. It's a bit annoying to have to do this (and not at all obvious).  What do you think?

---

## Comment 20 by sphink@gmail.com
*2020-05-01T15:10:24Z*

(In reply to Christian Holler (:decoder) from comment #18)
> (In reply to Steve Fink [:sfink] [:s:] from comment #16)
> > Just wondering: is it possible to capture TSAN bugs in rr? I don't know if you have any automation around generating such traces for these bugs, but it could be very helpful here.
> 
> To be honest: I don't know. I have never tried it, but rr limits all code execution to a single core, so it might at least need a specific scheduling to reproduce under rr at all. We could try for this bug, but the problem is that we never managed to reproduce this at all by running the tests ourselves.

While this is true in practice (anything run under rr runs on a single core), `--chaos` (aka `-h`) will report multiple cores as being present and will schedule multiple threads time-sliced on that core. Well, `--chaos` also tries to make tricky scheduling decisions to flush out bugs; the minimal change you need is `--num-cores=N`. Mostly, this should be identical to running on multiple cores except it's slower. That's not entirely true, since rr assumes that the program is race-free to begin with, but I'm hoping that TSAN would handle that part.

> I was hoping that JS shell fuzzing with TSan might find us a reproducible test for this, but I'm hitting issues with shell-only races that need fixing first before we can go down that way.

Yeah, that's still a problem. If this isn't easily reproducible under TSAN, it seems unlikely that it'll be easy to reproduce under TSAN under rr.

---

## Comment 21 by jcoppeard@mozilla.com
*2020-05-04T16:42:47Z*

This isn't a sec-high.  The worst that can happen is that the malloc memory count gets out of sync.

---

## Comment 22 by aryx.bugmail@gmx-topmail.de
*2020-05-04T20:59:20Z*

https://hg.mozilla.org/integration/autoland/rev/8bce3fa59864c8ad3bcf61c2b83f8760baa49e54
https://hg.mozilla.org/mozilla-central/rev/8bce3fa59864

---

## Comment 23 by release-mgmt-account-bot@mozilla.tld
*2020-05-07T12:00:41Z*

The patch landed in nightly and beta is affected.
:decoder, is this bug important enough to require an uplift?
If not please set `status_beta` to `wontfix`.


For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---

## Comment 24 by jcoppeard@mozilla.com
*2020-05-11T07:57:12Z*

The race happens when doing memory accounting.  Absent any evidence that this is causing problems I'd say let this one ride the trains.

---

## Comment 25 by a.beingessner@gmail.com
*2020-10-29T11:42:36Z*

Created attachment 9184488
Bug 1608068 - Remove supression for seemingly fixed issue. r?decoder

---

## Comment 26 by a.beingessner@gmail.com
*2020-11-03T03:37:16Z*

Re-pushing, as it was paired with the patch for https://bugzilla.mozilla.org/show_bug.cgi?id=1601632 which got backed out. This one might still be fine though.

---

## Comment 27 by aryx.bugmail@gmx-topmail.de
*2020-11-03T10:01:40Z*

Remove supression for seemingly fixed issue. r=decoder
https://hg.mozilla.org/integration/autoland/rev/8e58925909cccd52a321809d5094d96e7979ed0e
https://hg.mozilla.org/mozilla-central/rev/8e58925909cc

---
