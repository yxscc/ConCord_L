# Comments for MOZILLA-1887812

## Comment 0 by karlt@mozbugz.karlt.net
*2024-03-26T04:11:15Z*

Reported by GTests with debug builds. e.g.
`./mach gtest 'TestAudioTrackGraph.StreamName:TestAudioTrackGraph.NotifyDeviceStarted'`:

```
[       OK ] TestAudioTrackGraph.StreamName (56 ms)
[ RUN      ] TestAudioTrackGraph.NotifyDeviceStarted
###!!! ERROR: Potential deadlock detected:
=== Cyclical dependency starts at
--- Mutex : MockCubeb::mLiveStreams calling context
  [stack trace unavailable]

--- Next dependency:
--- Mutex : GraphRunner::mMonitor calling context
  [stack trace unavailable]

--- Next dependency:
--- Mutex : StaticMutex (currently acquired)
 calling context
  [stack trace unavailable]

=== Cycle completed at
--- Mutex : MockCubeb::mLiveStreams calling context
  [stack trace unavailable]

Deadlock may happen for some other execution
```

The deadlock detector doesn't like that `sMutex` of CubeUtils.cpp is [held in `ForceSetCubebContext()` while](https://searchfox.org/mozilla-central/rev/47a0a01e1f7ad0451c6ba6c790d5c6855df512c1/dom/media/CubebUtils.cpp#303,307) `MockCubeb::Destroy()` [acquires the mutex of `MockCubeb::mLiveStreams`](https://searchfox.org/mozilla-central/rev/47a0a01e1f7ad0451c6ba6c790d5c6855df512c1/dom/media/gtest/MockCubeb.cpp#453), because, in another path, the mutex of `mLiveStreams` is held while acquiring `sMutex` of CubeUtils.cpp (presumably from a data callback).

This is unlikely to be a problem in practice because streams on `sCubebHandle` are destroyed before `ForceSetCubebContext()` is called again, but if streams were not destroyed, then the deadlock might prevent [the assertion that the streams are destroyed](https://searchfox.org/mozilla-central/rev/47a0a01e1f7ad0451c6ba6c790d5c6855df512c1/dom/media/gtest/MockCubeb.cpp#454) from being reached.

This is similar to bug 1876526, and can similarly be avoided by releasing `sMutex` of CubeUtils.cpp before calling into cubeb.

---

## Comment 1 by karlt@mozbugz.karlt.net
*2024-03-26T06:31:14Z*

Created attachment 9393207
Bug 1887812 destroy cubeb context without holding singleton CubebUtils mutex r?pehrsons

---

## Comment 2 by pulsebot@bmo.tld
*2024-03-26T21:34:57Z*

Pushed by ktomlinson@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f4fb6c8b612e
destroy cubeb context without holding singleton CubebUtils mutex r=pehrsons

---

## Comment 3 by sstanca@mozilla.com
*2024-03-27T09:39:29Z*

https://hg.mozilla.org/mozilla-central/rev/f4fb6c8b612e

---
