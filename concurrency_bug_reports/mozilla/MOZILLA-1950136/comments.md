# Comments for MOZILLA-1950136

## Comment 0 by jschwartzentruber@mozilla.com
*2025-02-24T16:07:15Z*

Found with m-c 20250224-f75c525bb393 (--enable-thread-sanitizer)

This was found by simply launching the build headless in docker ubuntu:18.04. ~~It doesn't repro for me in ubuntu 20.04 or debian 12.~~

STR:

    $ docker run --rm -it ubuntu:18.04
    # apt update
    # apt install --no-install-recommends -yy ca-certificates curl libasound2 libgtk-3-0 libx11-xcb1 xz-utils
    # curl -LsSf https://astral.sh/uv/install.sh | sh
    # exec bash
    # uv tool run fuzzfetch --tsan -n firefox --build f75c525bb393
    # uv tool run ffpuppet ./firefox/firefox --display headless -d

Note that this is intermittent, and I had to kill/restart the final command a few times to repro (3-5 times, it should take <10s)
```
WARNING: ThreadSanitizer: data race (pid=4937)                                                                                                                                                                                                                                     Write of size 8 at 0x722400224040 by thread T112:                                                                                                                                                                                                                              
    #0 realloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:699:5 (firefox-bin+0xd5bda) (BuildId: d50df6df846571baa916f0b76616658560df6d36)                                                                                              #1 __libc_dynarray_emplace_enlarge <null> (libc.so.6+0x9d348) (BuildId: f7307432a8b162377e77a182b6cc2e53d771ec4b)                                                                                                                                                            
    #2 mozilla::net::ResolveHTTPSRecord(nsTSubstring<char> const&, nsIDNSService::DNSFlags, mozilla::Variant<mozilla::Nothing, CopyableTArray<nsTString<char>>, CopyableTArray<mozilla::net::SVCB>>&, unsigned int&) /builds/worker/checkouts/gecko/netwerk/dns/GetAddrInfo.cpp:5
09:10 (libxul.so+0x3bf237a) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                                                                                                  
    #3 nsHostResolver::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1849:25 (libxul.so+0x3c43570) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                              
    #4 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x37f1809) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                #5 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x37f1809)                
    #6 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x37f1809)                           
    #7 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x37f1809)             
    #8 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x37f1809)                    
    #9 apply<FdWatcher, void (FdWatcher::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1083:12 (libxul.so+0x37f1809)                                                                                                                                     
    #10 mozilla::detail::RunnableMethodImpl<nsUpdateProcessor*, void (nsUpdateProcessor::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1134:13 (libxul.so+0x37f1809)                                              
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x393966f) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                       
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x3930e94) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                      
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x39370d4) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                    
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x443f7ce) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                   
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x43bb7a8) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                        
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x43bb7a8)                                                                                                                                                              
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x43bb7a8)                                                                                                                                                      
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x392cb00) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                   
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4b0c8) (BuildId: 210b04cf8f3498ab9c7702c7f80ec812ef66f8f9)                                                                                                               
                                                                                                                                                                                                                                                                                 
  Previous write of size 8 at 0x722400224040 by thread T106:                                                                                                                                                                                                                     
    #0 realloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:699:5 (firefox-bin+0xd5bda) (BuildId: d50df6df846571baa916f0b76616658560df6d36)                                                                                          
    #1 __libc_dynarray_emplace_enlarge <null> (libc.so.6+0x9d348) (BuildId: f7307432a8b162377e77a182b6cc2e53d771ec4b)                                                                                                                                                            
    #2 mozilla::net::ResolveHTTPSRecord(nsTSubstring<char> const&, nsIDNSService::DNSFlags, mozilla::Variant<mozilla::Nothing, CopyableTArray<nsTString<char>>, CopyableTArray<mozilla::net::SVCB>>&, unsigned int&) /builds/worker/checkouts/gecko/netwerk/dns/GetAddrInfo.cpp:5
09:10 (libxul.so+0x3bf237a) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                                                                                                  
    #3 nsHostResolver::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1849:25 (libxul.so+0x3c43570) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                              
    #4 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x37f1809) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                            
    #5 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x37f1809)                
    #6 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x37f1809)                           
    #7 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x37f1809)             
    #8 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x37f1809)                    
    #9 apply<FdWatcher, void (FdWatcher::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1083:12 (libxul.so+0x37f1809)                                                                                                                                     
    #10 mozilla::detail::RunnableMethodImpl<nsUpdateProcessor*, void (nsUpdateProcessor::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1134:13 (libxul.so+0x37f1809)
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x393966f) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                       
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x3930e94) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                      
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x39370d4) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                    
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x443f7ce) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                   
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x43bb7a8) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                        
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x43bb7a8)                                                                                                                                                              
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x43bb7a8)                                                                                                                                                      
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x392cb00) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                   
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4b0c8) (BuildId: 210b04cf8f3498ab9c7702c7f80ec812ef66f8f9)                                                                                                               
                                                                                                                                                                                                                                                                                 
  Thread T112 'DNS Res~ver #14' (tid=5245, running) created by main thread at:                                                                                                                                                                                                   
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xd7331) (BuildId: d50df6df846571baa916f0b76616658560df6d36)                                                                                      #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x423ce) (BuildId: 210b04cf8f3498ab9c7702c7f80ec812ef66f8f9)                                                                                                       
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x376d4) (BuildId: 210b04cf8f3498ab9c7702c7f80ec812ef66f8f9)                                                                                                        
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:20 (libxul.so+0x392e2a7) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                      
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:619:22 (libxul.so+0x3935d4e) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)        
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x393d53c) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6
597433)
    #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:168:10 (libxul.so+0x39389e9) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                         
    #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:218:17 (libxul.so+0x39389e9)                                                                                                            
    #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:494:3 (libxul.so+0x393a443) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                    
    #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x393a443)                                                                                              
    #10 Dispatch /builds/worker/workspace/obj-build/dist/include/nsIEventTarget.h:38:14 (libxul.so+0x3c42afc) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                
    #11 nsHostResolver::ConditionallyCreateThread(nsHostRecord*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:878:27 (libxul.so+0x3c42afc)                                                                                                                      
    #12 nsHostResolver::NativeLookup(nsHostRecord*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1045:17 (libxul.so+0x3c44492) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                       
    #13 nsHostResolver::NameLookup(nsHostRecord*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1211:10 (libxul.so+0x3c42663) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                         
    #14 nsHostResolver::ResolveHost(nsTSubstring<char> const&, nsTSubstring<char> const&, int, unsigned short, mozilla::OriginAttributes const&, nsIDNSService::DNSFlags, unsigned short, nsResolveHostCallback*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:6
36:14 (libxul.so+0x3c37194) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                                                                                                  
    #15 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSServic
e2.cpp:1055:13 (libxul.so+0x3c358d5) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                                                                                                                                                                                         
    #16 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1125:10 (libxul.so+0x3c38105) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)                            
    #17 non-virtual thunk to nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkout
s/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x3c38105)
    #18 mozilla::dom::HTMLDNSPrefetch::Prefetch(nsTSubstring<char16_t> const&, bool, mozilla::OriginAttributes const&, nsIDNSService::DNSFlags) /builds/worker/checkouts/gecko/dom/html/HTMLDNSPrefetch.cpp:259:28 (libxul.so+0x7398018) (BuildId: 8a8dd12ab9d39e9578361c7793320d
f9a6597433)
    #19 mozilla::net::NeckoParent::RecvHTMLDNSPrefetch(nsTSubstring<char16_t> const&, bool const&, mozilla::OriginAttributes const&, nsIDNSService::DNSFlags const&) /builds/worker/checkouts/gecko/netwerk/ipc/NeckoParent.cpp:508:3 (libxul.so+0x4240f20) (BuildId: 8a8dd12ab9d
39e9578361c7793320df9a6597433)
    #20 mozilla::net::PNeckoParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PNeckoParent.cpp:2275:79 (libxul.so+0x42affb4) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #21 mozilla::dom::PContentParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentParent.cpp:6738:32 (libxul.so+0x88cf706) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #22 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1789:25 (libxul.so+0x443ab0d) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #23 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1716:9 (libxul.so+0x443955d) (BuildId: 8a8dd12ab9d39
e9578361c7793320df9a6597433)
    #24 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1507:3 (libxul.so+0x4439b63) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #25 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1607:14 (libxul.so+0x443a2f7) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #26 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:703:16 (libxul.so+0x3915d12) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #27 mozilla::TaskController::RunTask(mozilla::Task*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:196:19 (libxul.so+0x390b7c1) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #28 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1250:20 (libxul.so+0x390f8d0) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #29 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1073:15 (libxul.so+0x390e436) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #30 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:639:36 (libxul.so+0x390e76f) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #31 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:333:37 (libxul.so+0x391d9e4) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #32 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x391d9e4)
    #33 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0x3930c6a) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #34 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x39370d4) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #35 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x443eedc) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #36 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x43bb7a8) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #37 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x43bb7a8)
    #38 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x43bb7a8)
    #39 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8edb7e3) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #40 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:470:33 (libxul.so+0x8fe686a) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #41 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:291:30 (libxul.so+0x9df83ab) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #42 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5866:22 (libxul.so+0x9f304a3) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #43 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6106:8 (libxul.so+0x9f3112b) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #44 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6179:21 (libxul.so+0x9f3195d) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #45 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:50:12 (libxul.so+0x9f3fa22) (BuildId: 8a8dd12ab9d39e9578361c7793320df9a6597433)
    #46 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:232:22 (firefox-bin+0x15acdc) (BuildId: d50df6df846571baa916f0b76616658560df6d36)
    #47 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:464:16 (firefox-bin+0x15acdc)
...
```

