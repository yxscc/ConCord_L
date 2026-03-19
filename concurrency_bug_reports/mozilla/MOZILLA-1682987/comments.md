# Comments for MOZILLA-1682987

## Comment 0 by bugzilla@dblohm7.ca
*2020-12-16T23:02:58Z*

The [current implementation](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/dom/serviceworkers/ServiceWorkerUtils.cpp#25) of `ServiceWorkerParentInterceptEnabled` uses two atomics to load the `dom.serviceWorkers.parent_intercept` pref.

As-is, there is a slight chance that this function could return a false-negative, given that `sInitialized` is set to `true` before `sEnabled` is set.

In general, though, IMHO this kind of pattern is typically a smell that this code could just be replaced by a C++11 "magic static" that safely initializes the value.

---

## Comment 1 by bugzilla@dblohm7.ca
*2020-12-16T23:04:23Z*

Created attachment 9193634
Bug 1682987: Unconditionally return true from ServiceWorkerParentInterceptEnabled; r=#dom-workers-and-storage-reviewers


The [current implementation](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/dom/serviceworkers/ServiceWorkerUtils.cpp#25)
of `ServiceWorkerParentInterceptEnabled` uses two atomics to load the
`dom.serviceWorkers.parent_intercept` pref.

As-is, there is a slight chance that this function could return a false-negative,
given that `sInitialized` is set to `true` before `sEnabled` is set.

We replace the implementation with a "magic static" that ensures both that the
value will be loaded atomically and will not require locking for subsequent
accesses.

---

## Comment 2 by pulsebot@bmo.tld
*2021-01-13T00:26:49Z*

Pushed by aklotz@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0a9bd8c4b59b
Unconditionally return true from ServiceWorkerParentInterceptEnabled; r=dom-workers-and-storage-reviewers,asuth

---

## Comment 3 by rmaries@mozilla.com
*2021-01-13T10:07:26Z*

https://hg.mozilla.org/mozilla-central/rev/0a9bd8c4b59b

---
