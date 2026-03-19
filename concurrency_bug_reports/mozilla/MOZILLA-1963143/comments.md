# Comments for MOZILLA-1963143

## Comment 0 by felash@gmail.com
*2025-04-28T17:30:27Z*

STR:
1. Have an artifact build.
2. Start the profiler in it.
3. Go to a non-trivial website such as youube.com, play with it at least a few seconds.
4. Capture the profile.

=> Notice it takes at least 30 seconds before getting a new tab.

I believe it is related to both bug 1958201 that increased the timeout to 15 seconds, and bug 1938145 (maybe).

---

## Comment 1 by cdenizet@mozilla.com
*2025-05-08T18:38:30Z*

I experiment the same thing when profiling the load of a pdf.
Here is the profile I got while loading a local pdf:
https://share.firefox.dev/4m2Gj97
the `file://` content process and the worker tracks are missing, so in my case the profiler is unusable.

---

## Comment 2 by mstange.moz@gmail.com
*2025-05-08T19:48:28Z*

Here's a profile I captured using samply: https://share.firefox.dev/42Qz1xy

The "GatherProfileThread" thread is holding the profiler state lock, and calls `gecko_profiler_serialize_marker_for_tag`, which blocks on the `submetric_maps::LABELED_METRICS_TO_IDS` rwlock.

I can't see which thread is holding the `submetric_maps::LABELED_METRICS_TO_IDS` lock.

The "BHMgr Monitor" thread is holding `BackgroundHangThread::mManager->mLock` and calls `profiler_suspend_and_sample_thread`, which blocks on the profiler state lock.

Is there a thread which is holding the `submetric_maps::LABELED_METRICS_TO_IDS` lock and tries to grab the BHMgR lock?

---

## Comment 3 by mstange.moz@gmail.com
*2025-05-09T19:59:08Z*

Created attachment 9486695
bt all

---

## Comment 4 by mstange.moz@gmail.com
*2025-05-09T21:20:25Z*