---

## Comment 1 by jschwartzentruber@mozilla.com
*2025-02-24T17:42:44Z*

It does repro on Ubuntu 20.04, 22.04, and Debian 12. I hit a different missing suppression in Ubuntu 24.04 which I'll file separately.

---

## Comment 2 by smayya@mozilla.com
*2025-03-18T12:59:09Z*

Able to reproduce this on my Ubuntu machine. Root-cause is still not clear yet.

---

## Comment 3 by smayya@mozilla.com
*2025-03-24T17:37:30Z*

(In reply to Jesse Schwartzentruber (:truber) from comment #1)
> It does repro on Ubuntu 20.04, 22.04, and Debian 12. I hit a different missing suppression in Ubuntu 24.04 which I'll file separately.

Jesse just confirmed that this is also reproducible with latest Ubuntu as well. Hence, the issue has not been resolved with latest glibc.

---

## Comment 4 by smayya@mozilla.com
*2025-04-08T10:55:59Z*

Created attachment 9477709
Bug 1950136 - add guards for res_ninit and res_nclose. r=#necko

---

## Comment 5 by phab-bot@bmo.tld
*2025-04-11T15:38:42Z*

Comment on attachment 9477709
Bug 1950136 - add guards for res_ninit and res_nclose. r=#necko

Revision D244737 was moved to bug 1936900. Setting attachment 9477709 to obsolete.

---

## Comment 6 by pulsebot@bmo.tld
*2025-04-16T09:53:26Z*

Pushed by smayya@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1f0403482449
add guards for res_ninit and res_nclose. r=necko-reviewers,kershaw

---

## Comment 7 by aryx.bugmail@gmx-topmail.de
*2025-04-17T12:25:09Z*

https://hg.mozilla.org/mozilla-central/rev/1f0403482449

---

## Comment 8 by release-mgmt-account-bot@mozilla.tld
*2025-04-17T12:40:50Z*

Since nightly and release are affected, beta will likely be affected too.
For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#missing_beta_status.py).

---

## Comment 9 by release-mgmt-account-bot@mozilla.tld
*2025-04-18T12:01:57Z*

The patch landed in nightly and beta is affected.
:smayya, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
  - See https://wiki.mozilla.org/Release_Management/Requesting_an_Uplift for documentation on how to request an uplift.
- If no, please set `status-firefox138` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 10 by ryanvm@gmail.com
*2025-05-06T03:24:42Z*

Please create an ESR128 uplift request for this when you get a chance.

---

## Comment 11 by smayya@mozilla.com
*2025-05-13T21:23:14Z*

Comment on attachment 9477709
Bug 1950136 - add guards for res_ninit and res_nclose. r=#necko

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: This is a data race and could led to undefined behavior to our end users.
* **User impact if declined**: undefined behavior
* **Fix Landed on Version**: 139
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: The fix adds a mutex guard and does not add any new user-facing behavior.

---

## Comment 12 by ryanvm@gmail.com
*2025-05-14T16:11:26Z*

Comment on attachment 9477709
Bug 1950136 - add guards for res_ninit and res_nclose. r=#necko

Approved for 128.11esr.

---

## Comment 13 by pulsebot@bmo.tld
*2025-05-14T16:13:20Z*

https://hg.mozilla.org/releases/mozilla-esr128/rev/50882eeefda4

---
