# Comments for MOZILLA-1620186

## Comment 0 by mathieu@mozilla.com
*2020-03-05T10:42:14Z*

For the synchronization of a collection, we fetch data from 2 endpoints (metadata + records) with two different requests. This can lead to race conditions if data is modified in the interval.

Using a single endpoint instead of two, and thus having a single request instead of the current «two steps» synchronization, should prevent race conditions from happening. 
 
On the server side, we could expose a new endpoint (eg. `/buckets/{bid}/collections/{cid}/changeset`) that would return both metadata and changes in one response.

```
{
  "data": {
    "changes": [{
        "id": "88687994-5344-11ea-8e6c-472e7b6636b2",
        "last_modified": ...
      },
      …
    ],
    "metadata": {
      …
    }
}
```

The changes would be filtered using ?_since=<> as usual.
The latest version will always be returned (latest metadata, latest changes since provided timestamp).

---

## Comment 1 by mathieu@mozilla.com
*2020-04-20T14:51:22Z*

Created attachment 9141716
Bug 1620186 - Upgrade kinto-client to 5.1.1

---

## Comment 2 by mathieu@mozilla.com
*2020-04-20T14:52:53Z*

Created attachment 9141717
Bug 1620186 - Fetch from changeset endpoint



Depends on D71569

---

## Comment 3 by pulsebot@bmo.tld
*2020-04-24T11:00:41Z*

Pushed by mleplatre@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0f24b88f0cbe
Upgrade kinto-client to 5.1.1 r=glasserc
https://hg.mozilla.org/integration/autoland/rev/20d2e7042fff
Fetch from changeset endpoint r=glasserc

---

## Comment 4 by csabou@mozilla.com
*2020-04-24T16:32:32Z*

https://hg.mozilla.org/mozilla-central/rev/0f24b88f0cbe
https://hg.mozilla.org/mozilla-central/rev/20d2e7042fff

---
