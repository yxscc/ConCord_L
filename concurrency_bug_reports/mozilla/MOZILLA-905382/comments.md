# Comments for MOZILLA-905382

## Comment 0 by bent.mozilla@gmail.com
*2013-08-14T21:14:38Z*

xpc::StringToJsval uses some static variables. When used from multiple threads this causes problems.

Here's the stack:


xul.dll!StringBufferToJSVal - xpcpublic.h:214
xul.dll!ReadableToJSVal - xpcstring.cpp:71
xul.dll!NonVoidStringToJsval - xpcquickstubs.cpp:791
xul.dll!NonVoidStringToJsval - xpcpublic.h:291
xul.dll!get_responseText - xmlhttprequestbinding.cpp:2492
xul.dll!genericGetter - xmlhttprequestbinding.cpp:2769
mozjs.dll!CallJSNative - jscntxtinlines.h:218
mozjs.dll!Invoke - interpreter.cpp:489
mozjs.dll!Invoke - interpreter.cpp:539
mozjs.dll!InvokeGetterOrSetter - interpreter.cpp:610
mozjs.dll!get - shape-inl.h:256
mozjs.dll!NativeGetInline<1> - jsobj.cpp:4029
mozjs.dll!GetPropertyHelperInline<1> - jsobj.cpp:4200
mozjs.dll!GetPropertyHelper - jsobj.cpp:4209
mozjs.dll!GetPropertyOperation - interpreter.cpp:292
mozjs.dll!Interpret - interpreter.cpp:2323
mozjs.dll!RunScript - interpreter.cpp:446
mozjs.dll!ExecuteKernel - interpreter.cpp:630
mozjs.dll!Execute - interpreter.cpp:667
mozjs.dll!Evaluate - jsapi.cpp:5156
xul.dll!WorkerRun - scriptloader.cpp:660
xul.dll!Run - workerprivate.cpp:1705
xul.dll!RunSyncLoop - workerprivate.cpp:3612
xul.dll!LoadAllScripts - scriptloader.cpp:717
xul.dll!Load - scriptloader.cpp:945
xul.dll!ImportScripts - workerscope.cpp:419
mozjs.dll!CallJSNative - jscntxtinlines.h:218
mozjs.dll!Invoke - interpreter.cpp:489
mozjs.dll!Interpret - interpreter.cpp:2484
mozjs.dll!RunScript - interpreter.cpp:446
mozjs.dll!ExecuteKernel - interpreter.cpp:630
mozjs.dll!Execute - interpreter.cpp:667
mozjs.dll!Evaluate - jsapi.cpp:5156

Marking s-s until we know otherwise.

---

## Comment 1 by bzbarsky@mit.edu
*2013-08-21T05:58:16Z*

Yeah, this is bad.

Is there a convenient per-thread data structure we could stick this cache in or something?

---

## Comment 2 by smaug@mozilla.com
*2013-08-21T12:24:27Z*

I asked about that in #jsapi last week and apparently there isn't anything free
in JSRuntime or Zone or such, but such could be added.

---

## Comment 3 by bzbarsky@mit.edu
*2013-08-21T14:01:13Z*

Something on a Zone would be ideal, actually.  Right now StringBufferToJSVal has to check that the cached-string zone matches the context zone, but if I could just get the cached buffer of the zone directly that would rock.  That would still make it easy to clear the cache when strings are finalized, because I should be able to get to the Zone from the finalizer...

---

## Comment 4 by mail@lukewagner.name
*2013-08-21T15:29:35Z*

Seems fine to add a jsfriendapi.h js::(Get|Set)ZoneUserData for now.  If more cases like this come up, we'd probably want to be able to hang a general xpc::ZonePrivate struct off of the JS Zone (w/ hooks to create/destroy), but that seems like overkill atm.

---

## Comment 5 by bholley@mozilla.com
*2013-08-21T15:43:22Z*

