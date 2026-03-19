# Comments for MOZILLA-1935004

## Comment 0 by jschwartzentruber@mozilla.com
*2024-12-03T20:18:52Z*

Found with m-c 20241203-d140333670bc (--enable-thread-sanitizer --enable-fuzzing)

This was found by simply launching the build headless in docker ubuntu:18.04. It doesn't repro for me in ubuntu 20.04 or debian 12.

STR:

    $ docker run --rm -it ubuntu:18.04
    # apt update
    # apt install --no-install-recommends ca-certificates curl firefox xvfb xz-utils
    # curl --fail -L "https://github.com/indygreg/python-build-standalone/releases/download/20241016/cpython-3.12.7+20241016-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz" | tar -xvz
    # ./python/bin/pip3 install pipx
    # ./python/bin/pipx run fuzzfetch --tsan --fuzzing --build d140333670bc
    # ./python/bin/pipx run ffpuppet ./m-c-20241203162108-fuzzing-tsan-opt/firefox --headless -d

```
WARNING: ThreadSanitizer: data race (pid=4929)                                                                                                                                                                                                                                   
  Write of size 8 at 0x72240021a980 by thread T109:                                                                                                                                                                                                                              
    #0 realloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:699:5 (firefox-bin+0xd487a) (BuildId: fd6cdca9414f0057c519103f8b8eaf8d7bf5922d)                  
    #1 __libc_dynarray_emplace_enlarge <null> (libc.so.6+0x9d348) (BuildId: f7307432a8b162377e77a182b6cc2e53d771ec4b)                                                                                                                                                            
    #2 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:346:15 (libxul.so+0x366874a) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)                                                                                                     
    #3 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x366027c) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)                         
    #4 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3666514) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)               
    #5 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x41639fe) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)  
    #6 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x40e1b68) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)                   
    #7 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x40e1b68)                                                                                                                                                               
    #8 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x40e1b68)                                                                                                                                                       
    #9 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x365be73) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #10 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4b0c8) (BuildId: 2538e295685b791ff96ce7d4651b136fdf4ad9f8)
                                                                                                                                        
  Previous write of size 8 at 0x72240021a980 by thread T105:
    #0 realloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:699:5 (firefox-bin+0xd487a) (BuildId: fd6cdca9414f0057c519103f8b8eaf8d7bf5922d)
    #1 __libc_dynarray_emplace_enlarge <null> (libc.so.6+0x9d348) (BuildId: f7307432a8b162377e77a182b6cc2e53d771ec4b)
    #2 mozilla::net::ResolveHTTPSRecord(nsTSubstring<char> const&, nsIDNSService::DNSFlags, mozilla::Variant<mozilla::Nothing, CopyableTArray<nsTString<char>>, CopyableTArray<mozilla::net::SVCB>>&, unsigned int&) /builds/worker/checkouts/gecko/netwerk/dns/GetAddrInfo.cpp:5
09:10 (libxul.so+0x391c67a) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #3 nsHostResolver::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1949:25 (libxul.so+0x396e100) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #4 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x35201b9) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #5 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x35201b9)
    #6 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x35201b9)
    #7 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x35201b9)
    #8 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x35201b9)
    #9 apply<FdWatcher, void (FdWatcher::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1083:12 (libxul.so+0x35201b9)
    #10 mozilla::detail::RunnableMethodImpl<nsUpdateProcessor*, void (nsUpdateProcessor::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1134:13 (libxul.so+0x35201b9)
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x3668b16) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x366027c) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3666514) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x41639fe) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x40e1b68) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x40e1b68)
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x40e1b68)
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x365be73) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4b0c8) (BuildId: 2538e295685b791ff96ce7d4651b136fdf4ad9f8)
...
```

---

## Comment 1 by jschwartzentruber@mozilla.com
*2024-12-03T20:19:47Z*

Created attachment 9441515
tsan_log.txt

---

## Comment 2 by jschwartzentruber@mozilla.com
*2024-12-03T20:25:35Z*

This also reproduces on a TSan build at the same revision without `--enable-fuzzing`.

---

## Comment 3 by kershaw@mozilla.com
*2024-12-05T08:09:53Z*

