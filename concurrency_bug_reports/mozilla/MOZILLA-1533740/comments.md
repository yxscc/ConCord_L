# Comments for MOZILLA-1533740

## Comment 0 by alessio.placitelli@gmail.com
*2019-03-08T14:28:39Z*

We should investigate the `ConcurrentModificationException` thrown sometimes in `glean.storages.DatetimesStorageEngineTest`. This might either be a problem in the test, or a more serious bug in our code (eugh).

Here's the original issue reported by mcomella: https://github.com/mozilla-mobile/android-components/issues/2297

---

## Comment 1 by mdroettboom@mozilla.com
*2019-03-08T21:47:33Z*

Created attachment 9049630
GitHub Pull Request

---