(In reply to Luke Wagner [:luke] from comment #4)
> Seems fine to add a jsfriendapi.h js::(Get|Set)ZoneUserData for now.  If
> more cases like this come up, we'd probably want to be able to hang a
> general xpc::ZonePrivate struct off of the JS Zone (w/ hooks to
> create/destroy), but that seems like overkill atm.

If this is going to be used on multiple threads, I really don't want to get xpconnect involved.

---

## Comment 6 by continuation@gmail.com
*2013-08-21T16:11:22Z*

Zones can't migrate between runtimes, so presumably the ZoneUserData would be used for per-thread caching, so it should be okay for XPConnect to be involved.

Setting to high because it is probably difficult to exploit, but feel free to raise to critical if you want.

---

## Comment 7 by bholley@mozilla.com
*2013-08-21T16:36:37Z*

(In reply to Andrew McCreight [:mccr8] from comment #6)
> Zones can't migrate between runtimes, so presumably the ZoneUserData would
> be used for per-thread caching, so it should be okay for XPConnect to be
> involved.

Yes, I was talking about luke's suggestion for storing this information in a generalized xpc::ZonePrivate.

---

## Comment 8 by mail@lukewagner.name
*2013-08-21T16:58:42Z*

(In reply to Bobby Holley (:bholley) from comment #7)
> Yes, I was talking about luke's suggestion for storing this information in a
> generalized xpc::ZonePrivate.

... which would also hang off the zone (via a pointer in the Zone) and be only used on the JSRuntime's owner thread (so, off the Gecko main thread for workers).  Maybe your point is just that xpc:: is the wrong namespace ;)

---

## Comment 9 by bholley@mozilla.com
*2013-08-21T17:02:37Z*

(In reply to Luke Wagner [:luke] from comment #8)
> ... which would also hang off the zone (via a pointer in the Zone) and be
> only used on the JSRuntime's owner thread (so, off the Gecko main thread for
> workers).  Maybe your point is just that xpc:: is the wrong namespace ;)

Precisely. If it's general information, it should go in namespace js. If the values are embedder-dependent, we should have different machinery in xpc and mozilla::dom::workers.

---

## Comment 10 by bzbarsky@mit.edu
*2013-08-21T17:50:40Z*

I think having a mozilla::dom::ZoneUserData would be fine.  ;)

---

## Comment 11 by bholley@mozilla.com
*2013-08-21T17:53:32Z*

(In reply to Boris Zbarsky [:bz] from comment #10)
> I think having a mozilla::dom::ZoneUserData would be fine.  ;)

Yeah, that works too.

---

## Comment 12 by continuation@gmail.com
*2013-08-21T18:22:44Z*

If XPConnect is intended to be mainthread-only, maybe it makes sense to move all of these string functions into some other namespace.

---

## Comment 13 by bholley@mozilla.com
*2013-08-21T18:41:38Z*

(In reply to Andrew McCreight [:mccr8] from comment #12)
> If XPConnect is intended to be mainthread-only, maybe it makes sense to move
> all of these string functions into some other namespace.

Agreed. I have a heart attack every time I see "xpc" in dom/workers.

---

## Comment 14 by continuation@gmail.com
*2013-08-26T19:57:58Z*

This looks easy enough, I'll prototype a JS API and run it past Luke or Bill.

---

## Comment 15 by continuation@gmail.com
*2013-09-25T16:41:36Z*

I noticed another problem while working on this.  If, at the start of a GC, we have an otherwise unreachable string in the cache, and during marking we hand it out, we can end up with a dead pointer in a live object, which can lead to a use-after-free.  The case where we allocate a string is safe, because we will never throw out a string allocated during the GC. 

The code currently deals with an equivalent problem during sweeping by calling ClearCache() during sweeping, so I can just fix this by moving ClearCache() to the start of GC rather than the start of sweeping.

---

## Comment 16 by continuation@gmail.com
*2013-09-25T21:10:51Z*

Created attachment 810132
Implement per-zone string conversion cache

---

## Comment 17 by continuation@gmail.com
*2013-09-25T21:25:14Z*

https://tbpl.mozilla.org/?tree=Try&rev=cb05162e7e52

---

## Comment 18 by continuation@gmail.com
*2013-09-26T23:22:40Z*

Created attachment 810847
Implement per-zone string conversion cache, WIP

For some reason, after running mochitest browser Chrome for about 10 minutes, it pretty consistently ends up pulling a dead JSString out of the cache.

---

## Comment 19 by continuation@gmail.com
*2013-09-26T23:23:07Z*

Created attachment 810848
(debugging) un-inline the cache method

---

## Comment 20 by continuation@gmail.com
*2013-09-26T23:23:30Z*

Created attachment 810850
(debugging) add some additional assertions, poison on zone delete

---

## Comment 21 by continuation@gmail.com
*2013-10-03T01:47:14Z*

Thanks to Bill for spending a bunch of time helping me figure out why browser-chrome was hitting a use-after-free after ten minutes.  If the browser starts a GC, then puts something in the cache, then gets a reset GC, then the cache purging callback isn't triggered, and the string doesn't end up marked, so the GC will collect it, then it can get handed out again.  So, just a bug in my patch, not an existing GC problem.

---

## Comment 22 by continuation@gmail.com
*2013-10-14T17:46:59Z*

This whole thing is turning into kind of a mess.  I wonder how bad it would be to just disable this cache for workers, for backporting.

---

## Comment 23 by smaug@mozilla.com
*2013-10-14T18:55:39Z*

Having the cache just for main thread sounds ok to me.

---

## Comment 24 by bent.mozilla@gmail.com
*2013-10-14T18:59:31Z*

Why would that be ok? We're trying to push more things on workers, and that will be much harder if they are fundamentally slower...

---

## Comment 25 by continuation@gmail.com
*2013-10-14T19:58:21Z*

Sure, for trunk (and whatever is the equivalent of b2g trunk) I'm going to fix it for real, with per-zone caching.  I guess none of the patches are particularly complex, so they shouldn't be very high risk, there's just a lot of them.  I'm concerned the most about bug 924706, which reworks how an infrequent GC is done.

---

## Comment 26 by continuation@gmail.com
*2013-10-17T22:04:18Z*

Bug 928066 looks like it is hitting this reproducibly, on B2G, with Ringmark.

---

## Comment 27 by bent.mozilla@gmail.com
*2013-10-21T11:22:47Z*

Bug 924525 might be another case.

---

## Comment 28 by continuation@gmail.com
*2013-10-21T17:17:09Z*

Created attachment 819836
only use the string cache on the main thread, untested

---

## Comment 29 by continuation@gmail.com
*2013-10-21T17:56:42Z*

Created attachment 819854
only use the string cache on the main thread, at least semi-works

---

## Comment 30 by florian@mozilla.com
*2013-10-21T20:07:06Z*

Comment on attachment 819854
only use the string cache on the main thread, at least semi-works

I can confirm that applying this patch fixes bug 924525.

---

## Comment 31 by continuation@gmail.com
*2013-10-21T20:52:59Z*

https://tbpl.mozilla.org/?tree=Try&rev=c1707b9d46fa

---

## Comment 32 by bzbarsky@mit.edu
*2013-10-21T21:52:39Z*

Have you tested the performance impact of this NS_IsMainThread() call on the hot path here?

---

## Comment 33 by continuation@gmail.com
*2013-10-21T22:05:08Z*

No.  Do you have a suggestion for a microbenchmark that could test that?

For the bindings case, it looks like we codegen a version of eg get_responseText for workers and for non-workers, so we could add a template argument IsWorker or whatever and avoid any dynamic overhead.  I'm not sure if that's possible in the 10 or so places that call this method outside of bindings generated code, or if those places are more or less perf sensitive.

---

## Comment 34 by bent.mozilla@gmail.com
*2013-10-22T00:39:42Z*

We could just change the codegen to call a different function for worker string args.

---

## Comment 35 by bzbarsky@mit.edu
*2013-10-22T01:24:17Z*

> No.  Do you have a suggestion for a microbenchmark that could test that?

Sure.  getAttribute is a good testcase, when the attribute has a value.  Worth testing what the numbers look like without the patch, with the NS_IsMainThread() call, and with that call replaced by "false" just to see a baseline...

> We could just change the codegen to call a different function for worker string args.

No, because some bindings (e.g. EventTarget) are the same on workers and non-workers, and long term they all will be, no?

---

## Comment 36 by bent.mozilla@gmail.com
*2013-10-22T07:34:47Z*

(In reply to On vacation Oct 12 - Oct 27 from comment #35)
> No, because some bindings (e.g. EventTarget) are the same on workers and
> non-workers, and long term they all will be, no?

Actually, I wasn't sure about that. I mean, we could have two bindings that are generated that have the same methods in most cases, but not in all, right?

---

## Comment 37 by khuey@kylehuey.com
*2013-10-22T07:38:13Z*

We don't have plans to ever converge the bindings for XHR, though I suppose we could if we needed to by introducing some sort of interface class abstraction.

---

## Comment 38 by bzbarsky@mit.edu
*2013-10-22T16:13:50Z*

We can generate two separate EventTarget bindings, but we don't particularly want to.

In any case, I assume the main-thread-check bit is just for branches; I guess we could munge the codegen a bit for branches if we have to...

---

## Comment 39 by continuation@gmail.com
*2013-10-24T23:57:04Z*

I tried out a microbenchmark I found http://jsperf.com/demo-of-microbenchmark-silliness that happens to be by Boris (top search result on Google for "getAttribute microbenchmark"!).  The results are not great.

In a regular opt build, I get about 22.3 million ops/sec.  With the main thread checks, I get about 17.6 million ops/sec, so something like 20% slower.  With the cache disabled entirely, I get about 14 million ops/sec.  I'll try some tests with per-zone caching.

---

## Comment 40 by continuation@gmail.com
*2013-10-25T01:11:48Z*

With the zone cache patch, I'm seeing 20.5 million ops/sec.  On the fast path, there's an additional function call, JS_GetZoneUserData, and the additional indirection of reading data out of a struct.  I could maybe reduce the former by moving the zone data into the shadow zone, and inline JS_GetZoneUserData.

---

## Comment 41 by continuation@gmail.com
*2013-10-25T03:05:14Z*

Well, with further testing, the zone cache is about the same speed with my patch as the existing code, maybe a few % slower.  Inlining the zone data access seems to close the gap.

I tried caching the zone of the string, but that didn't seem to make it any faster.  Just zone caching might avoid crashes we're seeing, but of course it won't help the raciness.

---

## Comment 42 by continuation@gmail.com
*2013-10-28T21:36:39Z*

Boris, I assume the performance regressions in comment 39 for the patch with explicit main thread checks are unacceptable and I should pursue an alternate approach?

---

## Comment 43 by continuation@gmail.com
*2013-10-29T17:13:30Z*

Created attachment 824103
Implement per-zone string conversion cache

I only just now noticed the part in comment 3 where we don't need to check that the string is from the right zone because we're pulling from a per-zone cache. Oops.  With this version of the patch, we get about the same performance on the getAttribute microbenchmark as without.  I tried inlining JS_GetZoneUserData but that didn't seem to improve performance with this version.  I'll attach that patch for posterity.

I'm also working on a patch to disable the cache on workers without using NS_IsMainThread, by passing around a boolean that indicates if we're on workers or not. I'll see what kind of effect that has on performance on the main thread.  As part of that, I'm planning to figure out in which version we started using this cache on workers, in the perhaps naive hope that we've only done it recently (eg not in b2g18).  The initial landing of the string cache is bug 773520, Firefox 18.  If b2g18 isn't affected by this problem, then I'm tempted to just use this version of the patch on branches.  Bill said he's not too worried about regressions from his GC patch.

Anyways, the regression from NS_IsMainThread is pretty bad, almost as bad as just disabling the cache, so I think we don't want to do that.

---

## Comment 44 by continuation@gmail.com
*2013-10-29T17:18:46Z*

Created attachment 824105
Inline {Get,Set}ZoneUserData, doesn't really seem to help

---

## Comment 45 by continuation@gmail.com
*2013-10-30T01:22:40Z*

Created attachment 824390
alternate patch, pass in a boolean everywhere to indicate if you use the cache or not, WIP

---

## Comment 46 by bzbarsky@mit.edu
*2013-10-30T03:14:57Z*

Comment on attachment 824390
alternate patch, pass in a boolean everywhere to indicate if you use the cache or not, WIP

You could probably just define a 3-arg version that calls the 4-arg version with "true" and avoid most of the changes here, now that you've found all the bindings bits that use the function, right?

>+                # I'm not sure what these are, but they don't seem to be workerAndNotWorker.

They're descriptor providers as opposed to descriptors.  Think dictionary codegen (for a worker or not).  You want this to useCache = false, I believe.

---

## Comment 47 by continuation@gmail.com
*2013-10-31T17:21:43Z*

Created attachment 825381
provider files

Here's a list of files where we hit the provider case.  I'll set them to not use the cache, as bz suggested.  Hopefully nothing too critical in there.  No elements.

---

## Comment 48 by bzbarsky@mit.edu
*2013-10-31T17:24:14Z*

Yeah, those are all dictionaries containing strings, basically.

---

## Comment 49 by continuation@gmail.com
*2013-11-01T01:14:31Z*

Created attachment 825650
alternate patch, pass in a boolean everywhere to indicate if you use the cache or not, WIP

Cleaned up a bit, including changes from bug 932505.

---

## Comment 50 by continuation@gmail.com
*2013-11-04T17:59:02Z*

Created attachment 826838
third way: per-zone cache, read barrier cache hits

Here's another approach.  The goal is to have a version we are okay with on all branches.  It uses per-zone caching, but does not require modifications to the GC.  I still need to check the performance, but it is at least stable enough to run 40 minutes of Mochitests.

Instead of clearing the caches at the beginning of a GC, this version uses a two-pronged approach:

1) First, if we read from the cache during the GC, we mark the string black.  This handles the problem where a string is present only in the cache at the start of a GC, and we pull the string out during marking.  This is hopefully inexpensive in the common case, when we're not actively GCing. (This case is not currently handled by the cache.)

2) Second, at the start of sweeping, we clear the caches.  This is done currently, and handles the case where something is only present in the cache prior to sweeping, and it would get handed out during sweeping, when it becomes garbage.  Because we now cache per-zone, and sweeping is done in groups that don't include all zones, I had to add a new callback that clears the cache of a single zone.  We invoke that callback when we're sweeping the zone.

---

## Comment 51 by continuation@gmail.com
*2013-11-04T23:23:02Z*

Created attachment 827057
part 1: implement a read barrier for GC things

---

## Comment 52 by continuation@gmail.com
*2013-11-04T23:23:42Z*

Created attachment 827058
part 2: implement a per-zone string cache

---

## Comment 53 by continuation@gmail.com
*2013-11-04T23:25:06Z*

Linux64 debug run was green: https://tbpl.mozilla.org/?tree=Try&rev=d66269c58900

Performance was about the same as the other implementation of per-zone string caching, which is 0-10% slower than the current implementation.

---

## Comment 54 by continuation@gmail.com
*2013-11-05T18:19:41Z*

Full try run was green: https://tbpl.mozilla.org/?tree=Try&rev=dcfdb01479f3
...modulo some Win-debug build bustage that is fixed by bug 934990: https://tbpl.mozilla.org/?tree=Try&rev=9094f41d50c6

---

## Comment 55 by continuation@gmail.com
*2013-11-05T18:21:36Z*

Comment on attachment 827057
part 1: implement a read barrier for GC things

This is basically a hacked up version of ExposeGCThingToActiveJS, because we don't care about grayness for strings, and we're mostly concerned about whether something is alive at all.  Hopefully the GGC parts make sense.

---

## Comment 56 by jcoppeard@mozilla.com
*2013-11-05T19:05:02Z*

Comment on attachment 827057
part 1: implement a read barrier for GC things

Review of attachment 827057:
-----------------------------------------------------------------

Looks good.

---

## Comment 57 by bzbarsky@mit.edu
*2013-11-06T04:21:55Z*

Comment on attachment 827058
part 2: implement a per-zone string cache

r=me.  Thank you!

---

## Comment 58 by continuation@gmail.com
*2013-11-06T17:09:25Z*

Comment on attachment 827058
part 2: implement a per-zone string cache

(this approval request is for both patches)

[Security approval request comment]
How easily could an exploit be constructed based on the patch? There are two problems here. One, the race condition, can probably be found by anybody with TSAN, so I don't think that's an issue in terms of discoverability from the patch.  The other, the GC thing, isn't entirely obvious, but it is clear some GC stuff is being changed, which is a red flag.  It depends on GC timing, so I'm not sure how easy it would be to actually make an exploit.  Jesse hasn't fuzzed up a test case for this, with the additional GC control we have, which seems like a reasonably good sign for how hard it is to write an exploit.

Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem? No.

Which older supported branches are affected by this flaw? Everything.

If not all supported branches, which bug introduced the flaw?

Do you have backports for the affected branches? If not, how different, hard to create, and risky will they be?  b2g18 will require some extra work, because it doesn't have bug 834877. But generally the code is fairly similar.

How likely is this patch to cause regressions; how much testing does it need?  This patch is a little tricky, but it is also code that is run a lot, so any regressions will hopefully be caught quickly.

---

## Comment 59 by albill@gmail.com
*2013-11-06T19:07:09Z*

Comment on attachment 827058
part 2: implement a per-zone string cache

sec-approval+.

Let's make Aurora, Beta, and ESR24 patches for this once it is in.

---

## Comment 60 by continuation@gmail.com
*2013-11-06T19:16:48Z*

remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/68d750662e15
remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/a88805b4afb5

---

## Comment 61 by kwierso@gmail.com
*2013-11-07T02:16:09Z*

https://hg.mozilla.org/mozilla-central/rev/68d750662e15
https://hg.mozilla.org/mozilla-central/rev/a88805b4afb5

---

## Comment 62 by lukasblakk+bugs@gmail.com
*2013-11-11T23:05:36Z*

Can we get patches for uplift here (or noms on the existing patch if it applies?)

---

## Comment 63 by continuation@gmail.com
*2013-11-20T14:18:43Z*

I started putting together backports, but I realized the fix here isn't quite right yet: in between when marking stops and an individual zone is swept, we can end up pulling dying objects out of the cache.  I'll try to think of how to fix this.

---

## Comment 64 by lukasblakk+bugs@gmail.com
*2013-11-23T03:48:46Z*

(In reply to Andrew McCreight [:mccr8] from comment #63)
> I started putting together backports, but I realized the fix here isn't
> quite right yet: in between when marking stops and an individual zone is
> swept, we can end up pulling dying objects out of the cache.  I'll try to
> think of how to fix this.

Andrew, we're going to build our second-to-last Beta for FF26 on Monday, where is this at?  What can we safely uplift or should we wontfix this for FF26 and get a proper fix into FF27?

---

## Comment 65 by continuation@gmail.com
*2013-11-24T21:01:07Z*

Comment on attachment 827058
part 2: implement a per-zone string cache

Yeah, I should just land this.  I'll file a followup for whatever other problem I think there may be.

[Approval Request Comment]
Bug caused by (feature/regressing bug #): something last year
User impact if declined: possible sec problems
Testing completed (on m-c, etc.): it has been on m-c for a bit
Risk to taking this patch (and alternatives if risky): shouldn't be too bad
String or IDL/UUID changes made by this patch: none

---

## Comment 66 by continuation@gmail.com
*2013-11-25T02:01:05Z*

(This also includes requesting approval for the various blocking bugs.)

---

## Comment 67 by continuation@gmail.com
*2013-11-25T18:22:08Z*

Ryan, I'll land these patches myself.  They require some tedious fixups for backporting.  Unfortunately, my patches are on a machine that is currently not responding to requests due to the Great MV Power Shutdown of 2013, but hopefully I can retrieve the patches in an hour or so.  If not, I'll start rebackporting.

---

## Comment 68 by continuation@gmail.com
*2013-11-25T22:38:16Z*

remote:   https://hg.mozilla.org/releases/mozilla-beta/rev/70e625ea860f
remote:   https://hg.mozilla.org/releases/mozilla-beta/rev/50f1542687a6

---

## Comment 69 by continuation@gmail.com
*2013-11-25T23:00:46Z*

remote:   https://hg.mozilla.org/releases/mozilla-aurora/rev/3e9fd7620fb6
remote:   https://hg.mozilla.org/releases/mozilla-aurora/rev/f5a5f724bdc1

---

## Comment 70 by continuation@gmail.com
*2013-11-25T23:08:26Z*

remote:   https://hg.mozilla.org/releases/mozilla-esr24/rev/bd4645dfab78
remote:   https://hg.mozilla.org/releases/mozilla-esr24/rev/0e679817e5b6

---

## Comment 71 by ryanvm@gmail.com
*2013-11-26T01:32:04Z*

https://hg.mozilla.org/releases/mozilla-b2g26_v1_2/rev/70e625ea860f
https://hg.mozilla.org/releases/mozilla-b2g26_v1_2/rev/50f1542687a6

Andrew, can you please prepare patches for b2g18 as well? Being a sec-high and tracking an ESR release, the fix needs to land there as well unless wontfixed.

---

## Comment 72 by continuation@gmail.com
*2013-11-26T01:43:07Z*

Oh, rats, I forgot that Zones didn't land until Fx22.  It isn't really going to be possible to backport this as is.  I'll have to think about that.  Maybe a per-JSRuntime cache will work.

---

## Comment 73 by bzbarsky@mit.edu
*2013-11-26T02:23:21Z*

pre-zone, why not just a per-compartment cache?

---

## Comment 74 by continuation@gmail.com
*2013-11-26T19:04:54Z*

(In reply to Boris Zbarsky [:bz] from comment #73)
> pre-zone, why not just a per-compartment cache?

Good idea.  I suppose two pointers per compartment won't break the bank.

---

## Comment 75 by continuation@gmail.com
*2013-11-26T19:57:08Z*

So, somehow or another way, on Esr24 I ended up only registering the new callbacks in XPCJSRuntime, which is bad (the other branches I've landed stuff for are post-CycleCollectedJSRuntime, and are ok).  Kyle, where should I register JS engine callbacks on workers, prior to your CycleCollectedJSRuntime changes?

---

## Comment 76 by continuation@gmail.com
*2013-11-26T21:59:32Z*

Never mind, it looks like it is CreateJSContextForWorker.

---

## Comment 77 by bent.mozilla@gmail.com
*2013-11-26T23:09:09Z*

Yep!

---

## Comment 78 by continuation@gmail.com
*2013-11-26T23:55:23Z*

Minor followup to register the zone callbacks on workers in ESR24...
https://hg.mozilla.org/releases/mozilla-esr24/rev/0457194b79d6

---

## Comment 79 by mwobensmith@mozilla.com
*2013-12-02T21:52:44Z*

Bug file(s)? Test case(s)? Any other way to reproduce, test or verify?

---

## Comment 80 by continuation@gmail.com
*2013-12-02T22:07:33Z*

Not really, unfortunately.

---

## Comment 81 by mwobensmith@mozilla.com
*2013-12-02T23:18:33Z*

Thanks Andrew. Marking qa- based on this info.

---

## Comment 82 by continuation@gmail.com
*2014-01-15T00:04:01Z*

I think this late in the b2g18 cycle we shouldn't fix it there.  Given that I'd have to rewrite this patch from scratch, it would be risky, and I think it isn't as much of a problem on b2g18, as less things were converted to WebIDL there.

---
