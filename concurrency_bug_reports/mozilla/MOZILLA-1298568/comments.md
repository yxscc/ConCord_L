# Comments for MOZILLA-1298568

## Comment 0 by nth10sd@gmail.com
*2016-08-27T03:38:17Z*

The following testcase crashes on mozilla-central revision a551f534773c (build with --enable-debug --enable-more-deterministic --enable-profiling, run with --fuzzing-safe --no-threads --ion-eager):

oomTest(Map.prototype.forEach);
fullcompartmentchecks(true);


Backtrace:

0   js-dbg-64-prof-dm-clang-darwin-a551f534773c	0x00000001045db094 js::VarScope::Data::trace(JSTracer*) + 20 (Marking.cpp:1248)
1   js-dbg-64-prof-dm-clang-darwin-a551f534773c	0x000000010460fb78 js::TraceChildren(JSTracer*, void*, JS::TraceKind) + 40 (Tracer.cpp:127)
2   js-dbg-64-prof-dm-clang-darwin-a551f534773c	0x00000001040eb92f js::gc::GCRuntime::checkForCompartmentMismatches() + 559 (jsgc.cpp:3701)
3   js-dbg-64-prof-dm-clang-darwin-a551f534773c	0x00000001040ebcc5 js::gc::GCRuntime::beginMarkPhase(JS::gcreason::Reason, js::AutoLockForExclusiveAccess&) + 53 (jsgc.cpp:3739)
4   js-dbg-64-prof-dm-clang-darwin-a551f534773c	0x00000001040f7a83 js::gc::GCRuntime::incrementalCollectSlice(js::SliceBudget&, JS::gcreason::Reason, js::AutoLockForExclusiveAccess&) + 691 (jsgc.cpp:5817)
/snip

For detailed crash information, see attachment.

This might not be that bad, but gc is on the stack, so setting s-s as a start.

---

## Comment 1 by nth10sd@gmail.com
*2016-08-27T03:38:20Z*

Created attachment 8785524
Detailed Crash Information

---

## Comment 2 by nth10sd@gmail.com
*2016-08-27T03:40:23Z*

Due to skipped revisions, the first bad revision could be any of:

changeset:   https://hg.mozilla.org/mozilla-central/rev/cb6fc6d38f8d
user:        Shu-yu Guo
date:        Thu Aug 25 01:28:47 2016 -0700
summary:     Bug 1263355 - Rewrite the frontend: bindings. (r=jorendorff,Waldo)

changeset:   https://hg.mozilla.org/mozilla-central/rev/18bec78f348e
user:        Shu-yu Guo
date:        Thu Aug 25 01:28:47 2016 -0700
summary:     Bug 1263355 - Report memory metrics for Scopes. (r=njn)

Shu-yu, is bug 1263355 a likely regressor?

---

## Comment 3 by shu@rfrn.org
*2016-08-27T04:49:28Z*

Created attachment 8785536
Ensure Scopes that can have data always have non-null data on clone.

I messed up the invariant in ::clone when I refactored the data stuff for
UniquePtr.

---

## Comment 4 by jwalden@mit.edu
*2016-08-29T23:09:21Z*

Comment on attachment 8785536
Ensure Scopes that can have data always have non-null data on clone.

Review of attachment 8785536:
-----------------------------------------------------------------

Bah, I could have seen this.

---

## Comment 5 by ryanvm@gmail.com
*2016-09-01T02:49:38Z*

https://hg.mozilla.org/mozilla-central/rev/3c3194673109

---

## Comment 6 by fuzzing@mozilla.com
*2016-09-01T03:00:51Z*

JSBugMon: This bug has been automatically verified fixed.

---
