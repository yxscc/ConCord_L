# Comments for MOZILLA-1633880

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-04-28T20:22:35Z*

**Filed by:** nbeleuzu [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=299839709&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/NXuwz04MTzGpuWJMXmLtOg/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-04-28T19:31:18.611Z] 19:31:18     INFO -  PID 4148 |   Write of size 8 at 0x7f2c1893cd18 by main thread:
[task 2020-04-28T19:31:18.611Z] 19:31:18     INFO -  PID 4148 |     #0 AssignAssumingAddRef /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:171:13 (libxul.so+0x3912542)
[task 2020-04-28T19:31:18.611Z] 19:31:18     INFO -  PID 4148 |     #1 AssignWithAddref /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:166:5 (libxul.so+0x3912542)
[task 2020-04-28T19:31:18.611Z] 19:31:18     INFO -  PID 4148 |     #2 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:120:5 (libxul.so+0x3912542)
[task 2020-04-28T19:31:18.612Z] 19:31:18     INFO -  PID 4148 |     #3 mozilla::dom::IPCBlobInputStreamStorage::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/dom/file/ipc/IPCBlobInputStreamStorage.cpp:64:14 (libxul.so+0x3912542)
[task 2020-04-28T19:31:18.612Z] 19:31:18     INFO -  PID 4148 |     #4 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:65:19 (libxul.so+0xa4dbd3)
[task 2020-04-28T19:31:18.612Z] 19:31:18     INFO -  PID 4148 |     #5 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:288:19 (libxul.so+0xa50a0c)
[task 2020-04-28T19:31:18.613Z] 19:31:18     INFO -  PID 4148 |     #6 mozilla::ShutdownXPCOM(nsIServiceManager*) /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:618:26 (libxul.so+0xb13c22)
[task 2020-04-28T19:31:18.613Z] 19:31:18     INFO -  PID 4148 |     #7 NS_ShutdownXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:565:10 (libxul.so+0xb13ae5)
[task 2020-04-28T19:31:18.614Z] 19:31:18     INFO -  PID 4148 |     #8 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1383:8 (libxul.so+0x1923f85)
[task 2020-04-28T19:31:18.614Z] 19:31:18     INFO -  PID 4148 |     #9 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x63a26ab)
[task 2020-04-28T19:31:18.614Z] 19:31:18     INFO -  PID 4148 |     #10 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc8b86)
-------------------------------------------------------
[task 2020-04-28T19:31:18.648Z] 19:31:18     INFO -  PID 4148 |     #65 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1353:14 (libxul.so+0x1924634)
[task 2020-04-28T19:31:18.649Z] 19:31:18     INFO -  PID 4148 |     #66 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x63a26ab)
[task 2020-04-28T19:31:18.649Z] 19:31:18     INFO -  PID 4148 |     #67 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc8b86)
[task 2020-04-28T19:31:18.649Z] 19:31:18     INFO -  PID 4148 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:171:13 in AssignAssumingAddRef

---

## Comment 1 by continuation@gmail.com
*2020-04-28T20:52:15Z*

IPCBlobInputStreamStorage is at the top of the stack.

---

## Comment 2 by continuation@gmail.com
*2020-04-28T20:55:13Z*

Looks like the reported write is gStorage getting set to null in IPCBlobInputStreamStorage::Observe() and that's racing with IPCBlobInputStreamParent::HasValidStream().

---

## Comment 3 by orangefactor@bots.tld
*2020-05-04T06:30:36Z*

8 failures in 5423 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8

Platform breakdown:
* linux1804-64-tsan: 7
* windows7-32: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-04-27&endday=2020-05-03&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2020-05-11T06:15:30Z*

9 failures in 5276 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 2
* try: 1

Platform breakdown:
* windows10-64-qr: 1
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-05-04&endday=2020-05-10&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2020-05-18T06:22:34Z*

6 failures in 5488 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6

Platform breakdown:
* linux1804-64-tsan: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-05-11&endday=2020-05-17&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2020-05-25T06:04:29Z*

22 failures in 4727 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 3
* mozilla-beta: 4
* autoland: 14
* mozilla-release: 1

Platform breakdown:
* linux1804-64-tsan: 22

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-05-18&endday=2020-05-24&tree=all

---

## Comment 7 by orangefactor@bots.tld
*2020-06-01T06:09:07Z*

8 failures in 5458 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 7
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-05-25&endday=2020-05-31&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2020-06-08T06:06:01Z*

10 failures in 4949 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* try: 1
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 9
* windows7-32: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-06-01&endday=2020-06-07&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2020-06-15T06:03:25Z*

21 failures in 5211 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 15
* mozilla-beta: 3
* mozilla-central: 1
* try: 2

Platform breakdown:
* linux1804-64-tsan: 21

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1633880&startday=2020-06-08&endday=2020-06-14&tree=all

---

## Comment 10 by bugmail@asutherland.org
*2020-06-15T14:59:46Z*

