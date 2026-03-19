# Comments for MOZILLA-1931948

## Comment 0 by twsmith@mozilla.com
*2024-11-18T19:30:41Z*

Found with m-c 20241115-f918befd4231 (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build.

STR: 
- Launch browser and visit site

This issue was triggered by visiting `http://certificates.starfieldtech.com/images/trust_logo.gif`.

```
WARNING: ThreadSanitizer: data race (pid=153210)
  Read of size 4 at 0x724c00113b78 by thread T66:
    #0 operator unsigned long /builds/worker/checkouts/gecko/xpcom/string/nsTStringRepr.h:96:59 (libxul.so+0x34907a4) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #1 nsTSubstring<char>::Assign(nsTSubstring<char> const&, std::nothrow_t const&) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:489:8 (libxul.so+0x34907a4)
    #2 nsTSubstring<char>::Assign(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:474:8 (libxul.so+0x34903c5) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #3 nsTString /builds/worker/workspace/obj-build/dist/include/nsTString.h:91:11 (libxul.so+0x38d090d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #4 emplace<const nsTString<char> &> /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:1015:39 (libxul.so+0x38d090d)
    #5 mozilla::Maybe<nsTString<char>>& mozilla::Maybe<nsTString<char>>::operator=<nsTString<char>, true>(mozilla::Maybe<nsTString<char>> const&) /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:433:9 (libxul.so+0x38d090d)
    #6 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:194:3 (libxul.so+0x38c9cb5) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #7 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:363:55 (libxul.so+0x38c9cb5)
    #8 SetOriginHost /builds/worker/checkouts/gecko/netwerk/dns/DNSPacket.h:70:67 (libxul.so+0x38c9cb5)
    #9 mozilla::net::TRR::On200Response(nsIChannel*) /builds/worker/checkouts/gecko/netwerk/dns/TRR.cpp:951:29 (libxul.so+0x38c9cb5)
    #10 mozilla::net::TRR::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/dns/TRR.cpp:1087:12 (libxul.so+0x38ca5b6) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #11 non-virtual thunk to mozilla::net::TRR::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/dns/TRR.cpp (libxul.so+0x38cacb7) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #12 mozilla::net::TRRServiceChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp:1235:16 (libxul.so+0x3d62cbc) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #13 non-virtual thunk to mozilla::net::TRRServiceChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp (libxul.so+0x3d62e9a) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #14 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:704:15 (libxul.so+0x37d279c) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #15 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:416:21 (libxul.so+0x37d18cc) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #16 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0x37d2b49) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #17 operator() /builds/worker/checkouts/gecko/xpcom/io/nsPipe3.cpp:73:47 (libxul.so+0x359be91) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #18 already_AddRefed<mozilla::CancelableRunnable> NS_NewCancelableRunnableFunction<CallbackHolder::CallbackHolder(nsIAsyncOutputStream*, nsIOutputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()>(char const*, CallbackHolder::CallbackHolder(nsIAsyncOutputStream*, nsIOutputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()&&)::FuncCancelableRunnable::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:636:9 (libxul.so+0x359be91)
    #19 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35ecc5d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #20 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35f2f14) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #21 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:329:5 (libxul.so+0x40e1f69) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #22 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4060448) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #23 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4060448)
    #24 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4060448)
    #25 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35e8813) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #26 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: caeed87ada6c6114eb0e5c9ab33d708090bb4fb8)

  Previous write of size 4 at 0x724c00113b78 by main thread (mutexes: write M0, write M1):
    #0 SetData /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.h:1284:31 (libxul.so+0x349b2ea) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #1 nsTSubstring<char>::AssignOwned(nsTSubstring<char>&&) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:543:3 (libxul.so+0x349b2ea)
    #2 nsTSubstring<char>::Assign(nsTSubstring<char>&&, std::nothrow_t const&) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:559:5 (libxul.so+0x3490b54) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #3 nsTSubstring<char>::Assign(nsTSubstring<char>&&) /builds/worker/checkouts/gecko/xpcom/string/nsTSubstring.cpp:524:8 (libxul.so+0x3490465) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #4 operator= /builds/worker/workspace/obj-build/dist/include/nsTString.h:127:11 (libxul.so+0x34e6f2f) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #5 mozilla::Maybe<nsTString<char>>& mozilla::Maybe<nsTString<char>>::operator=<nsTDependentSubstring<char>, true>(mozilla::Maybe<nsTDependentSubstring<char>>&&) /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:450:15 (libxul.so+0x34e6f2f)
    #6 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:195:3 (libxul.so+0x38ea308) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #7 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:363:55 (libxul.so+0x38ea308)
    #8 nsHostResolver::ResolveHost(nsTSubstring<char> const&, nsTSubstring<char> const&, int, unsigned short, mozilla::OriginAttributes const&, nsIDNSService::DNSFlags, unsigned short, nsResolveHostCallback*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:617:28 (libxul.so+0x38ea308)
    #9 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1091:13 (libxul.so+0x38e9328) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #10 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1161:10 (libxul.so+0x38ebaf5) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #11 non-virtual thunk to nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x38ebaf5)
    #12 mozilla::net::HTTPSRecordResolver::FetchHTTPSRRInternal(nsIEventTarget*, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/protocol/http/HTTPSRecordResolver.cpp:60:22 (libxul.so+0x3c60173) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #13 mozilla::net::nsHttpTransaction::Init(unsigned int, mozilla::net::nsHttpConnectionInfo*, mozilla::net::nsHttpRequestHead*, nsIInputStream*, unsigned long, bool, nsIEventTarget*, nsIInterfaceRequestor*, nsITransportEventSink*, unsigned long, mozilla::net::HttpTrafficCategory, nsIRequestContext*, mozilla::net::ClassOfService, unsigned int, bool, unsigned long, std::function<void (mozilla::net::TransactionObserverResult&&)>&&, std::function<nsresult (unsigned int, nsTSubstring<char> const&, nsTSubstring<char> const&, mozilla::net::HttpTransactionShell*)>&&, mozilla::net::HttpTransactionShell*, unsigned int) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:382:23 (libxul.so+0x3e0cf33) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #14 non-virtual thunk to mozilla::net::nsHttpTransaction::Init(unsigned int, mozilla::net::nsHttpConnectionInfo*, mozilla::net::nsHttpRequestHead*, nsIInputStream*, unsigned long, bool, nsIEventTarget*, nsIInterfaceRequestor*, nsITransportEventSink*, unsigned long, mozilla::net::HttpTrafficCategory, nsIRequestContext*, mozilla::net::ClassOfService, unsigned int, bool, unsigned long, std::function<void (mozilla::net::TransactionObserverResult&&)>&&, std::function<nsresult (unsigned int, nsTSubstring<char> const&, nsTSubstring<char> const&, mozilla::net::HttpTransactionShell*)>&&, mozilla::net::HttpTransactionShell*, unsigned int) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp (libxul.so+0x3e0d609) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #15 mozilla::net::nsHttpChannel::InitTransaction() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1830:22 (libxul.so+0x3d94368) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #16 mozilla::net::nsHttpChannel::DispatchTransaction(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1335:17 (libxul.so+0x3d93903) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #17 DoConnectActual /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1328:10 (libxul.so+0x3d9238f) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #18 mozilla::net::nsHttpChannel::DoConnect(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1315:10 (libxul.so+0x3d9238f)
    #19 mozilla::net::nsHttpChannel::ContinueConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1277:17 (libxul.so+0x3d907bd) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #20 mozilla::net::nsHttpChannel::TriggerNetwork() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:10512:10 (libxul.so+0x3d9198e) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #21 mozilla::net::nsHttpChannel::ConnectOnTailUnblock() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1205:10 (libxul.so+0x3d8fd98) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #22 mozilla::net::nsHttpChannel::Connect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1147:10 (libxul.so+0x3d8ed03) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #23 operator()<mozilla::net::nsHttpChannel> /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:976:60 (libxul.so+0x3dfd00d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #24 std::_Function_handler<nsresult (mozilla::net::nsHttpChannel*), mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult, bool)::$_0>::_M_invoke(std::_Any_data const&, mozilla::net::nsHttpChannel*&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:282:9 (libxul.so+0x3dfd00d)
    #25 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x3d896a7) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #26 mozilla::net::nsHttpChannel::CallOrWaitForResume(std::function<nsresult (mozilla::net::nsHttpChannel*)> const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:10046:10 (libxul.so+0x3d896a7)
    #27 mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:976:10 (libxul.so+0x3d8b8e8) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #28 mozilla::net::nsHttpChannel::MaybeUseHTTPSRRForUpgrade(bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x3d8c0b3) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #29 mozilla::net::nsHttpChannel::OnBeforeConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:732:10 (libxul.so+0x3d8a938) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #30 operator()<mozilla::net::nsHttpChannel> /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:546:37 (libxul.so+0x3dfc91d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #31 std::_Function_handler<nsresult (mozilla::net::nsHttpChannel*), mozilla::net::nsHttpChannel::ContinuePrepareToConnect()::$_0>::_M_invoke(std::_Any_data const&, mozilla::net::nsHttpChannel*&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:282:9 (libxul.so+0x3dfc91d)
    #32 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x3d896a7) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #33 mozilla::net::nsHttpChannel::CallOrWaitForResume(std::function<nsresult (mozilla::net::nsHttpChannel*)> const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:10046:10 (libxul.so+0x3d896a7)
    #34 ContinuePrepareToConnect /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:545:10 (libxul.so+0x3d894d2) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #35 mozilla::net::nsHttpChannel::PrepareToConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:538:10 (libxul.so+0x3d894d2)
    #36 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7137:46 (libxul.so+0x3e0025d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #37 std::_Function_handler<nsresult (mozilla::net::nsHttpChannel*), mozilla::net::nsHttpChannel::BeginConnect()::$_0>::_M_invoke(std::_Any_data const&, mozilla::net::nsHttpChannel*&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:282:9 (libxul.so+0x3e0025d)
    #38 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x3d896a7) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #39 mozilla::net::nsHttpChannel::CallOrWaitForResume(std::function<nsresult (mozilla::net::nsHttpChannel*)> const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:10046:10 (libxul.so+0x3d896a7)
    #40 mozilla::net::nsHttpChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7136:8 (libxul.so+0x3db2f43) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #41 mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7492:10 (libxul.so+0x3db6ca6) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #42 non-virtual thunk to mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x3db6f5c) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #43 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:412:18 (libxul.so+0x38495ab) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #44 Run /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:273:20 (libxul.so+0x3844f3b) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #45 operator() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:255:14 (libxul.so+0x3844f3b)
    #46 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool)::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:282:9 (libxul.so+0x3844f3b)
    #47 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x37fea73) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #48 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:606:10 (libxul.so+0x37fea73)
    #49 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:516:14 (libxul.so+0x37fe663) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #50 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:492:19 (libxul.so+0x37fe256) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #51 mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:264:33 (libxul.so+0x3806913) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #52 mozilla::net::nsProtocolProxyService::AsyncResolveInternal(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsICancelable**, bool, nsISerialEventTarget*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1612:15 (libxul.so+0x38059c7) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #53 mozilla::net::nsProtocolProxyService::AsyncResolve2(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsISerialEventTarget*, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1630:10 (libxul.so+0x3806992) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #54 mozilla::net::nsHttpChannel::ResolveProxy() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3665:16 (libxul.so+0x3da31d4) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #55 mozilla::net::nsHttpChannel::MaybeResolveProxyAndBeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6783:25 (libxul.so+0x3db0cb2) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #56 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6751:20 (libxul.so+0x3e00121) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #57 std::_Function_handler<void (), mozilla::net::nsHttpChannel::AsyncOpenFinal(mozilla::TimeStamp)::$_0>::_M_invoke(std::_Any_data const&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:297:2 (libxul.so+0x3e00121)
    #58 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x3fa1ac4) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #59 Exec /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:529:23 (libxul.so+0x3fa1ac4)
    #60 CompleteClassification /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:753:20 (libxul.so+0x3fa1ac4)
    #61 operator() /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:910:38 (libxul.so+0x3fa1ac4)
    #62 mozilla::detail::RunnableFunction<mozilla::net::AsyncUrlChannelClassifier::CheckChannel(nsIChannel*, std::function<void ()>&&)::$_0::operator()() const::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:548:5 (libxul.so+0x3fa1ac4)
    #63 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:618:16 (libxul.so+0x35d6752) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #64 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:945:26 (libxul.so+0x35cb243) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #65 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:768:15 (libxul.so+0x35c9a86) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #66 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:554:36 (libxul.so+0x35c9dbf) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #67 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:271:37 (libxul.so+0x35d95c7) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #68 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x35d95c7)
    #69 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1155:16 (libxul.so+0x35ec9ed) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #70 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35f2f14) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #71 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x40e1646) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #72 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4060448) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #73 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4060448)
    #74 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4060448)
    #75 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8934033) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #76 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:469:33 (libxul.so+0x8a2171c) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #77 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x97da842) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #78 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5791:22 (libxul.so+0x9913782) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #79 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6031:8 (libxul.so+0x991441b) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #80 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6104:21 (libxul.so+0x9914c6d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #81 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:50:12 (libxul.so+0x99256f2) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #82 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:232:22 (firefox-bin+0x1517d6) (BuildId: 6cbef01a0172ef4130df5cc1aa9d2be1dc0ac7c4)
    #83 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:464:16 (firefox-bin+0x1517d6)

  Location is heap block of size 400 at 0x724c00113a00 allocated by thread T7:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xd15bc) (BuildId: 6cbef01a0172ef4130df5cc1aa9d2be1dc0ac7c4)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x153748) (BuildId: 6cbef01a0172ef4130df5cc1aa9d2be1dc0ac7c4)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x38f3305) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #3 nsHostResolver::InitRecord(nsHostKey const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:439:10 (libxul.so+0x38f3305)
    #4 operator() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:608:56 (libxul.so+0x38ea13b) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #5 OrInsertWith<(lambda at /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:608:43)> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:733:23 (libxul.so+0x38ea13b)
    #6 operator()<nsBaseHashtable<nsGenericHashKey<nsHostKey>, RefPtr<nsHostRecord>, nsHostRecord *, nsDefaultConverter<RefPtr<nsHostRecord>, nsHostRecord *> >::EntryHandle> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:430:26 (libxul.so+0x38ea13b)
    #7 operator()<nsTHashtable<nsBaseHashtableET<nsGenericHashKey<nsHostKey>, RefPtr<nsHostRecord> > >::EntryHandle> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:843:18 (libxul.so+0x38ea13b)
    #8 operator()<PLDHashTable::EntryHandle> /builds/worker/workspace/obj-build/dist/include/nsTHashtable.h:438:18 (libxul.so+0x38ea13b)
    #9 WithEntryHandle<(lambda at /builds/worker/workspace/obj-build/dist/include/nsTHashtable.h:437:9)> /builds/worker/workspace/obj-build/dist/include/PLDHashTable.h:605:12 (libxul.so+0x38ea13b)
    #10 WithEntryHandle<(lambda at /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:842:15)> /builds/worker/workspace/obj-build/dist/include/nsTHashtable.h:435:25 (libxul.so+0x38ea13b)
    #11 WithEntryHandle<(lambda at /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:429:34)> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:841:18 (libxul.so+0x38ea13b)
    #12 LookupOrInsertWith<(lambda at /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:608:43)> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:429:12 (libxul.so+0x38ea13b)
    #13 nsHostResolver::ResolveHost(nsTSubstring<char> const&, nsTSubstring<char> const&, int, unsigned short, mozilla::OriginAttributes const&, nsIDNSService::DNSFlags, unsigned short, nsResolveHostCallback*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:608:19 (libxul.so+0x38ea13b)
    #14 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1091:13 (libxul.so+0x38e9328) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #15 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1161:10 (libxul.so+0x38ebaf5) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #16 non-virtual thunk to nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x38ebaf5)
    #17 mozilla::net::HTTPSRecordResolver::FetchHTTPSRRInternal(nsIEventTarget*, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/protocol/http/HTTPSRecordResolver.cpp:60:22 (libxul.so+0x3c60173) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #18 mozilla::net::SpeculativeTransaction::FetchHTTPSRR() /builds/worker/checkouts/gecko/netwerk/protocol/http/SpeculativeTransaction.cpp:42:28 (libxul.so+0x3d5546a) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #19 mozilla::net::nsHttpConnectionMgr::DoSpeculativeConnectionInternal(mozilla::net::ConnectionEntry*, mozilla::net::SpeculativeTransaction*, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:3584:7 (libxul.so+0x3def98f) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #20 mozilla::net::nsHttpConnectionMgr::DoSpeculativeConnection(mozilla::net::SpeculativeTransaction*, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:3565:3 (libxul.so+0x3def856) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #21 mozilla::net::nsHttpConnectionMgr::OnMsgSpeculativeConnect(int, mozilla::net::ARefBase*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:3667:3 (libxul.so+0x3de2096) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #22 operator()<int &, RefPtr<mozilla::net::ARefBase> &> /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:358:14 (libxul.so+0x3df9ee8) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #23 mozilla::net::ConnEvent::Run() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:216:5 (libxul.so+0x3df9ee8)
    #24 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35ecc5d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #25 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35f2f14) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #26 mozilla::net::nsSocketTransportService::Run() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:1211:11 (libxul.so+0x3827f4c) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #27 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x3829dc9) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #28 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35ecc5d) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #29 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35f2f14) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #30 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40e1eae) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #31 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4060448) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #32 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4060448)
    #33 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4060448)
    #34 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35e8813) (BuildId: 92299cc229d80e5f9105394e354001b569495346)
    #35 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: caeed87ada6c6114eb0e5c9ab33d708090bb4fb8)
```

---

## Comment 1 by twsmith@mozilla.com
*2024-11-18T19:32:24Z*

Created attachment 9438384
full-tsan-log.txt

---

## Comment 2 by valentin.gosu@gmail.com
*2024-11-19T12:24:03Z*

This condition can only be reached if `network.dns.port_prefixed_qname_https_rr` is true _AND_ accessing a website on a non-default port.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2024-11-19T12:42:52Z*

Set release status flags based on info from the regressing bug 1860038

---

## Comment 4 by valentin.gosu@gmail.com
*2024-11-19T12:46:45Z*

Created attachment 9438522
Bug 1931948 - Annotate TypeHostRecord::mResultsLock r=#necko

---

## Comment 5 by pulsebot@bmo.tld
*2024-11-21T09:29:54Z*

Pushed by valentin.gosu@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/7501ef14cc76
Annotate TypeHostRecord::mResultsLock r=necko-reviewers,kershaw

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2024-11-21T16:47:07Z*

https://hg.mozilla.org/mozilla-central/rev/7501ef14cc76

---

## Comment 7 by bmaris@mozilla.com
*2024-11-28T13:34:24Z*

I tried to reproduce the issue here to get the same data race or similar to the one from comment 0 but unfortunately if I used a VM (Ubuntu 22.04) and a physical machine with Ubuntu 24.04 the build will shut down automatically after being displayed at startup with the data race `crash annotation graphics critical error` in terminal.
I used another physical machine with 22.04 and fortunately the build does not close but using the steps from comment 0 I get no data in terminal after loading the URL, it just redirects to a login page for sso.secureserver.net and that's it. The build I am using is the one from comment 0 and was downloaded using fuzzfetch with --fuzzing and --tsan 

Do you know if maybe I might be missing some extra steps in trying to reproduce?

---

## Comment 8 by valentin.gosu@gmail.com
*2024-11-28T14:03:53Z*

Created attachment 9440504
log-lock-inver.txt

I'm also getting that error (every 2 out of 3 times)

See the logs I attached.
I think this warrants a different bug, if it's not filed already.

---

## Comment 9 by valentin.gosu@gmail.com
*2024-11-28T14:05:36Z*

> Do you know if maybe I might be missing some extra steps in trying to reproduce?

No, I think getting the redirect to sso.secureserver.net without a crash is the expected behaviour.

---

## Comment 10 by bmaris@mozilla.com
*2024-11-29T12:12:39Z*

I was using an old build, the one from comment 0 in order to reproduce the initial issue with similar logs but unfortunately I either got the same error as in comment 8 or the build just opens, website is opened and no logs are recorded. I tried today on 3 more machines with the same outcome.
Based on the above QA can't verify that this issue is fixed or not since we were unable to reproduce the initial issue in the first place thus I'll drop the qa-verify+ flag.

---
