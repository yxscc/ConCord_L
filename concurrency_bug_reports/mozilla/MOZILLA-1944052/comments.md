# Comments for MOZILLA-1944052

## Comment 0 by twsmith@mozilla.com
*2025-01-27T16:56:09Z*

Found with m-c 20250126-5e84ed5f3e13 (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build.

STR: 
- Launch browser and visit: http://albeebaby.com/

Or via site-scout:
```
$ pip install fuzzfetch site-scout --upgrade
$ fuzzfetch -t --fuzzing -n firefox
$ site-scout ./firefox/firefox --explore -u <url>
```

```
WARNING: ThreadSanitizer: data race (pid=128958)
  Read of size 8 at 0x72380009ed00 by main thread:
    #0 get /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:751:48 (libxul.so+0x553d60a) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #1 operator nsIURI * /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:759:33 (libxul.so+0x553d60a)
    #2 GetSheetURI /builds/worker/workspace/obj-build/dist/include/mozilla/StyleSheet.h:194:40 (libxul.so+0x553d60a)
    #3 mozilla::dom::LinkStyle::DoUpdateStyleSheet(mozilla::dom::Document*, mozilla::dom::ShadowRoot*, nsICSSLoaderObserver*, mozilla::dom::LinkStyle::ForceUpdate) /builds/worker/checkouts/gecko/dom/base/LinkStyle.cpp:273:39 (libxul.so+0x553d60a)
    #4 mozilla::dom::LinkStyle::UpdateStyleSheetInternal(mozilla::dom::Document*, mozilla::dom::ShadowRoot*, mozilla::dom::LinkStyle::ForceUpdate) /builds/worker/checkouts/gecko/dom/base/LinkStyle.cpp:193:10 (libxul.so+0x553d2a8) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #5 mozilla::dom::HTMLLinkElement::AfterSetAttr(int, nsAtom*, nsAttrValue const*, nsAttrValue const*, nsIPrincipal*, bool) /builds/worker/checkouts/gecko/dom/html/HTMLLinkElement.cpp:294:17 (libxul.so+0x71960fe) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #6 mozilla::dom::Element::SetAttrAndNotify(int, nsAtom*, nsAtom*, nsAttrValue const*, nsAttrValue&, nsIPrincipal*, unsigned char, bool, bool, bool, mozilla::dom::Document*, mozAutoDocUpdate const&) /builds/worker/checkouts/gecko/dom/base/Element.cpp:2990:5 (libxul.so+0x54ee665) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #7 mozilla::dom::Element::SetAttr(int, nsAtom*, nsAtom*, nsTSubstring<char16_t> const&, nsIPrincipal*, bool) /builds/worker/checkouts/gecko/dom/base/Element.cpp:2846:10 (libxul.so+0x54e8e21) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #8 mozilla::dom::Element::SetAttribute(nsTSubstring<char16_t> const&, mozilla::dom::TrustedHTMLOrTrustedScriptOrTrustedScriptURLOrString const&, nsIPrincipal*, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/base/Element.cpp:1715:14 (libxul.so+0x54e9b7a) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #9 mozilla::dom::Element_Binding::setAttribute(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/./ElementBinding.cpp:2597:24 (libxul.so+0x654871a) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #10 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:3290:13 (libxul.so+0x6821a89) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    ...

  Previous write of size 8 at 0x72380009ed00 by thread T32:
    #0 assign_assuming_AddRef /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:318:13 (libxul.so+0x9011d7e) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #1 assign_with_AddRef /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:813:3 (libxul.so+0x9011d7e)
    #2 operator= /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:591:5 (libxul.so+0x9011d7e)
    #3 SetURIs /builds/worker/workspace/obj-build/dist/include/mozilla/StyleSheetInlines.h:23:18 (libxul.so+0x9011d7e)
    #4 mozilla::css::SheetLoadData::VerifySheetReadyToParse(nsresult, nsTSubstring<char> const&, nsTSubstring<char> const&, nsIChannel*, nsIURI*, nsIPrincipal*) /builds/worker/checkouts/gecko/layout/style/Loader.cpp:881:11 (libxul.so+0x9011d7e)
    #5 mozilla::css::StreamLoader::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/layout/style/StreamLoader.cpp:159:26 (libxul.so+0x903996a) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #6 mozilla::css::StreamLoader::OnDataFinished(nsresult) /builds/worker/checkouts/gecko/layout/style/StreamLoader.cpp:248:12 (libxul.so+0x903a182) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #7 mozilla::net::InterceptFailedOnStop::OnDataFinished(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/HttpBaseChannel.cpp:1467:22 (libxul.so+0x3d3776f) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #8 mozilla::net::nsHTTPCompressConv::OnDataFinished(nsresult) /builds/worker/checkouts/gecko/netwerk/streamconv/converters/nsHTTPCompressConv.cpp:981:22 (libxul.so+0x3baa099) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #9 mozilla::net::HttpChannelChild::SendOnDataFinished(nsresult const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/HttpChannelChild.cpp:850:25 (libxul.so+0x3d5eb43) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #10 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/HttpChannelChild.cpp:922:17 (libxul.so+0x3da8caf) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    ...

  Location is heap block of size 224 at 0x72380009ed00 allocated by main thread:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xd46a0) (BuildId: 788dff941360838280731d73501faac9916e7a0d)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x15bb18) (BuildId: 788dff941360838280731d73501faac9916e7a0d)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x903b7d3) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #3 mozilla::StyleSheet::StyleSheet(mozilla::css::SheetParsingMode, mozilla::CORSMode, mozilla::dom::SRIMetadata const&) /builds/worker/checkouts/gecko/layout/style/StyleSheet.cpp:43:14 (libxul.so+0x903b7d3)
    #4 MakeRefPtr<mozilla::StyleSheet, mozilla::css::SheetParsingMode &, mozilla::CORSMode &, mozilla::dom::SRIMetadata &> /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:631:19 (libxul.so+0x9013509) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #5 mozilla::css::Loader::CreateSheet(nsIURI*, nsIContent*, nsIPrincipal*, mozilla::css::SheetParsingMode, mozilla::CORSMode, mozilla::Encoding const*, nsTSubstring<char16_t> const&, bool, mozilla::css::StylePreloadKind) /builds/worker/checkouts/gecko/layout/style/Loader.cpp:1070:16 (libxul.so+0x9013509)
    #6 CreateSheet /builds/worker/workspace/obj-build/dist/include/mozilla/css/Loader.h:543:12 (libxul.so+0x9019e60) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #7 mozilla::css::Loader::LoadStyleLink(mozilla::dom::LinkStyle::SheetInfo const&, nsICSSLoaderObserver*) /builds/worker/checkouts/gecko/layout/style/Loader.cpp:2046:42 (libxul.so+0x9019e60)
    #8 mozilla::dom::LinkStyle::DoUpdateStyleSheet(mozilla::dom::Document*, mozilla::dom::ShadowRoot*, nsICSSLoaderObserver*, mozilla::dom::LinkStyle::ForceUpdate) /builds/worker/checkouts/gecko/dom/base/LinkStyle.cpp:339:42 (libxul.so+0x553d90d) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #9 mozilla::dom::LinkStyle::UpdateStyleSheetInternal(mozilla::dom::Document*, mozilla::dom::ShadowRoot*, mozilla::dom::LinkStyle::ForceUpdate) /builds/worker/checkouts/gecko/dom/base/LinkStyle.cpp:193:10 (libxul.so+0x553d2a8) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #10 mozilla::dom::HTMLLinkElement::AfterSetAttr(int, nsAtom*, nsAttrValue const*, nsAttrValue const*, nsIPrincipal*, bool) /builds/worker/checkouts/gecko/dom/html/HTMLLinkElement.cpp:294:17 (libxul.so+0x71960fe) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    ...

  Thread T32 'StreamTrans #3' (tid=129067, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xd6201) (BuildId: 788dff941360838280731d73501faac9916e7a0d)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x423ce) (BuildId: defdc956e962e95cfc7e3fdde0f7a4a719831def)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x376d4) (BuildId: defdc956e962e95cfc7e3fdde0f7a4a719831def)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:20 (libxul.so+0x364f507) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:606:22 (libxul.so+0x3656fce) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x365e7cc) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:168:10 (libxul.so+0x3659c69) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:218:17 (libxul.so+0x3659c69)
    #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:494:3 (libxul.so+0x365b6c3) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x365b6c3)
    #10 Dispatch /builds/worker/checkouts/gecko/netwerk/base/nsStreamTransportService.cpp:298:16 (libxul.so+0x38b8255) (BuildId: 719c71d72c43afa7e83d2b6c44b864010b29a21c)
    ...
```

---

## Comment 1 by emilio@crisal.io
*2025-02-03T13:22:04Z*

This is the OnDataAvailable code-path afaict.

It's racing with this read: https://searchfox.org/mozilla-central/rev/b1662b447f306e6554647914090d4b73ac8e1664/dom/base/LinkStyle.cpp#273

But that said:

 * Seems to me that check should really be checking the original rather than the final uri, as that's what we're going to try to load. It seems that could cause some poorer performance if redirects are involved.
 * That URI should really be set on the main thread, rather than from the stream loader, as it doesn't depend on the channel.

I think those two changes would fix this race. WDYT sunil?

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2025-02-04T17:43:39Z*

Set release status flags based on info from the regressing bug 1849720

---

## Comment 3 by smayya@mozilla.com
*2025-02-18T10:00:18Z*

(In reply to Emilio Cobos Álvarez (:emilio) from comment #1)
> This is the OnDataAvailable code-path afaict.
> 
> It's racing with this read: https://searchfox.org/mozilla-central/rev/b1662b447f306e6554647914090d4b73ac8e1664/dom/base/LinkStyle.cpp#273
> 
> But that said:
> 
>  * Seems to me that check should really be checking the original rather than the final uri, as that's what we're going to try to load. It seems that could cause some poorer performance if redirects are involved.
>  * That URI should really be set on the main thread, rather than from the stream loader, as it doesn't depend on the channel.
> 
> I think those two changes would fix this race. WDYT sunil?

Sorry for the delay Emilio
This should fix the race. We dont have to set these in the main thread OnStopRequest path (or OnDataFinished OMT).
We can set these in the main thread StreamLoader::OnStartRequest after fetching the mFinalChannelUri [here](https://searchfox.org/mozilla-central/rev/a80b3969c6d78ac5ba2552a5bce5e5c7a74f3a9b/layout/style/StreamLoader.cpp#65). 

Let me know if you want me to make these changes.

---

## Comment 4 by emilio@crisal.io
*2025-02-18T11:45:46Z*

Created attachment 9466809
Bug 1944052 - Set stylesheet metadata on OnStartRequest. r=sunil,#style

---

## Comment 5 by pulsebot@bmo.tld
*2025-02-20T16:55:55Z*

Pushed by ealvarez@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2a7e109a4e46
Set stylesheet metadata on OnStartRequest. r=dshin

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2025-02-21T10:37:48Z*

https://hg.mozilla.org/mozilla-central/rev/2a7e109a4e46

---

## Comment 7 by emilio@crisal.io
*2025-02-21T12:41:52Z*

Ah, this was turned on in bug 1914808...

---

## Comment 8 by emilio@crisal.io
*2025-02-21T12:43:28Z*

Comment on attachment 9466809
Bug 1944052 - Set stylesheet metadata on OnStartRequest. r=sunil,#style

### Beta/Release Uplift Approval Request
* **User impact if declined/Reason for urgency**: Fixes race.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: none
* **Risk to taking this patch**: Medium
* **Why is the change risky/not risky? (and alternatives if risky)**: The patch is non-trivial but this code is generally well tested / exercised. The race is rather edge casey (needs content JS to trigger a URL read).
* **String changes made/needed**: none
* **Is Android affected?**: Yes

---

## Comment 9 by dmeehan@mozilla.com
*2025-02-21T17:44:31Z*

Comment on attachment 9466809
Bug 1944052 - Set stylesheet metadata on OnStartRequest. r=sunil,#style

Approved for 136.0 RC1

---

## Comment 10 by pulsebot@bmo.tld
*2025-02-21T17:45:17Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/1a6a721d88ed

---
