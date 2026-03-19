# Comments for MOZILLA-1664799

## Comment 0 by choller@mozilla.com
*2020-09-14T13:12:20Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try (based on mozilla-central rev dc90a7a18c07).

For detailed crash information, see attachment.

This has the potential to cause deadlocks/hangs.

### General information about TSan reports

#### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

#### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

#### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

#### Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in `mozglue/build/TsanOptions.cpp`. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by choller@mozilla.com
*2020-09-14T13:12:23Z*

Created attachment 9175506
Detailed Crash Information

---

## Comment 2 by chutten@mozilla.com
*2020-09-15T14:11:41Z*

Seems legit, we shouldn't be holding `gTelemetryScalarsMutex` while broadcasting. `internal_BroadcastDefinitions` should be broken into two steps (construct the IPC Definitions, broadcast them), and the lock should be surrendered before broadcasting them.

---

## Comment 3 by chutten@mozilla.com
*2020-09-15T14:53:52Z*

Created attachment 9175814
Bug 1664799 - Don't hold the Scalar lock while calling IPC r?janerik!

---

## Comment 4 by pulsebot@bmo.tld
*2020-09-21T13:22:05Z*

Pushed by chutten@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b0dc0a7ce611
Don't hold the Scalar lock while calling IPC r=janerik

---

## Comment 5 by choller@mozilla.com
*2020-09-21T13:27:40Z*

Would this bug lead to an observable deadlock situation in the wild, that we could check for in crash-stats?

---

## Comment 6 by chutten@mozilla.com
*2020-09-21T14:50:12Z*

It could, but if so I would expect it to be infrequent.

One half of the deadlock is  an infrequently-used feature (dynamic registration of scalars) that can only be done by Mozilla-privileged extensions in the wild. To my knowledge this is the only Get Scalar Lock -> Accumulate Histogram ordered operation (though it's possible there are others we have attempted to be very careful around this, especially with JS). 

How often this happens depends on the number of privileged addons that use this feature, how many clients the addons reached, and how many sessions those clients had with those addons active. Data suggests this half-cause happens [tens of thousands of times a day](https://sql.telemetry.mozilla.org/queries/74984/source), but given its connection to experiments, it may differ wildly depending on the day.

A use of this API would have to line up with something holding the Histogram lock recording to a Scalar. This happens in [six places](https://searchfox.org/mozilla-central/search?q=TelemetryScalar%3A%3A&path=TelemetryHistogram&case=false&regexp=false) for two reasons: 
1) A keyed histogram that specifies the `keys` it uses tries to accumulate to a key that isn't present in the `keys` property
2) (the one in the trace) Someone tries to accumulate to a histogram a sample that is above `INT_MAX`

(( You'd think that #2 should be prevented by type safety, but the APIs use `uint32_t`. The underlying histogram storage apparently uses `int`, thus we have to clamp or have weird data artefacting. The ideal appropriate type for our uses would be some sort of `uint31_t`, or to rewrite the vendored histogram storage code to use `uint32_t`, so we're left with truncating as the lower effort solution ))

How likely either of these is hit depends on instrumentation code, so I can't venture a guess for how often it might start happening in the future. If you'd like a measurement of how often they happen now, we have data that shows that #1 happened [twice](https://mzl.la/33POy0G) and #2 happened [tens of millions of times](https://mzl.la/2HhiGKV) over the course of beta 81.

For this to become a deadlock in the wild, these two relatively-infrequent and seemingly-unrelated half-causes (scalar registration and either keyed histogram unknown key or sample > INT_MAX) would have to happen simultaneously without some other locking/mutual exclusion (like if the Histogram accumulating a large sample uses the same JS execution thread the experiment is using to register its scalars)... it's not impossible, but I think it would be unlikely. If I were looking for the scope of this, I'd filter for deadlocks with at least one experiment running.

---

## Comment 7 by dluca@mozilla.com
*2020-09-21T21:42:47Z*

https://hg.mozilla.org/mozilla-central/rev/b0dc0a7ce611

---

## Comment 8 by release-mgmt-account-bot@mozilla.tld
*2020-09-24T12:00:49Z*

The patch landed in nightly and beta is affected.
:chutten, is this bug important enough to require an uplift?
If not please set `status_beta` to `wontfix`.


For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---

## Comment 9 by chutten@mozilla.com
*2020-09-24T12:57:08Z*

We have no evidence of this happening at scale in the wild (to my knowledge. :decoder?) so I'm happy to let it ride at its own pace.

---

## Comment 10 by choller@mozilla.com
*2020-09-24T13:52:06Z*

Yea, letting this ride the trains is best :)

---