```
#2 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:346:15 (libxul.so+0x366874a) (BuildId: a5796110d68782ef530598e24bdbecc6bc1720fc)
```
This line indicates that this may be related to calling `res_ninit` [here](https://searchfox.org/mozilla-central/rev/8c9c85c74e366c11ffacbb5a2e457b33b0acc9cd/netwerk/dns/nsHostResolver.cpp#146). However, the `res_state` used in `ResolveHTTPSRecordImpl` is a [thread local object](https://searchfox.org/mozilla-central/rev/8c9c85c74e366c11ffacbb5a2e457b33b0acc9cd/netwerk/dns/PlatformDNSUnix.cpp#24).
I think we don't need to always call `res_ninit` when a new DNS thread is created, I'll try to create a test build and see if it fixes this issue.

---

## Comment 4 by kershaw@mozilla.com
*2024-12-05T11:36:55Z*

Jesse, could you try to apply this [patch](https://hg.mozilla.org/try/rev/2c5312346790d626b83b134214574237c6e67e1f) and see if it fixes this issue?
Thanks.

---

## Comment 5 by jschwartzentruber@mozilla.com
*2024-12-05T18:14:56Z*

(In reply to Kershaw Chang [:kershaw] from comment #4)

I used the tsan build from [your try push](https://treeherder.mozilla.org/jobs?repo=try&revision=30535586a71c9411688fb8551c2782265a9e1cb5&selectedTaskRun=BJyM4ptwSWe1Zd_3EcRSww.0) and got a slightly different stack:

```
WARNING: ThreadSanitizer: data race (pid=4582)                                                                                                                                                                                                                                   
  Write of size 8 at 0x723400186750 by thread T125:                                                                                                                                                                                                                              
    #0 realloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:699:5 (firefox-bin+0xc4315) (BuildId: a9798414ba02d42b0f4baa28a660387ab27d123e)                                                                                          
    #1 __libc_dynarray_emplace_enlarge <null> (libc.so.6+0x9d348) (BuildId: f7307432a8b162377e77a182b6cc2e53d771ec4b)                                                                                                                                                            
    #2 mozilla::net::ResolveHTTPSRecord(nsTSubstring<char> const&, nsIDNSService::DNSFlags, mozilla::Variant<mozilla::Nothing, CopyableTArray<nsTString<char>>, CopyableTArray<mozilla::net::SVCB>>&, unsigned int&) /builds/worker/checkouts/gecko/netwerk/dns/GetAddrInfo.cpp:5
09:10 (libxul.so+0x388286a) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                                                                                                                                                                                  
    #3 nsHostResolver::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1935:25 (libxul.so+0x38d3e30) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                                                             
    #4 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x34958b9) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                                                                                            
    #5 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x34958b9)
    #6 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x34958b9)                      
    #7 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x34958b9)
    #8 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x34958b9)
    #9 apply<FdWatcher, void (FdWatcher::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1083:12 (libxul.so+0x34958b9)                                                                                                                                    
    #10 mozilla::detail::RunnableMethodImpl<nsUpdateProcessor*, void (nsUpdateProcessor::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1134:13 (libxul.so+0x34958b9)                                           
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x35d680e) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                  
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x35cdf2d) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                    
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35d41e4) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40c151e) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x40403e8) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                    
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x40403e8)                                                                                                                                                              
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x40403e8)                                                                                                                                                      
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35c9af3) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: c9685bb66792f2d2281d86a557b0b40cc904756b)
                                                                                                                                                                                                                                                                                 
  Previous write of size 8 at 0x723400186750 by thread T119:                                                                                                                                                                                                                     
    #0 realloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:699:5 (firefox-bin+0xc4315) (BuildId: a9798414ba02d42b0f4baa28a660387ab27d123e)
    #1 __libc_dynarray_emplace_enlarge <null> (libc.so.6+0x9d348) (BuildId: f7307432a8b162377e77a182b6cc2e53d771ec4b)                                                                                                                                                            
    #2 mozilla::net::ResolveHTTPSRecord(nsTSubstring<char> const&, nsIDNSService::DNSFlags, mozilla::Variant<mozilla::Nothing, CopyableTArray<nsTString<char>>, CopyableTArray<mozilla::net::SVCB>>&, unsigned int&) /builds/worker/checkouts/gecko/netwerk/dns/GetAddrInfo.cpp:5
09:10 (libxul.so+0x388286a) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                                                                                                                                                                                  
    #3 nsHostResolver::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1935:25 (libxul.so+0x38d3e30) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                            
    #4 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x34958b9) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                       
    #5 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x34958b9)                
    #6 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x34958b9)
    #7 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x34958b9)             
    #8 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x34958b9)
    #9 apply<FdWatcher, void (FdWatcher::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1083:12 (libxul.so+0x34958b9)                              
    #10 mozilla::detail::RunnableMethodImpl<nsUpdateProcessor*, void (nsUpdateProcessor::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1134:13 (libxul.so+0x34958b9)
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x35d680e) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                 
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0x35cdf2d) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                                                              
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35d41e4) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)                                                                                    
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40c151e) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x40403e8) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x40403e8)                                                                                                                                                              
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x40403e8)                                                                                                                                                      
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35c9af3) (BuildId: 9ee1f525f0cabd29042030701555e5977dc2b441)     
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: c9685bb66792f2d2281d86a557b0b40cc904756b)
```

---

## Comment 6 by jschwartzentruber@mozilla.com
*2024-12-06T14:56:13Z*

Created attachment 9442159
patch_tsan_log.txt

(In reply to Jesse Schwartzentruber (:truber) from comment #5)
> 
> I used the tsan build from your try push and got a slightly different stack:

Confirmed with an updated build (based on 43d313539f5f) and only that patch applied. I get the same (newer) stacks.

---

## Comment 7 by rjesup@jesup.org
*2025-01-26T15:29:31Z*

I can repro using the instructions from comment 0

---

## Comment 8 by rjesup@jesup.org
*2025-01-27T21:43:11Z*

Reproduces without docker on Fedora 41

---

## Comment 9 by rjesup@jesup.org
*2025-01-28T00:56:37Z*

Ok, without Kershaw's patch, it hits the TSAN violation in 5s.   With the patch, I ran for 2 hours with no hits.  

Kershaw: so, do we need res_ninit()?

---

## Comment 10 by kershaw@mozilla.com
*2025-01-29T11:02:19Z*

(In reply to Randell Jesup [:jesup] (needinfo me) from comment #9)
> Ok, without Kershaw's patch, it hits the TSAN violation in 5s.   With the patch, I ran for 2 hours with no hits.  
> 
> Kershaw: so, do we need res_ninit()?

hmm... but Jesse already tried my patch and it didn't work.

Jesse, could you test my patch again and see if you can still reproduce this?
Thank you.

---

## Comment 11 by jschwartzentruber@mozilla.com
*2025-01-29T14:19:47Z*

I also cannot reproduce anymore using your patch on m-c in an 18.04 container. Something must have changed between early Dec and now?

---

## Comment 12 by kershaw@mozilla.com
*2025-01-29T16:34:30Z*

(In reply to Jesse Schwartzentruber (:truber) from comment #11)
> I also cannot reproduce anymore using your patch on m-c in an 18.04 container. Something must have changed between early Dec and now?

Thanks for testing. As far as I can tell, that code hasn't been changed recently.

Since that patch fixes this issue, I think we can try to land it?
Randell, do you mind if I take this bug and submit the patch?

---

## Comment 13 by rjesup@jesup.org
*2025-01-29T19:56:48Z*

Go ahead!

---

## Comment 14 by kershaw@mozilla.com
*2025-01-31T14:41:49Z*

Created attachment 9463124
Bug 1935004 - Remove res_ninit, r=#necko

---

## Comment 15 by pulsebot@bmo.tld
*2025-01-31T16:32:27Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b9de0b8a1256
Remove res_ninit, r=necko-reviewers,valentin

---

## Comment 16 by aryx.bugmail@gmx-topmail.de
*2025-01-31T23:37:10Z*

https://hg.mozilla.org/mozilla-central/rev/b9de0b8a1256

---

## Comment 17 by dveditz@mozilla.com
*2025-02-01T04:08:02Z*

The code this is removing was added in 128 to fix bug 1895741. That, in turn, was modifying the crash fix in bug 1881437.

* Will this patch reintroduce either of those, and if so which problem is better to have?
* is this race worrying enough that we should back-port this fix to ESR-128. It's a Linux crash and a lot of Linux distros use the ESR branch.

---

## Comment 18 by kershaw@mozilla.com
*2025-02-10T08:31:26Z*

(In reply to Daniel Veditz [:dveditz] from comment #17)
> The code this is removing was added in 128 to fix bug 1895741. That, in turn, was modifying the crash fix in bug 1881437.
> 
> * Will this patch reintroduce either of those, and if so which problem is better to have?

Please see this [comment](https://bugzilla.mozilla.org/show_bug.cgi?id=1895741#c20).
I think the actual fix for bug 1895741 was removing `res_ninit` [here](https://searchfox.org/mozilla-central/rev/74518d4f6979b088e28405ba7e6238f4707639cf/netwerk/dns/nsHostResolver.cpp#163), not the part that calling `res_ninit` when new DNS thread created.
So, I think the answer to your question is no. This patch should not reintroduce the crash.

> * is this race worrying enough that we should back-port this fix to ESR-128. It's a Linux crash and a lot of Linux distros use the ESR branch.

Good point. I'll request an uplift. Thanks.

---

## Comment 19 by kershaw@mozilla.com
*2025-02-10T14:23:58Z*

Created attachment 9465159
Bug 1935004 - Remove res_ninit, r=#necko



Original Revision: https://phabricator.services.mozilla.com/D236345

---

## Comment 20 by phab-bot@bmo.tld
*2025-02-10T14:27:18Z*

### esr128 Uplift Approval Request
- **User impact if declined**: This is a data race issue.
- **Code covered by automated testing**: no
- **Fix verified in Nightly**: yes
- **Needs manual QE test**: no
- **Steps to reproduce for manual QE testing**: N/A
- **Risk associated with taking this patch**: Low
- **Explanation of risk level**: Should be low risk, since we don't need to call res_ninit and res_nclose.
- **String changes made/needed**: N/A
- **Is Android affected?**: yes

---

## Comment 21 by pulsebot@bmo.tld
*2025-02-10T18:05:02Z*

https://hg.mozilla.org/releases/mozilla-esr128/rev/26ececdcfc75

---