So IPCBlobInputStreamStorage cleans up at "xpcom-shutdown" but PBackground where the storage can be used is alive until "xpcom-shutdown-threads", and StaticRefPtr doesn't do anything to be threadsafe on its own and IPCBlobInputStreamStorage doesn't do any kind of synchronization to protect its `gStorage` StaticRefPtr.

The initial reporting test is an xpcshell test, which we expect to have less shutdown fidelity, but https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=306094025&repo=try&lineNumber=4671 is an example from comment 9 of a mochitest experiencing the failure.  In that case, it's happening in `PBackgroundParent::OnChannelError` which then tears down the actors.  That seems like a very likely thing to happen in real world situations because the content processes should be gone by xpcom-shutdown, but there's no guarantee the IPC fallout of that has been handled.

---

## Comment 11 by jstutte@mozilla.com
*2020-06-16T07:50:50Z*

And [the race](https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=306187509&repo=autoland&lineNumber=2480-2512) between [IPCBlobInputStreamStorage::Get()](https://searchfox.org/mozilla-central/rev/027893497316897b8f292bde48dbb6da2391a331/dom/file/ipc/IPCBlobInputStreamStorage.cpp#35) and [gStorage = nullptr;](https://searchfox.org/mozilla-central/rev/027893497316897b8f292bde48dbb6da2391a331/dom/file/ipc/IPCBlobInputStreamStorage.cpp#60) indicates potential for UAF, even if this is probably/hopefully only possible during shutdown.

So I see two things to do here:

1) protect the gStorage pointer itself against concurrent access from multiple threads (it is the memory of the pointer on which we race, not the memory of the object)
2) let IPCBlobInputStreamStorage::Get() return a StaticRefPtr, not a raw* in order to keep the object alife during usage even if gStorage is set to null

Subhamoy, you might want to take a look?

---

## Comment 12 by simon.giesecke@gmail.com
*2020-06-16T08:23:19Z*

(In reply to Jens Stutte [:jstutte] from comment #11)

> 2) let IPCBlobInputStreamStorage::Get() return a StaticRefPtr, not a raw* in order to keep the object alife during usage even if gStorage is set to null

Not a `StaticRefPtr`, but rather a regular `RefPtr` (or `SafeRefPtr`), this one isn't static.

---

## Comment 13 by amarchesini@mozilla.com
*2020-06-16T12:47:17Z*

> Not a `StaticRefPtr`, but rather a regular `RefPtr` (or `SafeRefPtr`), this one isn't static.

The most important thing is to update the callers because, if ::Get() returns a nullptr (or a smart pointer with a nullptr value), the existing code paths must be updated. Almost all the uses of IPCBlobInputStreamStorage::Get() do not handle nullptr or failures.

---

## Comment 14 by jstutte@mozilla.com
*2020-06-16T15:00:38Z*

*** Bug 1646052 has been marked as a duplicate of this bug. ***

---

## Comment 15 by bugmail@asutherland.org
*2020-06-16T15:11:23Z*

Is there a reason to not keep IPCBlobInputStreamStorage alive until PBackground is fully shutdown or all of the PIPCBlobInputStream actors are shutdown and no new actors are allowed to be created?  Which could also mean explicitly terminating the actors as part of an "xpcom-shutdown" shutdown blocker (or earlier)?

Adding the null-handling seems like adding new edge-cases that don't really need to exist given that there's no reason why any streams should be active post (or during) "xpcom-shutdown".

---

## Comment 16 by bugmail@asutherland.org
*2020-06-16T15:11:38Z*

(see comment 15)

---

## Comment 17 by amarchesini@mozilla.com
*2020-06-16T16:01:53Z*

My first approach was to move the shutdown of IPCBlobInputStream a bit forward down the shutdown phases. But this still means that ::Get() could return nullptr and we do not support it. As a temporary solution, I'm OK with what you propose, but in general, I would like to have some better checks of the return value of ::Get().

---

## Comment 18 by bugmail@asutherland.org
*2020-06-16T16:58:16Z*

Then it probably makes sense to do the get/null handling first as it's more uplift-able, etc.

---

## Comment 19 by subhamoy@posteo.eu
*2020-06-22T19:44:19Z*

Created attachment 9158336
Bug 1633880 - P1 - gStorage in RemoteLazyInputStreamStorage is protected by gMutex r=baku

---

## Comment 20 by subhamoy@posteo.eu
*2020-06-22T19:44:29Z*

Created attachment 9158337
Bug 1633880 - P2 - RemoteLazyInputStreamStorage::Get() now returns mozilla::Result<RefPtr<RemoteLazyInputStreamStorage>, nsresult> r=baku



Depends on D80540

---

## Comment 21 by subhamoy@posteo.eu
*2020-06-23T10:04:53Z*

Comment on attachment 9158336
Bug 1633880 - P1 - gStorage in RemoteLazyInputStreamStorage is protected by gMutex r=baku

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: An exploit is -- in my opinion -- not easy to construct.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: Added checks never existed before, so all of them
* **If not all supported branches, which bug introduced the flaw?**: N/A
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: N/A
* **How likely is this patch to cause regressions; how much testing does it need?**: This patch is unlikely to cause regression.

