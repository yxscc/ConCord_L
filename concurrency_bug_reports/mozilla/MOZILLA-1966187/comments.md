# Comments for MOZILLA-1966187

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-05-13T18:36:23Z*

**Filed by:** nbeleuzu [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=508008580&repo=mozilla-beta
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Yd599CihRnq0elehiNImyg/runs/0/artifacts/public/logs/live_backing.log

---
```
WARNING: ThreadSanitizer: data race (pid=1519)
  Read of size 8 at 0x727c00002208 by main thread:
    #0 isEmpty /builds/worker/checkouts/gecko/js/src/ds/SinglyLinkedList.h:69:34 (libxul.so+0x9bf0845) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #1 first /builds/worker/checkouts/gecko/js/src/ds/SinglyLinkedList.h:73:9 (libxul.so+0x9bf0845)
    #2 Iterator /builds/worker/checkouts/gecko/js/src/ds/SinglyLinkedList.h:209:18 (libxul.so+0x9bf0845)
    #3 ChainedIterator<js::gc::ArenaList &, js::gc::ArenaList &, js::gc::ArenaList &> /builds/worker/checkouts/gecko/js/src/gc/IteratorUtils.h:86:19 (libxul.so+0x9bf0845)
    #4 ArenaIter /builds/worker/checkouts/gecko/js/src/gc/GC-inl.h:53:9 (libxul.so+0x9bf0845)
    #5 NestedIterator<JS::Zone *&, js::gc::AllocKind &> /builds/worker/checkouts/gecko/js/src/gc/IteratorUtils.h:31:45 (libxul.so+0x9bf0845)
    #6 void mozilla::Maybe<js::NestedIterator<js::gc::ArenaIter, js::gc::ArenaCellIter>>::emplace<JS::Zone*&, js::gc::AllocKind&>(JS::Zone*&, js::gc::AllocKind&) /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:1015:39 (libxul.so+0x9bf0845)
    #7 initForTenuredIteration /builds/worker/checkouts/gecko/js/src/gc/GC-inl.h:162:10 (libxul.so+0xa25e860) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #8 init /builds/worker/checkouts/gecko/js/src/gc/GC-inl.h:139:5 (libxul.so+0xa25e860)
    #9 ZoneAllCellIter /builds/worker/checkouts/gecko/js/src/gc/GC-inl.h:254:5 (libxul.so+0xa25e860)
    #10 cellIterUnsafe<js::RegExpShared> /builds/worker/checkouts/gecko/js/src/gc/Zone.h:609:12 (libxul.so+0xa25e860)
    #11 JS::Zone::forceDiscardJitCode(JS::GCContext*, JS::Zone::JitDiscardOptions const&) /builds/worker/checkouts/gecko/js/src/gc/Zone.cpp:464:22 (libxul.so+0xa25e860)
    #12 js::ReleaseAllJITCode(JS::GCContext*) /builds/worker/checkouts/gecko/js/src/gc/GCAPI.cpp:100:11 (libxul.so+0xa1ee565) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #13 JS::Realm::setAllocationMetadataBuilder(js::AllocationMetadataBuilder const*) /builds/worker/checkouts/gecko/js/src/vm/Realm.cpp:376:5 (libxul.so+0x9d58372) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #14 addAllocationsTracking /builds/worker/checkouts/gecko/js/src/debugger/Debugger.cpp:3714:22 (libxul.so+0x9fb8f58) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #15 js::Debugger::addAllocationsTrackingForAllDebuggees(JSContext*) /builds/worker/checkouts/gecko/js/src/debugger/Debugger.cpp:3761:5 (libxul.so+0x9fb8f58)
[...]
  Previous write of size 8 at 0x727c00002208 by thread T24 (mutexes: write M0):
    #0 swap<js::gc::Arena *> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/move.h:194:11 (libxul.so+0xa2355a0) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #1 operator= /builds/worker/checkouts/gecko/js/src/ds/SinglyLinkedList.h:63:5 (libxul.so+0xa2355a0)
    #2 operator= /builds/worker/checkouts/gecko/js/src/gc/ArenaList.h:84:7 (libxul.so+0xa2355a0)
    #3 void js::gc::ArenaLists::backgroundFinalize<(js::gc::ReleaseEmpty)1>(JS::GCContext*, js::gc::AllocKind, js::gc::Arena**) /builds/worker/checkouts/gecko/js/src/gc/Sweeping.cpp:343:29 (libxul.so+0xa2355a0)
    #4 js::gc::GCRuntime::sweepBackgroundThings(js::gc::ZoneList&) /builds/worker/checkouts/gecko/js/src/gc/Sweeping.cpp:443:18 (libxul.so+0xa230d0d) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #5 js::gc::GCRuntime::sweepFromBackgroundThread(js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/Sweeping.cpp:551:5 (libxul.so+0xa2358f6) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #6 js::gc::BackgroundSweepTask::run(js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/Sweeping.cpp:542:7 (libxul.so+0xa235868) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
    #7 js::GCParallelTask::runTask(JS::GCContext*, js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:218:3 (libxul.so+0xa1f1497) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
[...]
  Location is heap block of size 3528 at 0x727c00001c00 allocated by main thread:
[...]
    #6 js_new<JS::Zone, JSRuntime *, JS::shadow::Zone::Kind &> /builds/worker/workspace/obj-build/dist/include/js/Utility.h:546:1 (libxul.so+0xa1ed9eb)
    #7 MakeUnique<JS::Zone, JSRuntime *, JS::shadow::Zone::Kind &> /builds/worker/workspace/obj-build/dist/include/js/UniquePtr.h:43:23 (libxul.so+0xa1ed9eb)
    #8 js::NewRealm(JSContext*, JSPrincipals*, JS::RealmOptions const&) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:5119:18 (libxul.so+0xa1ed9eb)
    #9 js::GlobalObject::new_(JSContext*, JSClass const*, JSPrincipals*, JS::OnNewGlobalHookOption, JS::RealmOptions const&) /builds/worker/checkouts/gecko/js/src/vm/GlobalObject.cpp:660:18 (libxul.so+0x9c400d1) (BuildId: 80859605649b5ac3547f1179fbf3888a42c68d52)
```

---

## Comment 1 by continuation@gmail.com
*2025-05-13T19:08:30Z*

Created attachment 9487378
full TSan log

---

## Comment 2 by continuation@gmail.com
*2025-05-13T19:12:02Z*

This race involves some debugger API and the GC, so I'll move to the GC component, under the assumption that jonco or sfink are most likely to be able to figure out what is going wrong here.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2025-05-14T13:43:48Z*

Set release status flags based on info from the regressing bug 1957074

---

## Comment 4 by jcoppeard@mozilla.com
*2025-05-14T15:02:57Z*

Created attachment 9487724
Bug 1966187 - Simplify merging background swept arenas back to main thread r?sfink

---

## Comment 5 by pulsebot@bmo.tld
*2025-05-20T14:53:19Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ac6a0e286368
Simplify merging background swept arenas back to main thread r=sfink

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2025-05-20T21:51:10Z*

https://hg.mozilla.org/mozilla-central/rev/ac6a0e286368

---

## Comment 7 by release-mgmt-account-bot@mozilla.tld
*2025-05-21T12:02:21Z*

The patch landed in nightly and beta is affected.
:jonco, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
  - See https://wiki.mozilla.org/Release_Management/Requesting_an_Uplift for documentation on how to request an uplift.
- If no, please set `status-firefox139` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---
