# Comments for MOZILLA-1682143

## Comment 0 by btara@mozilla.com
*2020-12-12T23:39:41Z*

https://treeherder.mozilla.org/logviewer?job_id=324363174&repo=mozilla-central

https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/THemrH1STNiHtvtJi0ssZg/runs/1/artifacts/public/logs/live_backing.log

```
[task 2020-12-12T22:49:29.694Z] 22:49:29     INFO - TEST-START | dom/base/test/test_getTranslationNodes_limit.html
[task 2020-12-12T22:49:30.433Z] 22:49:30     INFO - GECKO(1548) | MEMORY STAT | vsize 130551169MB | residentFast 1672MB
[task 2020-12-12T22:49:30.970Z] 22:49:30     INFO - GECKO(1548) | ==================
[task 2020-12-12T22:49:30.971Z] 22:49:30     INFO - GECKO(1548) | WARNING: ThreadSanitizer: data race (pid=1619)
[task 2020-12-12T22:49:30.971Z] 22:49:30     INFO - GECKO(1548) |   Write of size 8 at 0x7b80001dc290 by thread T21:
[task 2020-12-12T22:49:30.971Z] 22:49:30     INFO - GECKO(1548) |     #0 core::ptr::write_volatile::hace9eaecd10506d0 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ptr/mod.rs:1124:9 (libxul.so+0x79a053c)
...
[task 2020-12-12T22:49:31.129Z] 22:49:31     INFO - GECKO(1548) |     #62 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f2)
[task 2020-12-12T22:49:31.129Z] 22:49:31     INFO - GECKO(1548) |     #63 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:305:18 (firefox+0xc78f2)
[task 2020-12-12T22:49:31.129Z] 22:49:31     INFO - GECKO(1548) | SUMMARY: ThreadSanitizer: data race /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ptr/mod.rs:1124:9 in core::ptr::write_volatile::hace9eaecd10506d0
[task 2020-12-12T22:49:31.129Z] 22:49:31     INFO - GECKO(1548) | ==================
[task 2020-12-12T22:49:31.305Z] 22:49:31    ERROR - GECKO(1548) | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2020-12-12T22:49:33.062Z] 22:49:33     INFO - GECKO(1548) | error: address range table at offset 0x5bd0 has an invalid tuple (length = 0) at offset 0x5bf0
[task 2020-12-12T22:49:34.412Z] 22:49:34     INFO - GECKO(1548) | 1607813374408	Marionette	TRACE	Received observer notification xpcom-will-shutdown
[task 2020-12-12T22:49:34.412Z] 22:49:34     INFO - GECKO(1548) | 1607813374408	Marionette	INFO	Stopped listening on port 2828
[task 2020-12-12T22:49:34.413Z] 22:49:34     INFO - GECKO(1548) | 1607813374409	Marionette	DEBUG	Marionette stopped listening
[task 2020-12-12T22:49:35.581Z] 22:49:35     INFO - TEST-INFO | Main app process: exit 0
```

---

## Comment 1 by aryx.bugmail@gmx-topmail.de
*2020-12-13T09:18:14Z*

