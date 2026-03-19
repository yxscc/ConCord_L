# Comments for MOZILLA-1911047

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2024-08-01T09:13:03Z*

**Filed by:** imoraru [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=468778456&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/UJtyJUcMSRqyfJws8n_tsQ/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2024-08-01T07:00:25.162Z] 07:00:25     INFO -  testUnicodeInAssertMethods (__main__.XPCShellTests.runSelfTest.<locals>.XPCShellTestsTests) ... ok
[task 2024-08-01T07:00:25.163Z] 07:00:25     INFO -  ----------------------------------------------------------------------
[task 2024-08-01T07:00:25.163Z] 07:00:25     INFO -  Ran 61 tests in 171.556s
[task 2024-08-01T07:00:25.163Z] 07:00:25     INFO -  OK (skipped=2)
[task 2024-08-01T07:00:25.164Z] 07:00:25     INFO -  runxpcshelltests.py | using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2024-08-01T07:00:25.164Z] 07:00:25     INFO -  Found node at /builds/worker/fetches/node/bin/node
[task 2024-08-01T07:00:25.164Z] 07:00:25     INFO -  Found moz-http2 at /builds/worker/workspace/build/tests/xpcshell/moz-http2/moz-http2.js
[task 2024-08-01T07:00:25.245Z] 07:00:25     INFO -  mozserve | Found Http3Server path: /builds/worker/workspace/build/application/firefox/http3server
[task 2024-08-01T07:00:25.245Z] 07:00:25     INFO -  mozserve | cert db path: /builds/worker/workspace/build/tests/xpcshell/http3server/http3serverDB
[task 2024-08-01T07:00:25.333Z] 07:00:25     INFO -  mozserve | http3 server msg: HTTP3 server listening on ports 47201, 36849, 53171, 46857 and 45127. EchConfig is @AE3+DQBJBwAgACAo4VYMZC57GX/Y+bBvHo7rSJyntYEKFa6K4YhjYYD/PgAQAAEAAQABAAMAAgABAAIAA0AOcHVibGljLmV4YW1wbGUAAA==@
[task 2024-08-01T07:00:25.344Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.345Z] 07:00:25     INFO -  server: http3server [stderr] WARNING: ThreadSanitizer: data race (pid=4859)
[task 2024-08-01T07:00:25.346Z] 07:00:25     INFO -  server: http3server [stderr]   Atomic read of size 8 at 0x724000000090 by thread T1:
[task 2024-08-01T07:00:25.348Z] 07:00:25     INFO -  server: http3server [stderr]     #0 tokio::runtime::io::driver::Driver::turn::h1fff731fa2ed0021 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a22b8) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.349Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::time::Driver::park_internal::h4f3c475892d97f4d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a661b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.350Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::scheduler::multi_thread::worker::Context::park_timeout::hf421ec71573d86ce tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a08fd) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.351Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::scheduler::multi_thread::worker::run::h5cbc25cc702636e5 <null> (http3server+0x69ed9d) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.354Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::runtime::task::raw::poll::hbca60096eb71fd0d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6ad082) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.356Z] 07:00:25     INFO -  server: http3server [stderr]     #5 std::sys_common::backtrace::__rust_begin_short_backtrace::h71d0551c9e955014 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x677d16) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.357Z] 07:00:25     INFO -  server: http3server [stderr]     #6 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h5b1eb535097cff77 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x679cd3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.358Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys::pal::unix::thread::Thread::new::thread_start::h7200d6b7d740b9e1 std.4d9569671d91a4db-cgu.0 (http3server+0x9e5f3b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.359Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.360Z] 07:00:25     INFO -  server: http3server [stderr]   Previous write of size 8 at 0x724000000090 by main thread:
[task 2024-08-01T07:00:25.360Z] 07:00:25     INFO -  server: http3server [stderr]     #0 __tsan_memset <null> (http3server+0x306b59) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.362Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3db0) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.363Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.369Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.372Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.373Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.374Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.375Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.376Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.377Z] 07:00:25     INFO -  server: http3server [stderr]     #9 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.378Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.380Z] 07:00:25     INFO -  server: http3server [stderr]   Location is heap block of size 256 at 0x724000000000 allocated by main thread:
[task 2024-08-01T07:00:25.382Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.385Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.387Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.388Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.390Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.391Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.393Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.394Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.395Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.396Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.397Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.399Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.400Z] 07:00:25     INFO -  server: http3server [stderr]   Thread T1 'tokio-runtime-w' (tid=4861, running) created by main thread at:
[task 2024-08-01T07:00:25.401Z] 07:00:25     INFO -  server: http3server [stderr]     #0 pthread_create <null> (http3server+0x30aa1b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.402Z] 07:00:25     INFO -  server: http3server [stderr]     #1 std::sys::pal::unix::thread::Thread::new::hc27584d958188dcc <null> (http3server+0x9e5d89) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.405Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::blocking::pool::Spawner::spawn_task::hb7baae87c963e121 <null> (http3server+0x6b16f4) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.405Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::builder::Builder::build::hca6897419786b1d8 <null> (http3server+0x6b478e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.406Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x427cd9) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.406Z] 07:00:25     INFO -  server: http3server [stderr]     #5 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.407Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.407Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.407Z] 07:00:25     INFO -  server: http3server [stderr]     #8 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.408Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.408Z] 07:00:25     INFO -  server: http3server [stderr] SUMMARY: ThreadSanitizer: data race tokio.d05ff983b1a1a589-cgu.0 in tokio::runtime::io::driver::Driver::turn::h1fff731fa2ed0021
[task 2024-08-01T07:00:25.409Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.409Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.410Z] 07:00:25     INFO -  server: http3server [stderr] WARNING: ThreadSanitizer: data race (pid=4859)
[task 2024-08-01T07:00:25.410Z] 07:00:25     INFO -  server: http3server [stderr]   Atomic write of size 4 at 0x724000000098 by thread T1:
[task 2024-08-01T07:00:25.410Z] 07:00:25     INFO -  server: http3server [stderr]     #0 tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a40da) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.410Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::io::driver::Driver::turn::h1fff731fa2ed0021 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a2314) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.411Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::time::Driver::park_internal::h4f3c475892d97f4d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a661b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.412Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::scheduler::multi_thread::worker::Context::park_timeout::hf421ec71573d86ce tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a08fd) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.412Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::runtime::scheduler::multi_thread::worker::run::h5cbc25cc702636e5 <null> (http3server+0x69ed9d) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.413Z] 07:00:25     INFO -  server: http3server [stderr]     #5 tokio::runtime::task::raw::poll::hbca60096eb71fd0d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6ad082) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.413Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::sys_common::backtrace::__rust_begin_short_backtrace::h71d0551c9e955014 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x677d16) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.414Z] 07:00:25     INFO -  server: http3server [stderr]     #7 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h5b1eb535097cff77 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x679cd3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.414Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::sys::pal::unix::thread::Thread::new::thread_start::h7200d6b7d740b9e1 std.4d9569671d91a4db-cgu.0 (http3server+0x9e5f3b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.414Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.415Z] 07:00:25     INFO -  server: http3server [stderr]   Previous write of size 8 at 0x724000000098 by main thread:
[task 2024-08-01T07:00:25.415Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.415Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.416Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.416Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.417Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.417Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.418Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.418Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.419Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.420Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.421Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.421Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.421Z] 07:00:25     INFO -  server: http3server [stderr]   Location is heap block of size 256 at 0x724000000000 allocated by main thread:
[task 2024-08-01T07:00:25.422Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.422Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.423Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.423Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.424Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.424Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.425Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.425Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.426Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.426Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.427Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.427Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.427Z] 07:00:25     INFO -  server: http3server [stderr]   Thread T1 'tokio-runtime-w' (tid=4861, running) created by main thread at:
[task 2024-08-01T07:00:25.428Z] 07:00:25     INFO -  server: http3server [stderr]     #0 pthread_create <null> (http3server+0x30aa1b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.428Z] 07:00:25     INFO -  server: http3server [stderr]     #1 std::sys::pal::unix::thread::Thread::new::hc27584d958188dcc <null> (http3server+0x9e5d89) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.429Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::blocking::pool::Spawner::spawn_task::hb7baae87c963e121 <null> (http3server+0x6b16f4) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.429Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::builder::Builder::build::hca6897419786b1d8 <null> (http3server+0x6b478e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.430Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x427cd9) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.430Z] 07:00:25     INFO -  server: http3server [stderr]     #5 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.431Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.431Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.432Z] 07:00:25     INFO -  server: http3server [stderr]     #8 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.432Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.433Z] 07:00:25     INFO -  server: http3server [stderr] SUMMARY: ThreadSanitizer: data race tokio.d05ff983b1a1a589-cgu.0 in tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b
[task 2024-08-01T07:00:25.433Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.433Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.434Z] 07:00:25     INFO -  server: http3server [stderr] WARNING: ThreadSanitizer: data race (pid=4859)
[task 2024-08-01T07:00:25.434Z] 07:00:25     INFO -  server: http3server [stderr]   Read of size 8 at 0x7240000000c8 by thread T1:
[task 2024-08-01T07:00:25.435Z] 07:00:25     INFO -  server: http3server [stderr]     #0 tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a415b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.435Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::io::driver::Driver::turn::h1fff731fa2ed0021 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a2314) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.436Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::time::Driver::park_internal::h4f3c475892d97f4d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a661b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.436Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::scheduler::multi_thread::worker::Context::park_timeout::hf421ec71573d86ce tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a08fd) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.437Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::runtime::scheduler::multi_thread::worker::run::h5cbc25cc702636e5 <null> (http3server+0x69ed9d) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.437Z] 07:00:25     INFO -  server: http3server [stderr]     #5 tokio::runtime::task::raw::poll::hbca60096eb71fd0d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6ad082) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.438Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::sys_common::backtrace::__rust_begin_short_backtrace::h71d0551c9e955014 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x677d16) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.439Z] 07:00:25     INFO -  server: http3server [stderr]     #7 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h5b1eb535097cff77 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x679cd3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.439Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::sys::pal::unix::thread::Thread::new::thread_start::h7200d6b7d740b9e1 std.4d9569671d91a4db-cgu.0 (http3server+0x9e5f3b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.439Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.440Z] 07:00:25     INFO -  server: http3server [stderr]   Previous write of size 8 at 0x7240000000c8 by main thread:
[task 2024-08-01T07:00:25.440Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.441Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.441Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.442Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.442Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.443Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.443Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.444Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.444Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.445Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.445Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.446Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.446Z] 07:00:25     INFO -  server: http3server [stderr]   Location is heap block of size 256 at 0x724000000000 allocated by main thread:
[task 2024-08-01T07:00:25.447Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.447Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.448Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.448Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.449Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.449Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.450Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.450Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.451Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.451Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.452Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.452Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.452Z] 07:00:25     INFO -  server: http3server [stderr]   Thread T1 'tokio-runtime-w' (tid=4861, running) created by main thread at:
[task 2024-08-01T07:00:25.453Z] 07:00:25     INFO -  server: http3server [stderr]     #0 pthread_create <null> (http3server+0x30aa1b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.454Z] 07:00:25     INFO -  server: http3server [stderr]     #1 std::sys::pal::unix::thread::Thread::new::hc27584d958188dcc <null> (http3server+0x9e5d89) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.454Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::blocking::pool::Spawner::spawn_task::hb7baae87c963e121 <null> (http3server+0x6b16f4) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.455Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::builder::Builder::build::hca6897419786b1d8 <null> (http3server+0x6b478e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.456Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x427cd9) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.457Z] 07:00:25     INFO -  server: http3server [stderr]     #5 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.458Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.458Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.459Z] 07:00:25     INFO -  server: http3server [stderr]     #8 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.460Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.461Z] 07:00:25     INFO -  server: http3server [stderr] SUMMARY: ThreadSanitizer: data race tokio.d05ff983b1a1a589-cgu.0 in tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b
[task 2024-08-01T07:00:25.461Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.462Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.463Z] 07:00:25     INFO -  server: http3server [stderr] WARNING: ThreadSanitizer: data race (pid=4859)
[task 2024-08-01T07:00:25.463Z] 07:00:25     INFO -  server: http3server [stderr]   Write of size 8 at 0x7240000000c0 by thread T1:
[task 2024-08-01T07:00:25.464Z] 07:00:25     INFO -  server: http3server [stderr]     #0 tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a416c) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.465Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::io::driver::Driver::turn::h1fff731fa2ed0021 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a2314) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.466Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::time::Driver::park_internal::h4f3c475892d97f4d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a661b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.467Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::scheduler::multi_thread::worker::Context::park_timeout::hf421ec71573d86ce tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a08fd) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.468Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::runtime::scheduler::multi_thread::worker::run::h5cbc25cc702636e5 <null> (http3server+0x69ed9d) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.468Z] 07:00:25     INFO -  server: http3server [stderr]     #5 tokio::runtime::task::raw::poll::hbca60096eb71fd0d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6ad082) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.469Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::sys_common::backtrace::__rust_begin_short_backtrace::h71d0551c9e955014 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x677d16) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.470Z] 07:00:25     INFO -  server: http3server [stderr]     #7 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h5b1eb535097cff77 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x679cd3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.471Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::sys::pal::unix::thread::Thread::new::thread_start::h7200d6b7d740b9e1 std.4d9569671d91a4db-cgu.0 (http3server+0x9e5f3b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.471Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.472Z] 07:00:25     INFO -  server: http3server [stderr]   Previous write of size 8 at 0x7240000000c0 by main thread:
[task 2024-08-01T07:00:25.473Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.474Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.474Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.475Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.476Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.476Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.477Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.478Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.478Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.479Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.479Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.480Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.481Z] 07:00:25     INFO -  server: http3server [stderr]   Location is heap block of size 256 at 0x724000000000 allocated by main thread:
[task 2024-08-01T07:00:25.481Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.482Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.482Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.483Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.484Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.484Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.485Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.486Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.486Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.487Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.488Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.488Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.489Z] 07:00:25     INFO -  server: http3server [stderr]   Thread T1 'tokio-runtime-w' (tid=4861, running) created by main thread at:
[task 2024-08-01T07:00:25.489Z] 07:00:25     INFO -  server: http3server [stderr]     #0 pthread_create <null> (http3server+0x30aa1b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.490Z] 07:00:25     INFO -  server: http3server [stderr]     #1 std::sys::pal::unix::thread::Thread::new::hc27584d958188dcc <null> (http3server+0x9e5d89) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.491Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::blocking::pool::Spawner::spawn_task::hb7baae87c963e121 <null> (http3server+0x6b16f4) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.492Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::builder::Builder::build::hca6897419786b1d8 <null> (http3server+0x6b478e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.492Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x427cd9) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.493Z] 07:00:25     INFO -  server: http3server [stderr]     #5 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.494Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.494Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.495Z] 07:00:25     INFO -  server: http3server [stderr]     #8 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.495Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.496Z] 07:00:25     INFO -  server: http3server [stderr] SUMMARY: ThreadSanitizer: data race tokio.d05ff983b1a1a589-cgu.0 in tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b
[task 2024-08-01T07:00:25.497Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.497Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:25.498Z] 07:00:25     INFO -  server: http3server [stderr] WARNING: ThreadSanitizer: data race (pid=4859)
[task 2024-08-01T07:00:25.499Z] 07:00:25     INFO -  server: http3server [stderr]   Read of size 8 at 0x7240000000a0 by thread T1:
[task 2024-08-01T07:00:25.499Z] 07:00:25     INFO -  server: http3server [stderr]     #0 tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a41cf) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.500Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::io::driver::Driver::turn::h1fff731fa2ed0021 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a2314) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.501Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::time::Driver::park_internal::h4f3c475892d97f4d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a661b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.501Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::scheduler::multi_thread::worker::Context::park_timeout::hf421ec71573d86ce tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6a08fd) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.502Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::runtime::scheduler::multi_thread::worker::run::h5cbc25cc702636e5 <null> (http3server+0x69ed9d) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.503Z] 07:00:25     INFO -  server: http3server [stderr]     #5 tokio::runtime::task::raw::poll::hbca60096eb71fd0d tokio.d05ff983b1a1a589-cgu.0 (http3server+0x6ad082) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.503Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::sys_common::backtrace::__rust_begin_short_backtrace::h71d0551c9e955014 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x677d16) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.504Z] 07:00:25     INFO -  server: http3server [stderr]     #7 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h5b1eb535097cff77 tokio.d05ff983b1a1a589-cgu.0 (http3server+0x679cd3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.505Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::sys::pal::unix::thread::Thread::new::thread_start::h7200d6b7d740b9e1 std.4d9569671d91a4db-cgu.0 (http3server+0x9e5f3b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.505Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.506Z] 07:00:25     INFO -  server: http3server [stderr]   Previous write of size 8 at 0x7240000000a0 by main thread:
[task 2024-08-01T07:00:25.506Z] 07:00:25     INFO -  server: http3server [stderr]     #0 __tsan_memset <null> (http3server+0x306b59) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.507Z] 07:00:25     INFO -  server: http3server [stderr]     #1 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3dbf) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.508Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.508Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.509Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.510Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.510Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.511Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.512Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.512Z] 07:00:25     INFO -  server: http3server [stderr]     #9 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.513Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.513Z] 07:00:25     INFO -  server: http3server [stderr]   Location is heap block of size 256 at 0x724000000000 allocated by main thread:
[task 2024-08-01T07:00:25.514Z] 07:00:25     INFO -  server: http3server [stderr]     #0 posix_memalign <null> (http3server+0x30a435) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.515Z] 07:00:25     INFO -  server: http3server [stderr]     #1 __rdl_alloc std.4d9569671d91a4db-cgu.0 (http3server+0x9d7d10) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.515Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::io::registration_set::RegistrationSet::allocate::h951bb7ee7ac2cbc1 <null> (http3server+0x6a3d50) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.516Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::net::udp::UdpSocket::new::h4e168ca75c47c7cb tokio.d05ff983b1a1a589-cgu.0 (http3server+0x68df91) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.517Z] 07:00:25     INFO -  server: http3server [stderr]     #4 tokio::net::udp::UdpSocket::from_std::hf327c4271a0a826c <null> (http3server+0x68e332) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.517Z] 07:00:25     INFO -  server: http3server [stderr]     #5 http3server::main::_$u7b$$u7b$closure$u7d$$u7d$::h072f3c33d542a891 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x42a001) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.518Z] 07:00:25     INFO -  server: http3server [stderr]     #6 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x4281d3) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.518Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.520Z] 07:00:25     INFO -  server: http3server [stderr]     #8 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.521Z] 07:00:25     INFO -  server: http3server [stderr]     #9 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.522Z] 07:00:25     INFO -  server: http3server [stderr]     #10 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.522Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.523Z] 07:00:25     INFO -  server: http3server [stderr]   Thread T1 'tokio-runtime-w' (tid=4861, running) created by main thread at:
[task 2024-08-01T07:00:25.523Z] 07:00:25     INFO -  server: http3server [stderr]     #0 pthread_create <null> (http3server+0x30aa1b) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.524Z] 07:00:25     INFO -  server: http3server [stderr]     #1 std::sys::pal::unix::thread::Thread::new::hc27584d958188dcc <null> (http3server+0x9e5d89) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.525Z] 07:00:25     INFO -  server: http3server [stderr]     #2 tokio::runtime::blocking::pool::Spawner::spawn_task::hb7baae87c963e121 <null> (http3server+0x6b16f4) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.525Z] 07:00:25     INFO -  server: http3server [stderr]     #3 tokio::runtime::builder::Builder::build::hca6897419786b1d8 <null> (http3server+0x6b478e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.526Z] 07:00:25     INFO -  server: http3server [stderr]     #4 http3server::main::h2f91597ed5ae3f4d http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x427cd9) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.527Z] 07:00:25     INFO -  server: http3server [stderr]     #5 std::sys_common::backtrace::__rust_begin_short_backtrace::hd76d6df095b4ffdc http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab63f) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.527Z] 07:00:25     INFO -  server: http3server [stderr]     #6 std::rt::lang_start::_$u7b$$u7b$closure$u7d$$u7d$::h286e16f2fb6af031 http3server.80fb70cdcea8ed99-cgu.0 (http3server+0x3ab877) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.528Z] 07:00:25     INFO -  server: http3server [stderr]     #7 std::rt::lang_start_internal::heb569e362407ba44 <null> (http3server+0x9b0d1e) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.528Z] 07:00:25     INFO -  server: http3server [stderr]     #8 main <null> (http3server+0x42bfb1) (BuildId: 78f51a15338de63140b051a8caef211ffb45a586)
[task 2024-08-01T07:00:25.529Z] 07:00:25     INFO -  server: http3server [stderr]
[task 2024-08-01T07:00:25.530Z] 07:00:25     INFO -  server: http3server [stderr] SUMMARY: ThreadSanitizer: data race tokio.d05ff983b1a1a589-cgu.0 in tokio::runtime::io::scheduled_io::ScheduledIo::wake::h0dfc2f106ff9b11b
[task 2024-08-01T07:00:25.530Z] 07:00:25     INFO -  server: http3server [stderr] ==================
[task 2024-08-01T07:00:26.176Z] 07:00:26     INFO -  The following path(s) didn't resolve any tests:
[task 2024-08-01T07:00:26.177Z] 07:00:26     INFO -    toolkit/components/crashes/tests/xpcshell/xpcshell.toml
[task 2024-08-01T07:00:26.177Z] 07:00:26     INFO -  tools/code-coverage/tests/xpcshell/xpcshell.toml
[task 2024-08-01T07:00:26.224Z] 07:00:26     INFO -  Using at most 4 threads.
[task 2024-08-01T07:00:26.225Z] 07:00:26     INFO -  SUITE-START | Running 670 tests
[task 2024-08-01T07:00:26.227Z] 07:00:26     INFO -  TEST-START | browser/components/enterprisepolicies/tests/xpcshell/test_3rdparty.js
```

---

## Comment 1 by continuation@gmail.com
*2024-08-01T19:22:37Z*

Created attachment 9417346
cleaned up TSan log

---

## Comment 2 by continuation@gmail.com
*2024-08-01T19:24:20Z*

Race inside tokio code, which is being used to run an http3server being use for xpcshell tests. Probably not a security issue? Feels like this is more of a problem of TSan being confused but who knows. Glandium just upgraded tokio in bug 1910513 so maybe that's the cause here.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2024-08-01T19:42:43Z*

Set release status flags based on info from the regressing bug 1910513

---

## Comment 4 by mh+mozilla@glandium.org
*2024-08-02T19:07:49Z*

Started with https://github.com/tokio-rs/tokio/commit/b573adc733dc4cbff7b125738e2708e2518cca16. I'll see next week if I can reduce a testcase to report it upstream.

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2024-08-06T14:46:30Z*

Set release status flags based on info from the regressing bug 1910513

---

## Comment 6 by mh+mozilla@glandium.org
*2024-08-07T06:01:16Z*

Opened https://github.com/rust-lang/rust/issues/128769

---

## Comment 7 by mh+mozilla@glandium.org
*2024-08-07T06:27:39Z*

Created attachment 9418062
Bug 1911047 - Silence TSan false positive in http3server.

---

## Comment 8 by pulsebot@bmo.tld
*2024-08-07T08:18:30Z*

Pushed by mh@glandium.org:
https://hg.mozilla.org/integration/autoland/rev/1c37656546dc
Silence TSan false positive in http3server. r=necko-reviewers,kershaw

---

## Comment 9 by nfay@mozilla.com
*2024-08-07T16:12:40Z*

https://hg.mozilla.org/mozilla-central/rev/1c37656546dc

---

## Comment 10 by release-mgmt-account-bot@mozilla.tld
*2024-08-08T12:02:15Z*

The patch landed in nightly and beta is affected.
:glandium, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox130` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 11 by mh+mozilla@glandium.org
*2024-08-09T06:31:36Z*

Created attachment 9418452
Bug 1911047 - Silence TSan false positive in http3server.



Original Revision: https://phabricator.services.mozilla.com/D218711

---

## Comment 12 by phab-bot@bmo.tld
*2024-08-09T06:32:54Z*

### beta Uplift Approval Request
- **User impact if declined**: Potentially misleading error message in failure summary on Treeherder on test failures
- **Code covered by automated testing**: yes
- **Fix verified in Nightly**: yes
- **Needs manual QE test**: no
- **Steps to reproduce for manual QE testing**: N/A
- **Risk associated with taking this patch**: Low
- **Explanation of risk level**: TSAN-only change.
- **String changes made/needed**: N/A
- **Is Android affected?**: no

---

## Comment 13 by pulsebot@bmo.tld
*2024-08-10T07:04:07Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/e9aaeb7759a4

---

## Comment 14 by orangefactor@bots.tld
*2024-08-12T06:01:34Z*

1 failures in 3459 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1911047&startday=2024-08-05&endday=2024-08-11&tree=all

---