---

## Comment 22 by tom@mozilla.com
*2020-07-02T19:03:47Z*

Comment on attachment 9158336
Bug 1633880 - P1 - gStorage in RemoteLazyInputStreamStorage is protected by gMutex r=baku

Approved to land and uplift.

---

## Comment 23 by release-mgmt-account-bot@mozilla.tld
*2020-07-02T19:16:39Z*

Changing the priority to p1 as the bug is tracked by a release manager for the current beta.
See [What Do You Triage](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html) for more information

---

## Comment 24 by aryx.bugmail@gmx-topmail.de
*2020-07-06T08:50:18Z*

Sorry for the delay, haven't checked the security checkin-needed requests over the weekend:
https://hg.mozilla.org/integration/autoland/rev/ea3941b867cace40f8ac2576512dc17f1507d3e0
https://hg.mozilla.org/integration/autoland/rev/d0b1dc88e635ee849df2fef405d5dafb68ccba8c

---

## Comment 25 by ryanvm@gmail.com
*2020-07-06T15:21:55Z*

Looks like these patches will need rebasing for uplift to all of the affected branches. Subhamoy, can you please attach those patches when you get a chance? Thanks!

---

## Comment 26 by aryx.bugmail@gmx-topmail.de
*2020-07-06T22:03:31Z*

https://hg.mozilla.org/mozilla-central/rev/ea3941b867ca
https://hg.mozilla.org/mozilla-central/rev/d0b1dc88e635

---

## Comment 27 by jstutte@mozilla.com
*2020-07-07T08:27:45Z*

Hi Ryan, Subhamoy is on holiday this week. If it is more urgent, I can ask someone else to take it.

---

## Comment 28 by ryanvm@gmail.com
*2020-07-07T13:57:49Z*

It can wait until next week, thanks.

---

## Comment 29 by jstutte@mozilla.com
*2020-07-07T14:00:23Z*

Subhamoy, this waits for you then ;-)

---

## Comment 30 by subhamoy@posteo.eu
*2020-07-15T06:38:08Z*

Thank you! Working on it right now :)

---

## Comment 31 by subhamoy@posteo.eu
*2020-07-15T09:09:05Z*

Created attachment 9163722
Bug 1633880 - P1 - gStorage in IPCBlobInputStreamStorage is protected by gMutex [beta] r=baku

---

## Comment 32 by subhamoy@posteo.eu
*2020-07-15T09:09:16Z*

Created attachment 9163723
Bug 1633880 - P2 - IPCBlobInputStreamStorage::Get() now returns mozilla::Result<RefPtr<IPCBlobInputStreamStorage>, nsresult> [beta] r=baku



Depends on D83617

---

## Comment 33 by subhamoy@posteo.eu
*2020-07-15T15:55:26Z*

Comment on attachment 9163722
Bug 1633880 - P1 - gStorage in IPCBlobInputStreamStorage is protected by gMutex [beta] r=baku

### Beta/Release Uplift Approval Request
* **User impact if declined**: Possible crashes due to data race.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: It mutex-locks certain variable accesses and introduces more robust error checking for certain subroutines. I cannot determine any downside to introducing these changes.
* **String changes made/needed**:

---

## Comment 34 by subhamoy@posteo.eu
*2020-07-16T14:36:50Z*

Created attachment 9164039
ESR68.patch

[Approval Request Comment]
If this is not a sec:{high,crit} bug, please state case for ESR consideration:
User impact if declined: Possible crashes due to data race and/or null pointer return
Fix Landed on Version: 80
Risk to taking this patch (and alternatives if risky): None I can determine

---

## Comment 35 by subhamoy@posteo.eu
*2020-07-16T14:40:29Z*

Created attachment 9164041
ESR78.patch

[Approval Request Comment]
If this is not a sec:{high,crit} bug, please state case for ESR consideration:
User impact if declined: Possible crashes due to data race and/or null pointer return
Fix Landed on Version: 80
Risk to taking this patch (and alternatives if risky): None I can determine

---

## Comment 36 by ryanvm@gmail.com
*2020-07-16T17:31:23Z*

Comment on attachment 9163722
Bug 1633880 - P1 - gStorage in IPCBlobInputStreamStorage is protected by gMutex [beta] r=baku

Approved for 79.0b9, 78.1esr, and 68.11esr.

---

## Comment 37 by ryanvm@gmail.com
*2020-07-16T17:44:13Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/e8605536b000
https://hg.mozilla.org/releases/mozilla-beta/rev/44b029997449

---

## Comment 38 by ryanvm@gmail.com
*2020-07-16T22:20:34Z*

https://hg.mozilla.org/releases/mozilla-esr68/rev/efe82a2aacfb
https://hg.mozilla.org/releases/mozilla-esr68/rev/bf6f03da7880

---

## Comment 39 by ryanvm@gmail.com
*2020-07-16T22:32:15Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/3111d972f397
https://hg.mozilla.org/releases/mozilla-esr78/rev/f64d74a9b713

---
