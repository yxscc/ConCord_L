# Comments for MOZILLA-1950780

## Comment 0 by twsmith@mozilla.com
*2025-02-27T02:45:11Z*

Created attachment 9468813
tsan-log.txt

Found with m-c 20250226-ab543854c3d8 (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build. I have not been able to reproduce this issue.

STR: 
- Launch browser and visit site.

This issue was triggered by visiting `http://woman.excite.co.jp/`.

```
WARNING: ThreadSanitizer: data race (pid=183691)
  Write of size 1 at 0x721400072e90 by main thread:
    #0 Observe /builds/worker/checkouts/gecko/security/manager/ssl/nsSiteSecurityService.cpp:1009:21 (libxul.so+0x9b7b117) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #1 non-virtual thunk to nsSiteSecurityService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/security/manager/ssl/nsSiteSecurityService.cpp (libxul.so+0x9b7b117)
    #2 nsPrefBranch::NotifyObserver(char const*, void*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2946:13 (libxul.so+0x397b79c) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #3 NotifyCallbacks(nsTString<char> const&, PrefWrapper const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1944:9 (libxul.so+0x39a1b3e) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #4 mozilla::Preferences::ClearUser(char const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp (libxul.so+0x3978741) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #5 nsPrefBranch::ClearUserPref(char const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2710:10 (libxul.so+0x3978510) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #6 ClearUserPref /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h:106:3 (libxul.so+0x3a13bb7) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #7 nsJSChannel::GetURI(nsIURI**) /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h (libxul.so+0x3a13bb7)
    #8 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x395eed5) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #9 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x4599a52) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #10 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:493:13 (libxul.so+0xa0bafab) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    ...

  Previous read of size 1 at 0x721400072e90 by thread T144:
    #0 nsSiteSecurityService::GetPreloadStatus(nsTSubstring<char> const&, bool*) const /builds/worker/checkouts/gecko/security/manager/ssl/nsSiteSecurityService.cpp:768:7 (libxul.so+0x9b7823b) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #1 nsSiteSecurityService::HostMatchesHSTSEntry(nsTAutoStringN<char, 64ul> const&, bool, mozilla::OriginAttributes const&, bool&) /builds/worker/checkouts/gecko/security/manager/ssl/nsSiteSecurityService.cpp:916:27 (libxul.so+0x9b7adcd) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #2 nsSiteSecurityService::IsSecureHost(nsTSubstring<char> const&, mozilla::OriginAttributes const&, bool*) /builds/worker/checkouts/gecko/security/manager/ssl/nsSiteSecurityService.cpp:970:10 (libxul.so+0x9b7a691) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #3 nsSiteSecurityService::IsSecureURI(nsIURI*, mozilla::OriginAttributes const&, bool*) /builds/worker/checkouts/gecko/security/manager/ssl/nsSiteSecurityService.cpp:751:10 (libxul.so+0x9b7a3bb) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #4 OverrideAllowedForHost /builds/worker/checkouts/gecko/security/manager/ssl/SSLServerCertVerification.cpp:351:12 (libxul.so+0x9b2ef40) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #5 mozilla::psm::AuthCertificateParseResults(unsigned long, nsTSubstring<char> const&, int, mozilla::OriginAttributes const&, nsCOMPtr<nsIX509Cert> const&, mozilla::pkix::Time, int, nsITransportSecurityInfo::OverridableErrorCategory&) /builds/worker/checkouts/gecko/security/manager/ssl/SSLServerCertVerification.cpp:675:17 (libxul.so+0x9b2ef40)
    #6 mozilla::psm::SSLServerCertVerificationJob::Run() /builds/worker/checkouts/gecko/security/manager/ssl/SSLServerCertVerification.cpp:830:28 (libxul.so+0x9b30138) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #7 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x393fb1f) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #8 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x3937344) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #9 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x393d584) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #10 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:329:5 (libxul.so+0x4445748) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    ...

  Location is heap block of size 72 at 0x721400072e70 allocated by main thread:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xd57d0) (BuildId: 0794e340c4fb72e2ab7979de0459a722ba26f315)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x15cc48) (BuildId: 0794e340c4fb72e2ab7979de0459a722ba26f315)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x38f7153) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #3 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:10082:44 (libxul.so+0x38f7153)
    #4 mozilla::xpcom::StaticModule::CreateInstance(nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:13419:10 (libxul.so+0x38f958a) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #5 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:189:46 (libxul.so+0x39037c9) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #6 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::detail::BaseMonitorAutoLock<mozilla::Monitor>>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:986:17 (libxul.so+0x39037c9)
    #7 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1175:10 (libxul.so+0x390442a) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #8 CallGetService /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:63:43 (libxul.so+0x3906d4b) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    #9 nsGetServiceByContractID::operator()(nsID const&, void**) const /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:240:21 (libxul.so+0x3906d4b)
    #10 assign_from_gs_contractid /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:871:7 (libxul.so+0x9b66ae9) (BuildId: 45043477fa18e1fd2025b66c74d1b44e1f2fcac7)
    ...
```

---

## Comment 1 by continuation@gmail.com
*2025-02-27T14:53:24Z*

[write](https://searchfox.org/mozilla-central/rev/80ae03d93e3fd5769b16f37719b610e359f8fc62/security/manager/ssl/nsSiteSecurityService.cpp#1009)
[read](https://searchfox.org/mozilla-central/rev/80ae03d93e3fd5769b16f37719b610e359f8fc62/security/manager/ssl/nsSiteSecurityService.cpp#768)

Looks like this is `nsSiteSecurityService::mUsePreloadList`. If I'm reading this right, it looks like it requires that the value of the preference `network.stricttransportsecurity.preloadlist` change.

---

## Comment 2 by dkeeler@mozilla.com
*2025-02-27T22:23:00Z*

This is almost certainly not a problem in practice, but it's definitely something we can and should fix.

---

## Comment 3 by dkeeler@mozilla.com
*2025-03-04T19:52:34Z*

Created attachment 9469785
Bug 1950780 - convert HSTS preload list prefs to static prefs r?nkulatova

---

## Comment 4 by pulsebot@bmo.tld
*2025-03-05T21:21:31Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/af89c644f9c7
convert HSTS preload list prefs to static prefs r=nkulatova

---

## Comment 5 by pulsebot@bmo.tld
*2025-03-06T02:44:35Z*

Backout by smolnar@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/5ccb6499154e
Backed out changeset af89c644f9c7 for causing xpc failures @ test_sts_preloadlist_selfdestruct.js CLOSED TREE

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2025-03-06T09:22:09Z*

Backed out for causing xpc failures @ test_sts_preloadlist_selfdestruct.js:
https://hg.mozilla.org/integration/autoland/rev/5ccb6499154e4b843632c8d9d38160ebf021a895

[Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&resultStatus=pending%2Crunning%2Ctestfailed%2Cbusted%2Cexception&revision=af89c644f9c78f728dcaac5fd7f3ada6a6fa66bc&selectedTaskRun=PvCiN5PkQXKNAa9XJcKDUw.0)
[Failure log](https://treeherder.mozilla.org/logviewer?job_id=497763461&repo=autoland)

```
[task 2025-03-06T02:28:41.363Z] 02:28:41     INFO -  >>>>>>>
[task 2025-03-06T02:28:41.363Z] 02:28:41     INFO -  (xpcshell/head.js) | test MAIN run_test pending (1)
[task 2025-03-06T02:28:41.363Z] 02:28:41     INFO -  TEST-PASS | security/manager/ssl/tests/unit/test_sts_preloadlist_selfdestruct.js | run_test - [run_test : 10] true == true
[task 2025-03-06T02:28:41.363Z] 02:28:41  WARNING -  TEST-UNEXPECTED-FAIL | security/manager/ssl/tests/unit/test_sts_preloadlist_selfdestruct.js | run_test - [run_test : 17] false == true
`````

---

## Comment 7 by pulsebot@bmo.tld
*2025-03-10T23:37:17Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/facd4f763eb1
convert HSTS preload list prefs to static prefs r=nkulatova

---

## Comment 8 by aryx.bugmail@gmx-topmail.de
*2025-03-11T09:09:03Z*

https://hg.mozilla.org/mozilla-central/rev/facd4f763eb1

---

## Comment 9 by release-mgmt-account-bot@mozilla.tld
*2025-03-11T12:01:50Z*

The patch landed in nightly and beta is affected.
:keeler, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox137` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 10 by dkeeler@mozilla.com
*2025-03-11T15:41:38Z*

I don't think this is important enough to uplift.

---
