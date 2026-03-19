# Comments for MOZILLA-1502841

## Comment 0 by madperson@gmx.at
*2018-10-29T12:09:58Z*

This bug was filed from the Socorro interface and is
report bp-34874eca-430c-456d-bfa1-328720181028.
=============================================================

Top 10 frames of crashing thread:

0 ntdll.dll KiFastSystemCallRet 
1 ntdll.dll ZwWaitForKeyedEvent 
2 ntdll.dll RtlpWaitCouldDeadlock 
3 mozglue.dll mozilla::detail::MutexImpl::lock mozglue/misc/Mutex_windows.cpp:27
4 xul.dll static nsresult `anonymous namespace'::DataStorageSharedThread::Initialize security/manager/ssl/DataStorage.cpp:86
5 xul.dll mozilla::DataStorage::Init security/manager/ssl/DataStorage.cpp:379
6 xul.dll mozilla::DataStorage::GetAllChildProcessData security/manager/ssl/DataStorage.cpp:286
7 xul.dll void mozilla::dom::ContentParent::InitInternal dom/ipc/ContentParent.cpp:2487
8 xul.dll bool mozilla::dom::ContentParent::LaunchSubprocess dom/ipc/ContentParent.cpp:2274
9 xul.dll mozilla::dom::ContentParent::GetNewOrUsedBrowserProcess dom/ipc/ContentParent.cpp:888

=============================================================

shutdownhangs with this signature or similar start to show up with firefox 63 on windows in low-to-mid volume, likely related to the changes from bug 1470918.

---

## Comment 1 by dkeeler@mozilla.com
*2018-11-13T00:18:20Z*

Created attachment 9024601
bug 1502841 - fix a deadlock by not holding the DataStorageSharedThread lock while shutting the thread down r?jcj

Judging by some stack traces we've received in crash reports, while shutting
down the DataStorageSharedThread, it is possible to process an event on that
thread that causes an attempt to re-initialize DataStorage. This wouldn't be a
problem because we have a shutdown sentinel boolean and we exit early if it is
true. However, checking the boolean involves acquiring the static lock for the
thread, which means we can't be holding the lock while we're shutting down the
thread.

---

## Comment 2 by dkeeler@mozilla.com
*2018-11-14T00:27:47Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=a41d63e2f67a38447a3b9bdc01d5aed37548ee26

---

## Comment 3 by pulsebot@bmo.tld
*2018-11-14T00:30:02Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/c3dd82a036ef
fix a deadlock by not holding the DataStorageSharedThread lock while shutting the thread down r=jcj

---

## Comment 4 by ccoroiu@mozilla.com
*2018-11-14T09:56:33Z*

https://hg.mozilla.org/mozilla-central/rev/c3dd82a036ef

---

## Comment 5 by ryanvm@gmail.com
*2018-11-15T14:55:28Z*

Given the crash reports we've seen so far, I don't expect we're going to get any validation of this fix's effectiveness until it makes it to Beta. It grafts cleanly, so please nominate for approval when you get a chance.

---

## Comment 6 by dkeeler@mozilla.com
*2018-11-15T18:37:50Z*

Created attachment 9025427
bug 1502841 - follow-up to ensure reentering DataStorageSharedThread::Shutdown() doesn't cause problems r?jcj

We shouldn't reenter DataStorageSharedThread::Shutdown(), but it may be
possible. To guard against potentially attempting to shut down the shared thread
more than once, we can check gDataStorageSharedThreadShutDown first.

---

## Comment 7 by dkeeler@mozilla.com
*2018-11-15T18:38:48Z*

I noticed a potential issue with the first patch, so let's fix that and then uplift.

---

## Comment 8 by pulsebot@bmo.tld
*2018-11-16T18:39:49Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f38aa27974ee
follow-up to ensure reentering DataStorageSharedThread::Shutdown() doesn't cause problems r=jcj

---

## Comment 9 by apavel@mozilla.com
*2018-11-17T11:34:23Z*

https://hg.mozilla.org/mozilla-central/rev/f38aa27974ee

---

## Comment 10 by madperson@gmx.at
*2018-11-20T17:11:21Z*

is everything in place for an uplift to beta now?

---

## Comment 11 by dkeeler@mozilla.com
*2018-11-26T18:19:19Z*

Comment on attachment 9024601
bug 1502841 - fix a deadlock by not holding the DataStorageSharedThread lock while shutting the thread down r?jcj

[Beta/Release Uplift Approval Request]

Feature/Bug causing the regression: Bug 1470918

User impact if declined: Potential shutdown hangs

Is this code covered by automated tests?: Yes

Has the fix been verified in Nightly?: Yes

Needs manual test from QE?: No

If yes, steps to reproduce: 

List of other uplifts needed: the other patch in this bug

Risk to taking this patch: Low

Why is the change risky/not risky? (and alternatives if risky): The fix is small, localized, and relatively conservative.

String changes made/needed: none

---

## Comment 12 by dkeeler@mozilla.com
*2018-11-26T18:19:55Z*

Comment on attachment 9025427
bug 1502841 - follow-up to ensure reentering DataStorageSharedThread::Shutdown() doesn't cause problems r?jcj

(see comment 11)

---

## Comment 13 by jcristau@mozilla.com
*2018-11-28T18:31:47Z*

Comment on attachment 9024601
bug 1502841 - fix a deadlock by not holding the DataStorageSharedThread lock while shutting the thread down r?jcj

PSM deadlock fix, approved for 64.0b14

---

## Comment 14 by aryx.bugmail@gmx-topmail.de
*2018-11-28T18:54:44Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/ce690bc50558
https://hg.mozilla.org/releases/mozilla-beta/rev/140ce47ccf2b

---
