# Comments for MOZILLA-1948111

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-02-13T19:31:01Z*

**Filed by:** smolnar [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=494844159&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ORNk8O5iTzCpjf8sqbMtaA/runs/0/artifacts/public/logs/live_backing.log

---
```
TEST-START | /_mozilla/dom/quota/test-partitioned-access-to-idb-in-iframes.https.window.html
[...]
WARNING: ThreadSanitizer: data race (pid=21423)
  Read of size 2 at 0x721c0002eb34 by thread T32:
    #0 IsVoid /builds/worker/workspace/obj-build/dist/include/nsTStringRepr.h:205:45 (libxul.so+0x43e15ce) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #1 Write /builds/worker/workspace/obj-build/dist/include/ipc/IPCMessageUtilsSpecializations.h:85:26 (libxul.so+0x43e15ce)
    #2 WriteParam<const nsTSubstring<char> &> /builds/worker/checkouts/gecko/ipc/chromium/src/chrome/common/ipc_message_utils.h:459:3 (libxul.so+0x43e15ce)
    #3 mozilla::ipc::PBackgroundChild::SendPBackgroundIDBFactoryConstructor(mozilla::dom::indexedDB::PBackgroundIDBFactoryChild*, mozilla::dom::indexedDB::LoggingInfo const&, nsTSubstring<char> const&) /builds/worker/workspace/obj-build/ipc/ipdl/PBackgroundChild.cpp:1770:5 (libxul.so+0x43e15ce)
    #4 mozilla::dom::IDBFactory::EnsureBackgroundActor() /builds/worker/checkouts/gecko/dom/indexedDB/IDBFactory.cpp:648:26 (libxul.so+0x856475e) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #5 mozilla::dom::IDBFactory::OpenInternal(JSContext*, nsIPrincipal*, nsTSubstring<char16_t> const&, mozilla::dom::Optional<unsigned long> const&, bool, mozilla::dom::CallerType, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/indexedDB/IDBFactory.cpp:765:17 (libxul.so+0x8563ab8) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #6 mozilla::dom::IDBFactory::Open(JSContext*, nsTSubstring<char16_t> const&, mozilla::dom::Optional<unsigned long> const&, mozilla::dom::CallerType, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/indexedDB/IDBFactory.cpp:433:10 (libxul.so+0x856367c) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #7 mozilla::dom::IDBFactory_Binding::open(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/./IDBFactoryBinding.cpp:257:83 (libxul.so+0x5a7bf2a) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
[...]
  Previous write of size 2 at 0x721c0002eb34 by main thread:
    #0 nsTSubstring<char>::StartBulkWriteImpl(unsigned long, unsigned long, bool, unsigned long, unsigned long, unsigned long) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:243:20 (libxul.so+0x3738d30) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #1 nsTSubstring<char>::AssignASCII(char const*, unsigned long, std::nothrow_t const&) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:459:12 (libxul.so+0x37432ae) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #2 nsTSubstring<char>::AssignASCII(char const*, unsigned long) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:436:7 (libxul.so+0x37431cc) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #3 AssignASCII /builds/worker/workspace/obj-build/dist/include/nsTSubstring.h:1136:5 (libxul.so+0x859440d) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #4 mozilla::dom::IndexedDatabaseManager::EnsureLocale() /builds/worker/checkouts/gecko/dom/indexedDB/IndexedDatabaseManager.cpp:788:15 (libxul.so+0x859440d)
    #5 mozilla::dom::IDBFactory::AllowedForWindowInternal(nsPIDOMWindowInner*, nsCOMPtr<nsIPrincipal>*) /builds/worker/checkouts/gecko/dom/indexedDB/IDBFactory.cpp:283:22 (libxul.so+0x8562a14) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #6 mozilla::dom::IDBFactory::CreateForWindow(nsPIDOMWindowInner*) /builds/worker/checkouts/gecko/dom/indexedDB/IDBFactory.cpp:102:17 (libxul.so+0x85623af) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #7 nsGlobalWindowInner::GetIndexedDB(JSContext*, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:4923:16 (libxul.so+0x5598e10) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
[...]
  Location is heap block of size 112 at 0x721c0002ead0 allocated by main thread:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xc6fb0) (BuildId: b7f37b474f8cf2a2115023f644b492b069ff32f8)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x14e458) (BuildId: b7f37b474f8cf2a2115023f644b492b069ff32f8)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x85919b2) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #3 mozilla::dom::IndexedDatabaseManager::GetOrCreate() /builds/worker/checkouts/gecko/dom/indexedDB/IndexedDatabaseManager.cpp:285:45 (libxul.so+0x85919b2)
    #4 mozilla::dom::WorkerPrivate::GetLoadInfo(JSContext*, nsPIDOMWindowInner*, mozilla::dom::WorkerPrivate*, nsTSubstring<char16_t> const&, mozilla::dom::WorkerType const&, mozilla::dom::RequestCredentials const&, bool, mozilla::dom::WorkerPrivate::LoadGroupBehavior, mozilla::dom::WorkerKind, mozilla::dom::WorkerLoadInfo*) /builds/worker/checkouts/gecko/dom/workers/WorkerPrivate.cpp:3101:35 (libxul.so+0x88952be) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
[...]
  Thread T32 'DOM Worker' (tid=21882, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc8b11) (BuildId: b7f37b474f8cf2a2115023f644b492b069ff32f8)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x423ce) (BuildId: 85eb31db83574627e4a7f8e3be90d3b8d23c5763)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x376d4) (BuildId: 85eb31db83574627e4a7f8e3be90d3b8d23c5763)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:20 (libxul.so+0x38a0dd7) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
    #4 mozilla::dom::WorkerThread::Create(mozilla::dom::WorkerThreadFriendKey const&) /builds/worker/checkouts/gecko/dom/workers/WorkerThread.cpp:109:7 (libxul.so+0x88b696b) (BuildId: d1e0d95fb564e185abf4845318b8ecacc924eceb)
```

---

## Comment 1 by continuation@gmail.com
*2025-02-13T23:25:29Z*

Created attachment 9466071
full TSan log

---

## Comment 2 by jstutte@mozilla.com
*2025-02-14T06:59:20Z*

Maybe bug 1855142 changed something here, but 1 year ago?

---

## Comment 3 by jvarga@igalia.com
*2025-02-14T07:12:02Z*

(In reply to Jens Stutte [:jstutte] from comment #2)
> Maybe bug 1855142 changed something here, but 1 year ago?

I don't think so, bug 1855142 was about the main thread in the parent process, while this report appears to be about the main thread in content.
This test also seems very new, added in bug 1870807.

---

## Comment 4 by jvarga@igalia.com
*2025-02-14T07:13:40Z*

T32 is probably a DOM worker thread ?

---

## Comment 5 by jstutte@mozilla.com
*2025-02-14T07:32:41Z*

(In reply to Jan Varga [:janv] from comment #3)
> (In reply to Jens Stutte [:jstutte] from comment #2)
> > Maybe bug 1855142 changed something here, but 1 year ago?
> 
> I don't think so, bug 1855142 was about the main thread in the parent process, while this report appears to be about the main thread in content.

I just looked at some function from the signature and looked at the blame...

> This test also seems very new, added in bug 1870807.

New test that finds old problems?

---

## Comment 6 by jvarga@igalia.com
*2025-02-14T07:35:31Z*

Yes, old problem it seems. BTW, the locale stuff is going away in bug 1878907, maybe we can give that a higher priority?

---

## Comment 7 by jvarga@igalia.com
*2025-02-14T07:42:00Z*

https://searchfox.org/mozilla-central/rev/43ed185f20ba4d3ef28c78b85102ea88fa63c947/dom/workers/WorkerPrivate.cpp#3101

It seems we don't have to be on main thread there, that would explain the race.
A release assert could be used to confirm that theory.

---

## Comment 8 by jvarga@igalia.com
*2025-02-14T07:50:11Z*

Ok, I think I understand it now. There are multiple places in workers code where EnsureLocale is called, this one is safe:
https://searchfox.org/mozilla-central/rev/43ed185f20ba4d3ef28c78b85102ea88fa63c947/dom/workers/RuntimeService.cpp#1459
because no workers can run at that time.

However there are other two places:
https://searchfox.org/mozilla-central/rev/43ed185f20ba4d3ef28c78b85102ea88fa63c947/dom/workers/WorkerPrivate.cpp#3103
https://searchfox.org/mozilla-central/rev/43ed185f20ba4d3ef28c78b85102ea88fa63c947/dom/workers/remoteworkers/RemoteWorkerChild.cpp#227
and I suspect those can cause the race

We could introduce a mutex, which carries some risk, or remove locale support.

---

## Comment 9 by jvarga@igalia.com
*2025-02-14T08:10:31Z*

And we could split bug 1878907 into multiple stages to get rid of EnsureLocale first ?

---

## Comment 10 by jvarga@igalia.com
*2025-02-14T08:18:23Z*

One last note on a possible short-term workaround, clearing the intl.accept_languages pref before running the test might help.

---

## Comment 11 by jstutte@mozilla.com
*2025-02-14T08:49:12Z*

(In reply to Jan Varga [:janv] from comment #10)
> One last note on a possible short-term workaround, clearing the intl.accept_languages pref before running the test might help.

Would there be no risk for users if we just paper over it in the test?

---

## Comment 12 by jjalkanen@mozilla.com
*2025-02-14T08:52:47Z*

I'm in favor of removing the locale support. Hiding the issue for now with the preference also sounds good.

---

## Comment 13 by jvarga@igalia.com
*2025-02-14T09:45:55Z*

(In reply to Jens Stutte [:jstutte] from comment #11)
> (In reply to Jan Varga [:janv] from comment #10)
> > One last note on a possible short-term workaround, clearing the intl.accept_languages pref before running the test might help.
> 
> Would there be no risk for users if we just paper over it in the test?

I have another idea for a minimal fix (not a workaround), but I need to verify it on try server.

---

## Comment 14 by continuation@gmail.com
*2025-02-14T14:37:39Z*

(In reply to Jan Varga [:janv] from comment #4)
> T32 is probably a DOM worker thread ?

Yes, if you look towards the end of the report it has information about the thread: `Thread T32 'DOM Worker' (tid=21882, running)`

---

## Comment 15 by continuation@gmail.com
*2025-02-14T14:57:34Z*

On the one hand, both sides of the race are controlled by content and this is a string, so maybe it could end up with a buffer overflow. On the other hand, the locale string in particular doesn't seem too important. I'll err on the conservative side and call this sec-high.

---

## Comment 16 by jvarga@igalia.com
*2025-02-14T15:11:56Z*

I think this can be fixed with minimal effort, here's a try push:
https://treeherder.mozilla.org/jobs?repo=try&revision=61f10a562f1a1dfe2b98f9972ad60631d8103906

There are some oranges, but those are timeouts and not data races.

---

## Comment 17 by jvarga@igalia.com
*2025-02-14T15:15:09Z*

Yeah, the locale string isn’t particularly important, but since it looks like it can be easily fixed, let's keep the classification, severity and priority as they are.

---

## Comment 18 by jvarga@igalia.com
*2025-02-18T11:57:04Z*

Created attachment 9466811
Bug 1948111 - Don't re-initialize IndexedDatabaseManager::mLocale; r=#dom-storage

---

## Comment 19 by jvarga@igalia.com
*2025-02-18T15:35:46Z*

Comment on attachment 9466811
Bug 1948111 - Don't re-initialize IndexedDatabaseManager::mLocale; r=#dom-storage

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: The name of the patch and the changes don't directly indicate the patch is fixing a sec issue. It rather indicates the patch tries to avoid some work, improving perf a bit.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which branches (beta, release, and/or ESR) are affected by this flaw, and do the release status flags reflect this affected/unaffected state correctly?**: beta, release, esr-128
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: I expect the patch should apply easily to all supported branches. The relevant code is basically the same.
* **How likely is this patch to cause regressions; how much testing does it need?**: Low risk, a simple change and heavily tested on try server.
* **Is the patch ready to land after security approval is given?**: Yes
* **Is Android affected?**: Yes

---

## Comment 20 by jvarga@igalia.com
*2025-02-18T15:40:40Z*

We discussed this briefly in our team meeting. Regarding security (before the patch), there is a single writer that can reallocate the buffer for the string, while multiple readers (DOM workers) may be accessing it simultaneously.

---

## Comment 21 by tom@mozilla.com
*2025-02-19T19:15:01Z*

Comment on attachment 9466811
Bug 1948111 - Don't re-initialize IndexedDatabaseManager::mLocale; r=#dom-storage

Approved to land and request uplift

---

## Comment 22 by pulsebot@bmo.tld
*2025-02-20T10:11:13Z*

Pushed by jvarga@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/88cb94e448ce
Don't re-initialize IndexedDatabaseManager::mLocale; r=dom-storage-reviewers,asuth

---

## Comment 23 by aryx.bugmail@gmx-topmail.de
*2025-02-20T23:24:32Z*

https://hg.mozilla.org/mozilla-central/rev/88cb94e448ce

---

## Comment 24 by dveditz@mozilla.com
*2025-02-21T02:38:45Z*

It looks like this was introduced in Firefox 125 by bug 1855142 ([D189891](https://phabricator.services.mozilla.com/D189891)), meaning ESR-115 should be unaffected, but this is needed on ESR-128 as noted in comment 19.

Can this make it into 136? It would have to be uplifted ASAP: Feb 21 is the ["Go to build" for the last beta](https://whattrainisitnow.com/release/?version=136#:~:text=Beta%209%20Go%20to%20build)

---

## Comment 25 by release-mgmt-account-bot@mozilla.tld
*2025-02-21T12:02:09Z*

The patch landed in nightly and beta is affected.
:janv, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox136` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 26 by jvarga@igalia.com
*2025-02-21T12:52:49Z*

Comment on attachment 9466811
Bug 1948111 - Don't re-initialize IndexedDatabaseManager::mLocale; r=#dom-storage

### Beta/Release Uplift Approval Request
* **User impact if declined/Reason for urgency**: In theory, some locale aware operations can fail, though it probably happens very rarely.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: A simple patch and well tested.
* **String changes made/needed**: None
* **Is Android affected?**: Yes

---

## Comment 27 by dmeehan@mozilla.com
*2025-02-21T17:44:40Z*

Comment on attachment 9466811
Bug 1948111 - Don't re-initialize IndexedDatabaseManager::mLocale; r=#dom-storage

Approved for 136.0 RC1

---

## Comment 28 by pulsebot@bmo.tld
*2025-02-21T17:45:19Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/d75f07c8040a

---

## Comment 29 by dmeehan@mozilla.com
*2025-02-23T14:26:03Z*

Comment on attachment 9466811
Bug 1948111 - Don't re-initialize IndexedDatabaseManager::mLocale; r=#dom-storage

Approved for 128.8esr

---

## Comment 30 by pulsebot@bmo.tld
*2025-02-23T14:27:17Z*

https://hg.mozilla.org/releases/mozilla-esr128/rev/15932a5e253c

---
