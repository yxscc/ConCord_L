# Comments for MOZILLA-1522874

## Comment 0 by jorendorff@mozilla.com
*2019-01-25T16:41:19Z*

Over in bug 1495072, I'm changing `await` to be faster. This makes a few tests fail, including this one:

https://searchfox.org/mozilla-central/rev/c035ee7d3a5cd6913e7143e1bce549ffb4a566ff/toolkit/components/cleardata/tests/unit/test_downloads.js#72-73

I managed to trigger this by editing the test, with *no* changes to `await`: if I add `await Promise.resolve();` at line 69, the test fails.

The test assumes that the second download, the one that is started on line 56, is still active by the time we call `Services.clearData.deleteData`. If the download has already completed, `deleteData` will remove both downloads from the list.

---

## Comment 1 by jorendorff@mozilla.com
*2019-01-25T16:41:48Z*

baku, is there a way to make sure the download is still active when `deleteData` runs? If not, what can I do with this test?

---

## Comment 2 by jorendorff@mozilla.com
*2019-01-25T16:50:01Z*

I noticed something else funny: the [three methods of DownloadsCleaner](https://searchfox.org/mozilla-central/rev/c035ee7d3a5cd6913e7143e1bce549ffb4a566ff/toolkit/components/cleardata/ClearDataService.js#207-231) all use a `.then` handler that returns undefined.

These methods always return promises that are already resolved, even though the downloads have not been removed yet.

So, even though `ClearDataService._deleteInternal` [*looks* like it waits](https://searchfox.org/mozilla-central/source/toolkit/components/cleardata/ClearDataService.js#905) for the download-deleting process to be done, I think it actually isn't waiting for anything; the callback is called after 1 microtask tick regardless.

Anyway, fixing that doesn't fix the race condition in comment 0, so it's sort of beside the point.

---

## Comment 3 by amarchesini@mozilla.com
*2019-01-29T16:08:34Z*

Created attachment 9039833
await.patch

---

## Comment 4 by mail@johann-hofmann.com
*2019-02-01T08:52:42Z*

Comment on attachment 9039833
await.patch

Review of attachment 9039833:
-----------------------------------------------------------------

Sorry for the delay :)

---

## Comment 5 by pulsebot@bmo.tld
*2019-02-01T12:06:54Z*

Pushed by amarchesini@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/4a8d5821feaa
Fix test_downloads.js, r=johannh

---

## Comment 6 by nerli@mozilla.com
*2019-02-01T17:58:33Z*

https://hg.mozilla.org/mozilla-central/rev/4a8d5821feaa

---