```
WARNING: ThreadSanitizer: data race (pid=1619)
  Write of size 8 at 0x7b80001dc290 by thread T21:
    #0 core::ptr::write_volatile::hace9eaecd10506d0 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ptr/mod.rs:1124:9 (libxul.so+0x79a053c)
    #1 crossbeam_deque::Buffer$LT$T$GT$::write::hc3fd2fb3f50d3efc /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:160:9 (libxul.so+0x79a053c)
    #2 crossbeam_deque::Worker$LT$T$GT$::push::h1139dc10fa9a9c8e /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:484:13 (libxul.so+0x79a053c)
    #3 rayon_core::registry::WorkerThread::push::h528eadb0cdbfbe1a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:664:9 (libxul.so+0x79a053c)
    #4 rayon_core::scope::ScopeFifo::spawn_fifo::hd8f803b3367693d4 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:506:21 (libxul.so+0x79a053c)
    #5 style::parallel::traverse_nodes::h5bd6ec0816547437 /builds/worker/checkouts/gecko/servo/components/style/parallel.rs:289:13 (libxul.so+0x79a053c)
    #6 style::driver::traverse_dom::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h3f2d263307b6e9b0 /builds/worker/checkouts/gecko/servo/components/style/driver.rs:144:25 (libxul.so+0x79a053c)
    #7 rayon_core::scope::scope_fifo::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h5037ee70177f3119 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:386:55 (libxul.so+0x79a053c)
    #8 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::hae12dc4a0f1d4ae1 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x79a053c)
    #9 std::panicking::try::do_call::h71484d875d98b86d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x79a053c)
    #10 std::panicking::try::h407b9bc97e2a8e3f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x79a053c)
    #11 std::panic::catch_unwind::h967dabd736f2595d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x79a053c)
    #12 rayon_core::unwind::halt_unwinding::h3e77146d4b4d59ab /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/unwind.rs:17:5 (libxul.so+0x79a053c)
    #13 rayon_core::scope::ScopeBase::execute_job_closure::hb46ab7e65144c1d5 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:563:15 (libxul.so+0x79a053c)
    #14 rayon_core::scope::ScopeBase::complete::hf899d7577043c3d1 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:538:22 (libxul.so+0x79a053c)
    #15 rayon_core::scope::scope_fifo::_$u7b$$u7b$closure$u7d$$u7d$::h8d125ac589fcd9f5 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:386:18 (libxul.so+0x79a053c)
    #16 rayon_core::registry::in_worker::hf631023195655992 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:853:13 (libxul.so+0x7995965)
    #17 rayon_core::scope::scope_fifo::h1eb3bfe0edc17ada /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:384:5 (libxul.so+0x7995965)
    #18 style::driver::traverse_dom::_$u7b$$u7b$closure$u7d$$u7d$::h9da04e82961bc373 /builds/worker/checkouts/gecko/servo/components/style/driver.rs:142:21 (libxul.so+0x7995965)
    #19 rayon_core::thread_pool::ThreadPool::install::_$u7b$$u7b$closure$u7d$$u7d$::h2048656689da3d32 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/thread_pool/mod.rs:132:40 (libxul.so+0x7995965)
    #20 rayon_core::registry::Registry::in_worker_cold::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h4956136b4ded6306 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:501:21 (libxul.so+0x79a6ff0)
    #21 _$LT$rayon_core..job..StackJob$LT$L$C$F$C$R$GT$$u20$as$u20$rayon_core..job..Job$GT$::execute::call::_$u7b$$u7b$closure$u7d$$u7d$::hd9e4ce2512fc0017 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:113:21 (libxul.so+0x79a6ff0)
    #22 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::ha196865f0f77f6da /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x79a6ff0)
    #23 std::panicking::try::do_call::hfd158dd2f8db9d62 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x79a6ff0)
    #24 std::panicking::try::h9fff7d68b92de90f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x79a6ff0)
    #25 std::panic::catch_unwind::h7958ccf06f12ae09 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x79a6ff0)
    #26 rayon_core::unwind::halt_unwinding::h7c50a424e9c63b4d /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/unwind.rs:17:5 (libxul.so+0x79a6ff0)
    #27 _$LT$rayon_core..job..StackJob$LT$L$C$F$C$R$GT$$u20$as$u20$rayon_core..job..Job$GT$::execute::hd15e747f71d35182 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:119:38 (libxul.so+0x79a6ff0)
    #28 rayon_core::job::JobRef::execute::h48df79685489e5cf /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:59:9 (libxul.so+0x7e67b07)
    #29 rayon_core::registry::WorkerThread::execute::h81f6c63920e7850c /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:735:9 (libxul.so+0x7e67b07)
    #30 rayon_core::registry::WorkerThread::wait_until_cold::h384edb5dc1abaa6a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:719:17 (libxul.so+0x7e67b07)
    #31 rayon_core::registry::WorkerThread::wait_until::h89c4deec4eec6db3 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:693:13 (libxul.so+0x7e69672)
    #32 rayon_core::registry::main_loop::hde06ad72fd6c2df9 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:813:5 (libxul.so+0x7e69672)
    #33 rayon_core::registry::ThreadBuilder::run::ha1860aaf6809b06a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:58:18 (libxul.so+0x7e69672)
    #34 _$LT$rayon_core..registry..DefaultSpawn$u20$as$u20$rayon_core..registry..ThreadSpawn$GT$::spawn::_$u7b$$u7b$closure$u7d$$u7d$::h5fd353ba7da3769a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:103:20 (libxul.so+0x7e69672)
    #35 std::sys_common::backtrace::__rust_begin_short_backtrace::hd6efe03a374d619f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/backtrace.rs:125:18 (libxul.so+0x7e69672)
    #36 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h7a4a7725c8d91b3d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:474:17 (libxul.so+0x7e6898f)
    #37 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h84178922f96f6f06 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x7e6898f)
    #38 std::panicking::try::do_call::h30bfd825f82c3a25 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x7e6898f)
    #39 std::panicking::try::hc53d555ee883faa9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x7e6898f)
    #40 std::panic::catch_unwind::h332fbd7f322c540f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x7e6898f)
    #41 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::h72e62b7ba5bd599e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:473:30 (libxul.so+0x7e6898f)
    #42 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::hd2e56c51834f0baf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x7e6898f)
    #43 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h7a4a7725c8d91b3d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:474:17 (libxul.so+0x7e6898f)
    #44 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h84178922f96f6f06 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x7e6898f)
    #45 std::panicking::try::do_call::h30bfd825f82c3a25 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x7e6898f)
    #46 std::panicking::try::hc53d555ee883faa9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x7e6898f)
    #47 std::panic::catch_unwind::h332fbd7f322c540f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x7e6898f)
    #48 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::h72e62b7ba5bd599e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:473:30 (libxul.so+0x7e6898f)
    #49 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::hd2e56c51834f0baf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x7e6898f)
    #50 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::hb4d0520786147807 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1307:9 (libxul.so+0x7f99566)
    #51 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::h7b3e75c823aaab91 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1307:9 (libxul.so+0x7f99566)
    #52 std::sys::unix::thread::Thread::new::thread_start::h4b687605f586dc2f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:71:17 (libxul.so+0x7f99566)
  Previous read of size 8 at 0x7b80001dc290 by thread T20:
    #0 core::ptr::read_volatile::haa39655a4a88dbcd /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ptr/mod.rs:1052:14 (libxul.so+0x7e66810)
    #1 crossbeam_deque::Buffer$LT$T$GT$::read::h5865b12fb0167aff /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:170:9 (libxul.so+0x7e66810)
    #2 crossbeam_deque::Stealer$LT$T$GT$::steal::h808a51c234aaa967 /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:706:29 (libxul.so+0x7e66810)
    #3 rayon_core::registry::WorkerThread::steal::_$u7b$$u7b$closure$u7d$$u7d$::h418f4135d93cdc62 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:765:27 (libxul.so+0x7e66810)
    #4 core::ops::function::impls::_$LT$impl$u20$core..ops..function..FnMut$LT$A$GT$$u20$for$u20$$RF$mut$u20$F$GT$::call_mut::h11e14ba54818f61c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:269:13 (libxul.so+0x7e66810)
    #5 core::iter::traits::iterator::Iterator::find_map::check::_$u7b$$u7b$closure$u7d$$u7d$::h0f9d16208ceaeb6c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/traits/iterator.rs:2257:32 (libxul.so+0x7e66810)
    #6 core::iter::adapters::filter_try_fold::_$u7b$$u7b$closure$u7d$$u7d$::h18bc8ee54432fff2 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/adapters/mod.rs:1078:44 (libxul.so+0x7e66810)
    #7 core::iter::traits::iterator::Iterator::try_fold::hb1a6d3827929fc03 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/traits/iterator.rs:1888:21 (libxul.so+0x7e6630c)
    #8 _$LT$core..iter..adapters..chain..Chain$LT$A$C$B$GT$$u20$as$u20$core..iter..traits..iterator..Iterator$GT$::try_fold::h1b5eba6c5108cc3a /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/adapters/chain.rs:109:19 (libxul.so+0x7e6630c)
    #9 _$LT$core..iter..adapters..Filter$LT$I$C$P$GT$$u20$as$u20$core..iter..traits..iterator..Iterator$GT$::try_fold::h86a441f3ced7f371 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/adapters/mod.rs:1127:9 (libxul.so+0x7e6630c)
    #10 core::iter::traits::iterator::Iterator::find_map::hdb365ca5aa672ef1 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/traits/iterator.rs:2263:9 (libxul.so+0x7e6630c)
    #11 _$LT$core..iter..adapters..FilterMap$LT$I$C$F$GT$$u20$as$u20$core..iter..traits..iterator..Iterator$GT$::next::h388ee40e5c8e7df7 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/iter/adapters/mod.rs:1245:9 (libxul.so+0x7e6630c)
    #12 rayon_core::registry::WorkerThread::steal::hec07927e3ddc416e /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:759:9 (libxul.so+0x7e6630c)
    #13 rayon_core::registry::WorkerThread::wait_until_cold::_$u7b$$u7b$closure$u7d$$u7d$::haf2fb3d32f5ce07c /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:715:29 (libxul.so+0x7e67aa3)
    #14 core::option::Option$LT$T$GT$::or_else::h5a04e3a4fd44543e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/option.rs:786:21 (libxul.so+0x7e67aa3)
    #15 rayon_core::registry::WorkerThread::wait_until_cold::h384edb5dc1abaa6a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:713:32 (libxul.so+0x7e67aa3)
    #16 rayon_core::registry::WorkerThread::wait_until::h89c4deec4eec6db3 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:693:13 (libxul.so+0x7e69672)
    #17 rayon_core::registry::main_loop::hde06ad72fd6c2df9 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:813:5 (libxul.so+0x7e69672)
    #18 rayon_core::registry::ThreadBuilder::run::ha1860aaf6809b06a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:58:18 (libxul.so+0x7e69672)
    #19 _$LT$rayon_core..registry..DefaultSpawn$u20$as$u20$rayon_core..registry..ThreadSpawn$GT$::spawn::_$u7b$$u7b$closure$u7d$$u7d$::h5fd353ba7da3769a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:103:20 (libxul.so+0x7e69672)
    #20 std::sys_common::backtrace::__rust_begin_short_backtrace::hd6efe03a374d619f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/backtrace.rs:125:18 (libxul.so+0x7e69672)
    #21 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h7a4a7725c8d91b3d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:474:17 (libxul.so+0x7e6898f)
    #22 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h84178922f96f6f06 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x7e6898f)
    #23 std::panicking::try::do_call::h30bfd825f82c3a25 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x7e6898f)
    #24 std::panicking::try::hc53d555ee883faa9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x7e6898f)
    #25 std::panic::catch_unwind::h332fbd7f322c540f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x7e6898f)
    #26 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::h72e62b7ba5bd599e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:473:30 (libxul.so+0x7e6898f)
    #27 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::hd2e56c51834f0baf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x7e6898f)
    #28 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h7a4a7725c8d91b3d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:474:17 (libxul.so+0x7e6898f)
    #29 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h84178922f96f6f06 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x7e6898f)
    #30 std::panicking::try::do_call::h30bfd825f82c3a25 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x7e6898f)
    #31 std::panicking::try::hc53d555ee883faa9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x7e6898f)
    #32 std::panic::catch_unwind::h332fbd7f322c540f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x7e6898f)
    #33 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::h72e62b7ba5bd599e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:473:30 (libxul.so+0x7e6898f)
    #34 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::hd2e56c51834f0baf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x7e6898f)
    #35 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::hb4d0520786147807 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1307:9 (libxul.so+0x7f99566)
    #36 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::h7b3e75c823aaab91 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1307:9 (libxul.so+0x7f99566)
    #37 std::sys::unix::thread::Thread::new::thread_start::h4b687605f586dc2f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:71:17 (libxul.so+0x7f99566)
  Location is heap block of size 4096 at 0x7b80001dc000 allocated by thread T21:
    #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:652:5 (firefox+0x54e5c)
    #1 std::sys::unix::alloc::_$LT$impl$u20$core..alloc..global..GlobalAlloc$u20$for$u20$std..alloc..System$GT$::alloc::h6641e4e4eed70206 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/alloc.rs:14:13 (libxul.so+0x7f97b2c)
    #2 __rdl_alloc /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/alloc.rs:356:13 (libxul.so+0x7f97b2c)
    #3 alloc::alloc::alloc::h8ef18e7b6be25dca /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/alloc.rs:84:14 (libxul.so+0x799edc3)
    #4 alloc::alloc::Global::alloc_impl::he32e5a11b898c446 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/alloc.rs:164:73 (libxul.so+0x799edc3)
    #5 _$LT$alloc..alloc..Global$u20$as$u20$core..alloc..AllocRef$GT$::alloc::h7d27e330cf455f9a /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/alloc.rs:224:9 (libxul.so+0x799edc3)
    #6 alloc::raw_vec::RawVec$LT$T$C$A$GT$::allocate_in::h49a35974dddb3acf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/raw_vec.rs:189:45 (libxul.so+0x799edc3)
    #7 alloc::raw_vec::RawVec$LT$T$C$A$GT$::with_capacity_in::h3d7faad911d1bf92 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/raw_vec.rs:130:9 (libxul.so+0x799edc3)
    #8 alloc::raw_vec::RawVec$LT$T$GT$::with_capacity::h168d7d1f303f602e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/raw_vec.rs:93:9 (libxul.so+0x799edc3)
    #9 alloc::vec::Vec$LT$T$GT$::with_capacity::h31a2205762cae784 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/vec.rs:363:20 (libxul.so+0x799edc3)
    #10 crossbeam_deque::Buffer$LT$T$GT$::alloc::h10518f997b5101d3 /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:135:21 (libxul.so+0x799edc3)
    #11 crossbeam_deque::Worker$LT$T$GT$::resize::h1300befb6a1a49c4 /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:382:19 (libxul.so+0x799edc3)
    #12 crossbeam_deque::Worker$LT$T$GT$::push::h1139dc10fa9a9c8e /builds/worker/checkouts/gecko/third_party/rust/crossbeam-deque/src/lib.rs:477:17 (libxul.so+0x79a0645)
    #13 rayon_core::registry::WorkerThread::push::h528eadb0cdbfbe1a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:664:9 (libxul.so+0x79a0645)
    #14 rayon_core::scope::ScopeFifo::spawn_fifo::hd8f803b3367693d4 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:506:21 (libxul.so+0x79a0645)
    #15 style::parallel::traverse_nodes::h5bd6ec0816547437 /builds/worker/checkouts/gecko/servo/components/style/parallel.rs:289:13 (libxul.so+0x79a0645)
    #16 style::driver::traverse_dom::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h3f2d263307b6e9b0 /builds/worker/checkouts/gecko/servo/components/style/driver.rs:144:25 (libxul.so+0x79a0645)
    #17 rayon_core::scope::scope_fifo::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h5037ee70177f3119 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:386:55 (libxul.so+0x79a0645)
    #18 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::hae12dc4a0f1d4ae1 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x79a0645)
    #19 std::panicking::try::do_call::h71484d875d98b86d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x79a0645)
    #20 std::panicking::try::h407b9bc97e2a8e3f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x79a0645)
    #21 std::panic::catch_unwind::h967dabd736f2595d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x79a0645)
    #22 rayon_core::unwind::halt_unwinding::h3e77146d4b4d59ab /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/unwind.rs:17:5 (libxul.so+0x79a0645)
    #23 rayon_core::scope::ScopeBase::execute_job_closure::hb46ab7e65144c1d5 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:563:15 (libxul.so+0x79a0645)
    #24 rayon_core::scope::ScopeBase::complete::hf899d7577043c3d1 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:538:22 (libxul.so+0x79a0645)
    #25 rayon_core::scope::scope_fifo::_$u7b$$u7b$closure$u7d$$u7d$::h8d125ac589fcd9f5 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:386:18 (libxul.so+0x79a0645)
    #26 rayon_core::registry::in_worker::hf631023195655992 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:853:13 (libxul.so+0x7995965)
    #27 rayon_core::scope::scope_fifo::h1eb3bfe0edc17ada /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/scope/mod.rs:384:5 (libxul.so+0x7995965)
    #28 style::driver::traverse_dom::_$u7b$$u7b$closure$u7d$$u7d$::h9da04e82961bc373 /builds/worker/checkouts/gecko/servo/components/style/driver.rs:142:21 (libxul.so+0x7995965)
    #29 rayon_core::thread_pool::ThreadPool::install::_$u7b$$u7b$closure$u7d$$u7d$::h2048656689da3d32 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/thread_pool/mod.rs:132:40 (libxul.so+0x7995965)
    #30 rayon_core::registry::Registry::in_worker_cold::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h4956136b4ded6306 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:501:21 (libxul.so+0x79a6ff0)
    #31 _$LT$rayon_core..job..StackJob$LT$L$C$F$C$R$GT$$u20$as$u20$rayon_core..job..Job$GT$::execute::call::_$u7b$$u7b$closure$u7d$$u7d$::hd9e4ce2512fc0017 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:113:21 (libxul.so+0x79a6ff0)
    #32 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::ha196865f0f77f6da /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x79a6ff0)
    #33 std::panicking::try::do_call::hfd158dd2f8db9d62 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x79a6ff0)
    #34 std::panicking::try::h9fff7d68b92de90f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x79a6ff0)
    #35 std::panic::catch_unwind::h7958ccf06f12ae09 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x79a6ff0)
    #36 rayon_core::unwind::halt_unwinding::h7c50a424e9c63b4d /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/unwind.rs:17:5 (libxul.so+0x79a6ff0)
    #37 _$LT$rayon_core..job..StackJob$LT$L$C$F$C$R$GT$$u20$as$u20$rayon_core..job..Job$GT$::execute::hd15e747f71d35182 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:119:38 (libxul.so+0x79a6ff0)
    #38 rayon_core::job::JobRef::execute::h48df79685489e5cf /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:59:9 (libxul.so+0x7e67b07)
    #39 rayon_core::registry::WorkerThread::execute::h81f6c63920e7850c /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:735:9 (libxul.so+0x7e67b07)
    #40 rayon_core::registry::WorkerThread::wait_until_cold::h384edb5dc1abaa6a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:719:17 (libxul.so+0x7e67b07)
    #41 rayon_core::registry::WorkerThread::wait_until::h89c4deec4eec6db3 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:693:13 (libxul.so+0x7e69672)
    #42 rayon_core::registry::main_loop::hde06ad72fd6c2df9 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:813:5 (libxul.so+0x7e69672)
    #43 rayon_core::registry::ThreadBuilder::run::ha1860aaf6809b06a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:58:18 (libxul.so+0x7e69672)
    #44 _$LT$rayon_core..registry..DefaultSpawn$u20$as$u20$rayon_core..registry..ThreadSpawn$GT$::spawn::_$u7b$$u7b$closure$u7d$$u7d$::h5fd353ba7da3769a /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:103:20 (libxul.so+0x7e69672)
    #45 std::sys_common::backtrace::__rust_begin_short_backtrace::hd6efe03a374d619f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/backtrace.rs:125:18 (libxul.so+0x7e69672)
    #46 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h7a4a7725c8d91b3d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:474:17 (libxul.so+0x7e6898f)
    #47 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h84178922f96f6f06 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x7e6898f)
    #48 std::panicking::try::do_call::h30bfd825f82c3a25 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x7e6898f)
    #49 std::panicking::try::hc53d555ee883faa9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x7e6898f)
    #50 std::panic::catch_unwind::h332fbd7f322c540f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x7e6898f)
    #51 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::h72e62b7ba5bd599e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:473:30 (libxul.so+0x7e6898f)
    #52 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::hd2e56c51834f0baf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x7e6898f)
    #53 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h7a4a7725c8d91b3d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:474:17 (libxul.so+0x7e6898f)
    #54 _$LT$std..panic..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h84178922f96f6f06 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:322:9 (libxul.so+0x7e6898f)
    #55 std::panicking::try::do_call::h30bfd825f82c3a25 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:381:40 (libxul.so+0x7e6898f)
    #56 std::panicking::try::hc53d555ee883faa9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:345:19 (libxul.so+0x7e6898f)
    #57 std::panic::catch_unwind::h332fbd7f322c540f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:396:14 (libxul.so+0x7e6898f)
    #58 std::thread::Builder::spawn_unchecked::_$u7b$$u7b$closure$u7d$$u7d$::h72e62b7ba5bd599e /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:473:30 (libxul.so+0x7e6898f)
    #59 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::hd2e56c51834f0baf /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x7e6898f)
    #60 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::hb4d0520786147807 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1307:9 (libxul.so+0x7f99566)
    #61 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::h7b3e75c823aaab91 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1307:9 (libxul.so+0x7f99566)
    #62 std::sys::unix::thread::Thread::new::thread_start::h4b687605f586dc2f /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:71:17 (libxul.so+0x7f99566)
  Thread T21 'StyleThread#1' (tid=1683, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5668b)
    #1 std::sys::unix::thread::Thread::new::he0fcb8382fb479a0 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:50:19 (libxul.so+0x7f99135)
    #2 std::thread::Builder::spawn_unchecked::h63d893e89c7c9d74 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:498:22 (libxul.so+0x7e68397)
    #3 std::thread::Builder::spawn::h6625ded80a89ceec /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:381:18 (libxul.so+0x7e68397)
    #4 _$LT$rayon_core..registry..DefaultSpawn$u20$as$u20$rayon_core..registry..ThreadSpawn$GT$::spawn::hfcb9df3cb34fd250 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:103:9 (libxul.so+0x7e68397)
    #5 rayon_core::registry::Registry::new::h406ff6f83b9cc1db /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:259:29 (libxul.so+0x80c6a3c)
    #6 rayon_core::thread_pool::ThreadPool::build::hf931f3ea3be3d774 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/thread_pool/mod.rs:70:24 (libxul.so+0x80c6a3c)
    #7 rayon_core::ThreadPoolBuilder$LT$S$GT$::build::h6f7dd8d288fd9bfb /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/lib.rs:216:9 (libxul.so+0x80c6a3c)
    #8 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::__static_ref_initialize::h1bc737f04f0d69ea /builds/worker/checkouts/gecko/servo/components/style/global_style_data.rs:152:27 (libxul.so+0x80c6a3c)
    #9 core::ops::function::FnOnce::call_once::hef571ad05d519629 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x80c6a3c)
    #10 lazy_static::lazy::Lazy$LT$T$GT$::get::_$u7b$$u7b$closure$u7d$$u7d$::hb36a44841e5ac618 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/inline_lazy.rs:31:29 (libxul.so+0x80c6a3c)
    #11 std::sync::once::Once::call_once::_$u7b$$u7b$closure$u7d$$u7d$::h47776a005c0ca92d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:261:41 (libxul.so+0x80c6a3c)
    #12 std::sync::once::Once::call_inner::h9118e984e86aa9c3 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:419:21 (libxul.so+0x7f8d5c2)
    #13 std::sync::once::Once::call_once::h3c43825f28d2d850 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:261:9 (libxul.so+0x82d3e2d)
    #14 lazy_static::lazy::Lazy$LT$T$GT$::get::hc499ac85bd885c1d /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/inline_lazy.rs:30:9 (libxul.so+0x82d3e2d)
    #15 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::__stability::h0988ae67ecd6ae65 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:142:21 (libxul.so+0x82d3e2d)
    #16 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::h10afa761e15d5331 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:144:17 (libxul.so+0x82d3e2d)
    #17 geckoservo::glue::traverse_subtree::h38f9530a0a3f8209 /builds/worker/checkouts/gecko/servo/ports/geckolib/glue.rs:256:31 (libxul.so+0x798a4ac)
    #18 Servo_TraverseSubtree /builds/worker/checkouts/gecko/servo/ports/geckolib/glue.rs:326:5 (libxul.so+0x7989f75)
    #19 mozilla::ServoStyleSet::StyleNewSubtree(mozilla::dom::Element*) /builds/worker/checkouts/gecko/layout/style/ServoStyleSet.cpp:806:7 (libxul.so+0x4d0293d)
    #20 nsCSSFrameConstructor::ConstructDocElementFrame(mozilla::dom::Element*) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:2166:29 (libxul.so+0x4de8c29)
    #21 nsCSSFrameConstructor::ContentRangeInserted(nsIContent*, nsIContent*, nsCSSFrameConstructor::InsertionKind) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:6899:9 (libxul.so+0x4df9c5c)
    #22 nsCSSFrameConstructor::ContentInserted(nsIContent*, nsCSSFrameConstructor::InsertionKind) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:6817:3 (libxul.so+0x4df9841)
    #23 mozilla::PresShell::Initialize() /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:1892:26 (libxul.so+0x4d990a9)
    #24 nsContentSink::StartLayout(bool) /builds/worker/checkouts/gecko/dom/base/nsContentSink.cpp:1140:30 (libxul.so+0x25b88c6)
    #25 HTMLContentSink::OpenBody() /builds/worker/checkouts/gecko/dom/html/nsHTMLContentSink.cpp:776:3 (libxul.so+0x3abd183)
    #26 HTMLContentSink::OpenContainer(nsIHTMLContentSink::ElementType) /builds/worker/checkouts/gecko/dom/html/nsHTMLContentSink.cpp:795:12 (libxul.so+0x3abd1d1)
    #27 non-virtual thunk to HTMLContentSink::OpenContainer(nsIHTMLContentSink::ElementType) /builds/worker/checkouts/gecko/dom/html/nsHTMLContentSink.cpp (libxul.so+0x3abd372)
    #28 CNavDTD::BuildModel(nsITokenizer*, nsIContentSink*) /builds/worker/checkouts/gecko/parser/htmlparser/CNavDTD.cpp:36:14 (libxul.so+0x1b9ad8d)
    #29 BuildModel /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp:1058:22 (libxul.so+0x1ba33e1)
    #30 nsParser::ResumeParse(bool, bool, bool) /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp:963:18 (libxul.so+0x1ba33e1)
    #31 OnStopRequest /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp:1352:10 (libxul.so+0x1ba5d10)
    #32 non-virtual thunk to nsParser::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp (libxul.so+0x1ba5d10)
    #33 nsDocumentOpenInfo::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsURILoader.cpp:215:15 (libxul.so+0x1b1f7c1)
    #34 nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp:853:16 (libxul.so+0xcbb9b5)
    #35 non-virtual thunk to nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp (libxul.so+0xcbbb32)
    #36 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:649:16 (libxul.so+0xce2513)
    #37 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:397:21 (libxul.so+0xce1662)
    #38 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xce2799)
    #39 RunAsyncWaitCallback /builds/worker/checkouts/gecko/xpcom/io/NonBlockingAsyncInputStream.cpp:397:13 (libxul.so+0xb1230c)
    #40 mozilla::NonBlockingAsyncInputStream::AsyncWaitRunnable::Run() /builds/worker/checkouts/gecko/xpcom/io/NonBlockingAsyncInputStream.cpp:33:14 (libxul.so+0xb1230c)
    #41 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:452:16 (libxul.so+0xb71572)
    #42 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:732:26 (libxul.so+0xb6f540)
    #43 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:591:15 (libxul.so+0xb6e1a6)
    #44 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:375:36 (libxul.so+0xb6e444)
    #45 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:122:37 (libxul.so+0xb74574)
    #46 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb74574)
    #47 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb8556a)
    #48 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb8b222)
    #49 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x147b1bd)
    #50 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x147bc5b)
    #51 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x140694c)
    #52 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x140694c)
    #53 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x140694c)
    #54 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4aaaab3)
    #55 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:902:20 (libxul.so+0x66fbe19)
    #56 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x147bc0a)
    #57 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x140694c)
    #58 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x140694c)
    #59 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x140694c)
    #60 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:733:34 (libxul.so+0x66fbb9a)
    #61 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6703902)
    #62 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f2)
    #63 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:305:18 (firefox+0xc78f2)
  Thread T20 'StyleThread#0' (tid=1682, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5668b)
    #1 std::sys::unix::thread::Thread::new::he0fcb8382fb479a0 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:50:19 (libxul.so+0x7f99135)
    #2 std::thread::Builder::spawn_unchecked::h63d893e89c7c9d74 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:498:22 (libxul.so+0x7e68397)
    #3 std::thread::Builder::spawn::h6625ded80a89ceec /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:381:18 (libxul.so+0x7e68397)
    #4 _$LT$rayon_core..registry..DefaultSpawn$u20$as$u20$rayon_core..registry..ThreadSpawn$GT$::spawn::hfcb9df3cb34fd250 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:103:9 (libxul.so+0x7e68397)
    #5 rayon_core::registry::Registry::new::h406ff6f83b9cc1db /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:259:29 (libxul.so+0x80c6a3c)
    #6 rayon_core::thread_pool::ThreadPool::build::hf931f3ea3be3d774 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/thread_pool/mod.rs:70:24 (libxul.so+0x80c6a3c)
    #7 rayon_core::ThreadPoolBuilder$LT$S$GT$::build::h6f7dd8d288fd9bfb /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/lib.rs:216:9 (libxul.so+0x80c6a3c)
    #8 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::__static_ref_initialize::h1bc737f04f0d69ea /builds/worker/checkouts/gecko/servo/components/style/global_style_data.rs:152:27 (libxul.so+0x80c6a3c)
    #9 core::ops::function::FnOnce::call_once::hef571ad05d519629 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:227:5 (libxul.so+0x80c6a3c)
    #10 lazy_static::lazy::Lazy$LT$T$GT$::get::_$u7b$$u7b$closure$u7d$$u7d$::hb36a44841e5ac618 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/inline_lazy.rs:31:29 (libxul.so+0x80c6a3c)
    #11 std::sync::once::Once::call_once::_$u7b$$u7b$closure$u7d$$u7d$::h47776a005c0ca92d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:261:41 (libxul.so+0x80c6a3c)
    #12 std::sync::once::Once::call_inner::h9118e984e86aa9c3 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:419:21 (libxul.so+0x7f8d5c2)
    #13 std::sync::once::Once::call_once::h3c43825f28d2d850 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:261:9 (libxul.so+0x82d3e2d)
    #14 lazy_static::lazy::Lazy$LT$T$GT$::get::hc499ac85bd885c1d /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/inline_lazy.rs:30:9 (libxul.so+0x82d3e2d)
    #15 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::__stability::h0988ae67ecd6ae65 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:142:21 (libxul.so+0x82d3e2d)
    #16 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::h10afa761e15d5331 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:144:17 (libxul.so+0x82d3e2d)
    #17 geckoservo::glue::traverse_subtree::h38f9530a0a3f8209 /builds/worker/checkouts/gecko/servo/ports/geckolib/glue.rs:256:31 (libxul.so+0x798a4ac)
    #18 Servo_TraverseSubtree /builds/worker/checkouts/gecko/servo/ports/geckolib/glue.rs:326:5 (libxul.so+0x7989f75)
    #19 mozilla::ServoStyleSet::StyleNewSubtree(mozilla::dom::Element*) /builds/worker/checkouts/gecko/layout/style/ServoStyleSet.cpp:806:7 (libxul.so+0x4d0293d)
    #20 nsCSSFrameConstructor::ConstructDocElementFrame(mozilla::dom::Element*) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:2166:29 (libxul.so+0x4de8c29)
    #21 nsCSSFrameConstructor::ContentRangeInserted(nsIContent*, nsIContent*, nsCSSFrameConstructor::InsertionKind) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:6899:9 (libxul.so+0x4df9c5c)
    #22 nsCSSFrameConstructor::ContentInserted(nsIContent*, nsCSSFrameConstructor::InsertionKind) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:6817:3 (libxul.so+0x4df9841)
    #23 mozilla::PresShell::Initialize() /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:1892:26 (libxul.so+0x4d990a9)
    #24 nsContentSink::StartLayout(bool) /builds/worker/checkouts/gecko/dom/base/nsContentSink.cpp:1140:30 (libxul.so+0x25b88c6)
    #25 HTMLContentSink::OpenBody() /builds/worker/checkouts/gecko/dom/html/nsHTMLContentSink.cpp:776:3 (libxul.so+0x3abd183)
    #26 HTMLContentSink::OpenContainer(nsIHTMLContentSink::ElementType) /builds/worker/checkouts/gecko/dom/html/nsHTMLContentSink.cpp:795:12 (libxul.so+0x3abd1d1)
    #27 non-virtual thunk to HTMLContentSink::OpenContainer(nsIHTMLContentSink::ElementType) /builds/worker/checkouts/gecko/dom/html/nsHTMLContentSink.cpp (libxul.so+0x3abd372)
    #28 CNavDTD::BuildModel(nsITokenizer*, nsIContentSink*) /builds/worker/checkouts/gecko/parser/htmlparser/CNavDTD.cpp:36:14 (libxul.so+0x1b9ad8d)
    #29 BuildModel /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp:1058:22 (libxul.so+0x1ba33e1)
    #30 nsParser::ResumeParse(bool, bool, bool) /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp:963:18 (libxul.so+0x1ba33e1)
    #31 OnStopRequest /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp:1352:10 (libxul.so+0x1ba5d10)
    #32 non-virtual thunk to nsParser::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/parser/htmlparser/nsParser.cpp (libxul.so+0x1ba5d10)
    #33 nsDocumentOpenInfo::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsURILoader.cpp:215:15 (libxul.so+0x1b1f7c1)
    #34 nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp:853:16 (libxul.so+0xcbb9b5)
    #35 non-virtual thunk to nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp (libxul.so+0xcbbb32)
    #36 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:649:16 (libxul.so+0xce2513)
    #37 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:397:21 (libxul.so+0xce1662)
    #38 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xce2799)
    #39 RunAsyncWaitCallback /builds/worker/checkouts/gecko/xpcom/io/NonBlockingAsyncInputStream.cpp:397:13 (libxul.so+0xb1230c)
    #40 mozilla::NonBlockingAsyncInputStream::AsyncWaitRunnable::Run() /builds/worker/checkouts/gecko/xpcom/io/NonBlockingAsyncInputStream.cpp:33:14 (libxul.so+0xb1230c)
    #41 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:452:16 (libxul.so+0xb71572)
    #42 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:732:26 (libxul.so+0xb6f540)
    #43 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:591:15 (libxul.so+0xb6e1a6)
    #44 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:375:36 (libxul.so+0xb6e444)
    #45 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:122:37 (libxul.so+0xb74574)
    #46 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb74574)
    #47 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb8556a)
    #48 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb8b222)
    #49 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x147b1bd)
    #50 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x147bc5b)
    #51 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x140694c)
    #52 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x140694c)
    #53 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x140694c)
    #54 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4aaaab3)
    #55 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:902:20 (libxul.so+0x66fbe19)
    #56 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x147bc0a)
    #57 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x140694c)
    #58 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x140694c)
    #59 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x140694c)
    #60 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:733:34 (libxul.so+0x66fbb9a)
    #61 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6703902)
    #62 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f2)
    #63 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:305:18 (firefox+0xc78f2)
SUMMARY: ThreadSanitizer: data race /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ptr/mod.rs:1124:9 in core::ptr::write_volatile::hace9eaecd10506d0
==================
A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
error: address range table at offset 0x5bd0 has an invalid tuple (length = 0) at offset 0x5bf0
1607813374408	Marionette	TRACE	Received observer notification xpcom-will-shutdown
1607813374408	Marionette	INFO	Stopped listening on port 2828
1607813374409	Marionette	DEBUG	Marionette stopped listening
```

