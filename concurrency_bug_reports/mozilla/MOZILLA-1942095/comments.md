# Comments for MOZILLA-1942095

## Comment 0 by sdowne@mozilla.com
*2025-01-16T16:17:33Z*

Seeing a couple race conditions with the startup cache.

The big one being:
1. If the events that flip isForStartupCache happen before startup cached page has rehydrated, the rehydrated page doesn't have the updated state from those events.

Other race condition I have found:
2. If sponsored topsites finishes before sponsored stories, or vice versa, and flips isForStartupCache, the other section displays a cached ad.

---

## Comment 1 by sdowne@mozilla.com
*2025-01-16T16:31:32Z*

Created attachment 9459954
Bug 1942095 - Newtab fixing startupcache race conditions

---

## Comment 2 by mconley@mozilla.com
*2025-03-03T16:28:29Z*

It turns out that bundling as a built-in addon makes these kinds of races more likely to occur, so we should get this landed before bug 1949511 changes our default packaging to be as a built-in addon.

---

## Comment 3 by pulsebot@bmo.tld
*2025-05-27T01:36:08Z*

Pushed by sdowne@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/32108159b296
Newtab fixing startupcache race conditions. r=home-newtab-reviewers,mconley

---

## Comment 4 by pulsebot@bmo.tld
*2025-05-27T08:01:51Z*

Pushed by smolnar@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ee89e21f7e66
Revert "Bug 1942095 - Newtab fixing startupcache race conditions. r=home-newtab-reviewers,mconley" for causing bc failures @ browser_overwrite_cache.js

---

## Comment 5 by smolnar@mozilla.com
*2025-05-27T08:02:55Z*

Backed out for causing bc failures @ browser_overwrite_cache.js

Backout link: https://hg.mozilla.org/integration/autoland/rev/ee89e21f7e667bc06ba73169a152dc3d11d1d24b

[Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&resultStatus=pending%2Crunning%2Csuccess%2Ctestfailed%2Cbusted%2Cexception%2Crunnable&searchStr=macos%2C10.15%2Cdebug%2Cmochitests%2Ctest-macosx1015-64-qr%2Fdebug-mochitest-browser-chrome%2Cbc12&revision=32108159b2969cb7cb213ce8a3d6b6f815450bbf&selectedTaskRun=bw-cySpkR-aFkFBQpCfVfA.0)

[Failure log -> TEST-UNEXPECTED-FAIL | browser/extensions/newtab/test/browser/abouthomecache/browser_overwrite_cache.js | leaked 2 window(s) until shutdown [url = about:home]](https://treeherder.mozilla.org/logviewer?job_id=510177010&repo=autoland&lineNumber=28922)

---

## Comment 6 by pulsebot@bmo.tld
*2025-05-28T22:17:23Z*

Pushed by sdowne@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4cb26c054a29
Newtab fixing startupcache race conditions r=home-newtab-reviewers,mconley

---

## Comment 7 by sstanca@mozilla.com
*2025-05-29T03:36:31Z*

https://hg.mozilla.org/mozilla-central/rev/4cb26c054a29

---

## Comment 8 by mconley@mozilla.com
*2026-01-26T17:18:12Z*

Mass moving from `[hnt-trainhop]` to `[hnt-trainhop-project]` for better JIRA book-keeping.

---
