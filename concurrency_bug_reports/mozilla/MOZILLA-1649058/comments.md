# Comments for MOZILLA-1649058

## Comment 0 by jya-moz@avenard.org
*2020-06-29T05:53:16Z*

https://searchfox.org/mozilla-central/rev/21f2b48e01f2e14a94e8d39a665b56fcc08ecbdb/dom/media/webrtc/MediaEngineDefault.cpp#46-56

will deadlock if called.

This was introduced in bug 1518946.

media::Await blocks the current thread, while waiting for the promise to be resolved.
The promise can't be resolved on the thread we're waiting on; nor can we wait on the same thread.

This is clearly documented there:
https://searchfox.org/mozilla-central/rev/21f2b48e01f2e14a94e8d39a665b56fcc08ecbdb/dom/media/systemservices/MediaUtils.h#187-188

Here Await is given the main thread for both the thread to resolve the promise and the thread to be waiting on.
So the code will block the mainthread and the promise to be resolved needs to dispatch a task to the main thread; which is blocked.

---

## Comment 1 by achronop@gmail.com
*2020-06-29T09:44:15Z*

This is true. However, it would be a problem if the method was called from the main thread. It is not and that's is why it has been implemented like that. I will add an assert to make sure that the method is not called from the main thread. Thank you for the report.

---

## Comment 2 by jya-moz@avenard.org
*2020-06-29T10:28:00Z*

It would have been much more efficition to use SyncRunnable instead of MozPromise here which will unnecessarily dispatches at least 3 tasks (and creating the runnables)

---

## Comment 3 by achronop@gmail.com
*2020-07-02T12:15:36Z*

Created attachment 9160907
Bug 1649058 - Replace MozPromise with SyncRunnable and assert not main thread. r?jya

---

## Comment 4 by pulsebot@bmo.tld
*2020-07-02T12:26:49Z*

Pushed by achronopoulos@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2d709e60c76e
Replace MozPromise with SyncRunnable and assert not main thread. r=jya

---

## Comment 5 by nerli@mozilla.com
*2020-07-02T15:23:40Z*

https://hg.mozilla.org/mozilla-central/rev/2d709e60c76e

---