---

## Comment 2 by dveditz@mozilla.com
*2020-12-16T22:21:37Z*

How does rust have races-I thought it was designed for concurrency and memory safety?

Andrew suggests there might be some rust primitive tsan doesn't know about, but if it's really a race that is concerning.

---

## Comment 3 by a.beingessner@gmail.com
*2020-12-16T23:57:16Z*

I think we need to add some more entries to [the supression](https://searchfox.org/mozilla-central/source/mozglue/build/TsanOptions.cpp#184) for https://github.com/rayon-rs/rayon/issues/812.

---

## Comment 4 by choller@mozilla.com
*2020-12-17T08:04:50Z*

(In reply to Daniel Veditz [:dveditz] from comment #2)
> How does rust have races-I thought it was designed for concurrency and memory safety?
> 
> Andrew suggests there might be some rust primitive tsan doesn't know about, but if it's really a race that is concerning.

Alexis' link has the details, but these are real data races. As far as I understand, they are intended and the rayon/crossbeam code is designed this way for performance reasons. Fwiw, we also found other data races before in Rust code that were real bugs. Even though Rust is designed for this purpose, you can still use unsafe.

In my opinion, the code in question should add synchronization when TSan is active, otherwise it will be really difficult to work with this code in the codebase. But until that has happened, we can add more suppressions.

---

## Comment 5 by a.beingessner@gmail.com
*2020-12-17T14:25:12Z*

Well it's 50/50 -- there is a real benign race in the design, but it also relies on fences for its epoch system. I'm not sure the latter can be made tsan-friendly.

---

## Comment 6 by choller@mozilla.com
*2020-12-17T14:57:24Z*

(In reply to Alexis Beingessner [:Gankra] from comment #5)
> but it also relies on fences for its epoch system. I'm not sure the latter can be made tsan-friendly.

Fences can be replaced with atomics for TSan, just like we did elsewhere already, right?

---

## Comment 7 by a.beingessner@gmail.com
*2020-12-17T14:58:05Z*

Created attachment 9193736
Bug 1682143 - Add a few more variants of the crossbeam supression. r?decoder

---

## Comment 8 by a.beingessner@gmail.com
*2020-12-17T15:26:29Z*

(In reply to Christian Holler (:decoder) from comment #6)
> (In reply to Alexis Beingessner [:Gankra] from comment #5)
> > but it also relies on fences for its epoch system. I'm not sure the latter can be made tsan-friendly.
> 
> Fences can be replaced with atomics for TSan, just like we did elsewhere already, right?

This is where my knowledge of concurrency primitives and tsan gets fuzzy, unfortunately. I don't know to what extent loading/storing any particular value "matters" to each model, and how fences are different in that regard.

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2020-12-18T21:49:14Z*

Add a few more variants of the crossbeam supression. r=decoder 
https://hg.mozilla.org/integration/autoland/rev/c52247745b79c9995b946996eb09657c80ff7681
https://hg.mozilla.org/mozilla-central/rev/c52247745b79

---