(In reply to Markus Stange [:mstange] from comment #2)
> I can't see which thread is holding the `submetric_maps::LABELED_METRICS_TO_IDS` lock.

It's the same thread. The deadlock happens within the GatherProfileThread.

I think the function `get_metric_metadata_by_id` just always deadlocks when called for a `LabeledCounterMetric` - it grabs a readlock for `submetric_maps::LABELED_METRICS_TO_IDS`, and while holding it, then also grabs a write lock on the same thread.

Specifically, `get_base_metric_metadata_by_id` has a locked `map` variable which is still in scope when it calls `labeled.get`:

https://searchfox.org/mozilla-central/rev/c3a321dcf29b1e209c6b6b1a612b8abe1b604926/toolkit/components/glean/api/src/private/metric_getter.rs#537-552
```rust
let map =
    crate::metrics::__glean_metric_maps::submetric_maps::LABELED_METRICS_TO_IDS
        .read()
        .or(Err(
            crate::private::LookupError::FOGSubmetricMapLockWasPoisoned,
        ))?;

// Iterate over the hash table to find the ID, and extract the
// corresponding label.
let label = map
    .iter()
    .find(|((id, _), _)| id == id)
    .map(|((_, label), _)| label.clone())
    .ok_or(crate::private::LookupError::ReverseSubmetricLookupFailed)?;

let metric = labeled.get(label.as_ref());
```

And then `submetric_for_id` grabs the write lock.

https://searchfox.org/mozilla-central/rev/c3a321dcf29b1e209c6b6b1a612b8abe1b604926/toolkit/components/glean/api/src/private/labeled.rs#51-53

Deadlock stack:

```
std::sys::sync::thread_parking::darwin::Parker::park [library/std/src/sys/sync/thread_parking/darwin.rs]
std::thread::Thread::park [library/std/src/thread/mod.rs]
std::sys::sync::rwlock::queue::Node::wait [library/std/src/sys/sync/rwlock/queue.rs]
std::sys::sync::rwlock::queue::RwLock::lock_contended [library/std/src/sys/sync/rwlock/queue.rs]
std::sys::sync::rwlock::queue::RwLock::write [/builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/sync/rwlock/queue.rs]
std::sync::poison::rwlock::RwLock<T>::write [/builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/poison/rwlock.rs]
firefox_on_glean::private::labeled::private::submetric_id_for [toolkit/components/glean/api/src/private/labeled.rs]
<firefox_on_glean::private::labeled_counter::LabeledCounterMetric as firefox_on_glean::private::labeled::private::Sealed>::from_glean_metric [toolkit/components/glean/api/src/private/labeled.rs]
<firefox_on_glean::private::labeled::LabeledMetric<U,E> as glean_core::traits::labeled::Labeled<alloc::sync::Arc<U>>>::get [toolkit/components/glean/api/src/private/labeled.rs]
firefox_on_glean::private::labeled::LabeledMetric<U,E>::get [toolkit/components/glean/api/src/private/labeled.rs]
<firefox_on_glean::private::labeled_counter::LabeledCounterMetric as firefox_on_glean::private::metric_getter::MetricMetadataGetterImpl>::get_base_metric_metadata_by_id [toolkit/components/glean/api/src/private/metric_getter.rs]
<MetricT as firefox_on_glean::private::metric_getter::MetricMetadataGetter>::get_metric_metadata_by_id [toolkit/components/glean/api/src/private/metric_getter.rs]
firefox_on_glean::private::profiler_utils::stream_identifiers_by_id [toolkit/components/glean/api/src/private/mod.rs]
<firefox_on_glean::private::profiler_utils::IntLikeMetricMarker<MetricT,T> as gecko_profiler::marker::ProfilerMarker>::stream_json_marker_data [toolkit/components/glean/api/src/private/mod.rs]
gecko_profiler::marker::transmute_and_stream [tools/profiler/rust-api/src/marker/mod.rs]
gecko_profiler_serialize_marker_for_tag [tools/profiler/rust-api/src/gecko_bindings/glue.rs]
StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_2::operator()(unsigned char) const [tools/profiler/core/ProfileBufferEntry.cpp]
mozilla::base_profiler_markers_detail::DeserializeAfterKindAndStream<StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_0, StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_1, StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_2>(mozilla::ProfileBufferEntryReader&, StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_0&&, StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_1&&, StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&)::$_2&&) [mozglue/baseprofiler/public/BaseProfilerMarkersDetail.h]
StreamMarkerAfterKind(mozilla::ProfileBufferEntryReader&, ProcessStreamingContext&) [tools/profiler/core/ProfileBufferEntry.cpp]
EntryGetter::ReadLegacyOrEnd() [tools/profiler/core/ProfileBufferEntry.cpp]
EntryGetter::ReadUntilLegacyOrEnd() [tools/profiler/core/ProfileBufferEntry.cpp]
ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}::operator()(mozilla::ProfileChunkedBuffer::Reader*) const [tools/profiler/core/ProfileBufferEntry.cpp]
mozilla::ProfileChunkedBuffer::Read<ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}>(ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}&&) const::{lambda(mozilla::ProfileBufferChunk const*)#1}::operator()(mozilla::ProfileBufferChunk const*) const [mozglue/baseprofiler/public/ProfileChunkedBuffer.h]
mozilla::ProfileBufferChunkManager::PeekExtantReleasedChunks<mozilla::ProfileChunkedBuffer::Read<ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}>(ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}&&) const::{lambda(mozilla::ProfileBufferChunk const*)#1}>(mozilla::ProfileChunkedBuffer::Read<ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}>(ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}&&) const::{lambda(mozilla::ProfileBufferChunk const*)#1}&&) [mozglue/baseprofiler/public/ProfileBufferChunkManager.h]
mozilla::ProfileChunkedBuffer::Read<ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}>(ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const::{lambda(mozilla::ProfileChunkedBuffer::Reader*)#1}&&) const [mozglue/baseprofiler/public/ProfileChunkedBuffer.h]
ProfileBuffer::DoStreamSamplesAndMarkersToJSON<ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&>(mozilla::FailureLatch&, ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const::$_0&, double, ProcessStreamingContext*, mozilla::ProgressLogger) const [tools/profiler/core/ProfileBufferEntry.cpp]
ProfileBuffer::StreamSamplesAndMarkersToJSON(ProcessStreamingContext&, mozilla::ProgressLogger) const [tools/profiler/core/ProfileBufferEntry.cpp]
locked_profiler_stream_json_for_this_process(PSAutoLock const&, mozilla::baseprofiler::SpliceableJSONWriter&, double, PreRecordedMetaInformation const&, bool, ProfilerCodeAddressService*, mozilla::ProgressLogger) [tools/profiler/core/platform.cpp]
do_profiler_stream_json_for_this_process(mozilla::baseprofiler::SpliceableJSONWriter&, double, bool, ProfilerCodeAddressService*, mozilla::ProgressLogger) [tools/profiler/core/platform.cpp]
profiler_stream_json_for_this_process(mozilla::baseprofiler::SpliceableJSONWriter&, double, bool, ProfilerCodeAddressService*, mozilla::ProgressLogger) [tools/profiler/core/platform.cpp]
WriteProfileToJSONWriter(mozilla::baseprofiler::SpliceableChunkedJSONWriter&, double, bool, ProfilerCodeAddressService*, mozilla::ProgressLogger) [tools/profiler/core/platform.cpp]
profiler_get_profile_json(mozilla::baseprofiler::SpliceableChunkedJSONWriter&, double, bool, mozilla::ProgressLogger) [tools/profiler/core/platform.cpp]
mozilla::ProfilerChild::GatherProfileThreadFunction(void*) [tools/profiler/gecko/ProfilerChild.cpp]
_pt_root [nsprpub/pr/src/pthreads/ptthread.c]
_pthread_start [libsystem_pthread.dylib]
```

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2025-05-09T21:42:31Z*

Set release status flags based on info from the regressing bug 1938145

---

## Comment 6 by mstange.moz@gmail.com
*2025-05-11T02:09:26Z*

There's another mistake in this code; the line `.find(|((id, _), _)| id == id)` can't be working correctly, this function always returns true.

---

## Comment 7 by mstange.moz@gmail.com
*2025-05-11T02:17:41Z*

Created attachment 9486777
Bug 1963143 - Fix deadlock in get_metric_metadata_by_id r?mstange


This patch does the following:

- Add two comments warning about opportunities for deadlocks
- Shorten the duration for which the `LABELED_METRICS_TO_IDS` read lock
  is held, by moving the `map` variable into a smaller scope. This should
  fix the deadlock.
- Fix the label string lookup by making it so that the `id` variable is no
  longer shadowed by the lambda argument
- Remove an unnecessary `clone()` call for the label string

This patch is untested - I haven't looked into how to exercise this code path.
The deadlock is hit on artifact builds but I'm not sure how to test this fix
in an artifact build environment.
Also, somebody should write a test because clearly this code needs some test coverage.

---

## Comment 8 by mstange.moz@gmail.com
*2025-05-11T02:21:40Z*

I've put up a patch but I'd like somebody else to take it from here. Florian, can you take on the rest of the work or find somebody to do it?
Specifically, it needs to be validated whether the patch actually fixes the deadlock, and a test needs to be written.

---

## Comment 9 by florian@mozilla.com
*2025-05-12T13:41:50Z*

Chris, do you know why the existing tests didn't catch this deadlock?

---

## Comment 10 by mstange.moz@gmail.com
*2025-05-12T16:19:47Z*

Another question for chutten: Do you have a suggestion for a "disable the bad code path" fix that we could land immediately?

---

## Comment 11 by chutten@mozilla.com
*2025-05-12T18:55:29Z*

(In reply to Florian Quèze [:florian] from comment #9)
> Chris, do you know why the existing tests didn't catch this deadlock?

The existing `test_ProfilerMarkers.js` didn't catch this because it's skipped on artifact builds (bug 1945662)

(In reply to Markus Stange [:mstange] from comment #10)
> Another question for chutten: Do you have a suggestion for a "disable the bad code path" fix that we could land immediately?

Your patch appears sound and is nearly minimal, but I haven't tested it.

---

## Comment 12 by mstange.moz@gmail.com
*2025-05-12T19:07:57Z*

How can I test the patch? Also, what makes artifact builds special? How do you usually check that glean changes don't break artifact builds?

---

## Comment 13 by chutten@mozilla.com
*2025-05-12T19:19:41Z*

Artifact builds are special in a lot of ways, but the most relevant to Firefox on Glean is [the runtime metrics registration subsystem "JOG"](https://firefox-source-docs.mozilla.org/toolkit/components/glean/dev/jog.html). (Basically, people developing using artifact builds want to be able to add, change, and remove metrics definitions in JS code, but we do a lot of codegen at _compile_ time to make FOG work.) Supporting artifact builds involves some different complexity than supporting compiled builds.

To test FOG-specific artifact differences, we [have instructions](https://firefox-source-docs.mozilla.org/toolkit/components/glean/dev/jog.html#testing), but those only fool FOG into thinking it's an artifact build, so it won't catch everything.

I think I have an idea for resolving this bug. With your permission, I'll take your patch and whip up a test that'll cover this case and get it running locally.

---

## Comment 14 by mstange.moz@gmail.com
*2025-05-12T19:34:11Z*

Please do, thank you!

---

## Comment 15 by chutten@mozilla.com
*2025-05-12T20:01:00Z*

(In reply to Chris H-C :chutten from comment #11)
> (In reply to Florian Quèze [:florian] from comment #9)
> > Chris, do you know why the existing tests didn't catch this deadlock?
> 
> The existing `test_ProfilerMarkers.js` didn't catch this because it's skipped on artifact builds (bug 1945662)

Actually, we have `_jog` variants of each test in there that ought to catch runtime-registered metrics just fine on full builds. I'm going to have to investigate further here.

---

## Comment 16 by mstange.moz@gmail.com
*2025-05-12T20:04:05Z*

These tests would only catch the deadlock if they capture a profile. Do they?

`glean::private::profiler_utils::stream_identifiers_by_id` is the only caller of the `get_metric_metadata_by_id`.

---

## Comment 17 by chutten@mozilla.com
*2025-05-12T20:48:07Z*

`test_ProfilerMarkers.js` does indeed capture a profile.

But I've found the hole. The only time that code is run is if it's a submetric with a base id (instead of a submetric id) and those are only created in child processes. Writing a quick test for just this case (and going to file a follow-up to test the rest of the cases exhaustively under IPC) and I'll have this up for review.

---

## Comment 18 by pulsebot@bmo.tld
*2025-05-13T18:39:18Z*

Pushed by chutten@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f2ebb3e5c62f
Fix deadlock in get_metric_metadata_by_id r=mstange

---

## Comment 19 by chorotan@mozilla.com
*2025-05-14T09:38:57Z*

https://hg.mozilla.org/mozilla-central/rev/f2ebb3e5c62f

---

## Comment 20 by release-mgmt-account-bot@mozilla.tld
*2025-05-14T12:03:36Z*

The patch landed in nightly and beta is affected.
:chutten, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
  - See https://wiki.mozilla.org/Release_Management/Requesting_an_Uplift for documentation on how to request an uplift.
- If no, please set `status-firefox139` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 21 by chutten@mozilla.com
*2025-05-14T14:14:15Z*

I'm happy to nominate for uplift if it's verified on Nightly. :mstange, does this fix the problem?

---

## Comment 22 by chutten@mozilla.com
*2025-05-14T14:15:55Z*

(though today's the final day for uplifts, so if we're going to do this we'd better get a wriggle on)

---

## Comment 23 by cdenizet@mozilla.com
*2025-05-14T15:43:42Z*

I just tested with a local artifact build to profile a pdf loading and it works like a charm.

---

## Comment 24 by chutten@mozilla.com
*2025-05-14T15:56:57Z*

Wonderful, I'll push the buttons to request uplift.

---

## Comment 25 by chutten@mozilla.com
*2025-05-14T16:00:01Z*

Created attachment 9487764
Bug 1963143 - Fix deadlock in get_metric_metadata_by_id r?mstange


This patch does the following:

- Add two comments warning about opportunities for deadlocks
- Shorten the duration for which the `LABELED_METRICS_TO_IDS` read lock
  is held, by moving the `map` variable into a smaller scope. This should
  fix the deadlock.
- Fix the label string lookup by making it so that the `id` variable is no
  longer shadowed by the lambda argument
- Remove an unnecessary `clone()` call for the label string
- Allow most profile marker tests to run on artifact builds,
  except for event and object metrics which aren't supported.
- Add a test specifically to exercise the deadlocking code under IPC.

Original Revision: https://phabricator.services.mozilla.com/D248705

---

## Comment 26 by phab-bot@bmo.tld
*2025-05-14T16:00:45Z*

### firefox-beta Uplift Approval Request
- **User impact if declined**: deadlocks on profiling, diminishing their ability to report issues
- **Code covered by automated testing**: yes
- **Fix verified in Nightly**: yes
- **Needs manual QE test**: no
- **Steps to reproduce for manual QE testing**: N/A
- **Risk associated with taking this patch**: low
- **Explanation of risk level**: Code only executes when generating a profile, a rare and technical action
- **String changes made/needed**: none
- **Is Android affected?**: yes

---

## Comment 27 by mstange.moz@gmail.com
*2025-05-14T16:05:23Z*

Thanks for testing the fix, Calixte!

---

## Comment 28 by pulsebot@bmo.tld
*2025-05-15T03:09:27Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/2009ff3377eb

---
