# Comments for MOZILLA-1546739

## Comment 0 by dholbert@mozilla.com
*2019-04-24T17:30:51Z*

I was just investigating some testcases for Bug 1544719 and I discovered that we don't seem to honor `width:min-content` reliably -- sometimes it takes a forced incremental layout for it to take effect.

Testcase coming up.

STR:
 1. Load testcase.


EXPECTED RESULTS:
Image should be 800px wide (plus 2px border)

ACTUAL RESULTS:
Image is 50px wide.


If I take additional action to trigger an incremental reflow (e.g. resizing browser horizontally, or opening devtools with F12), then the rendering switches to EXPECTED RESULTS.

Interestingly, Chrome seems to have this bug as well. I can force them to switch from "actual" to "expected" results by toggling one of the `img`'s sizing properties off and then on again, in devtools.

---

## Comment 1 by dholbert@mozilla.com
*2019-04-24T17:31:16Z*

Created attachment 9060486
(image for use in testcase)

---

## Comment 2 by dholbert@mozilla.com
*2019-04-24T17:32:04Z*

Created attachment 9060488
testcase 1

---

## Comment 3 by dholbert@mozilla.com
*2019-04-24T17:34:11Z*

Created attachment 9060489
screencast of bug

---

## Comment 4 by dholbert@mozilla.com
*2019-04-24T18:03:49Z*

Regression range:
https://hg.mozilla.org/integration/autoland/pushloghtml?fromchange=94682e23ba118dcfab3843a3280618b2e1686ecb&tochange=fdc7b66d76a4ded62d0292bef4de0ffb090d9587

```
fdc7b66d76a4 Emilio Cobos Álvarez — Bug 1395964 - Don't clear the previously painted image on intrinsic size changes. r=tnikkel
3f1e9dae2467 Emilio Cobos Álvarez — Bug 1395964 - Make image loading changes not reframe. r=tnikkel
```

--> regression from bug 1395964

Note: sometimes I don't see the broken behavior on first load, but if I do a "light" reload (with a simple Ctrl+R) a few times, then I inevitably see the bug at least once, within the first ~5 pageloads. (And at least 3-4 times within the first ~10 reloads)

---

## Comment 5 by emilio@crisal.io
*2019-04-24T18:42:51Z*

Created attachment 9060504
Test-case that's broken at least as far as 63

Was working just by chance, but sure, can fix.

---

## Comment 6 by dholbert@mozilla.com
*2019-04-24T19:01:34Z*

Thanks!

---

## Comment 7 by emilio@crisal.io
*2019-04-24T19:14:34Z*

Created attachment 9060514
Bug 1546739 - Fix detection of intrinsic size dependence of images. r=dholbert

Fixed width and height is not a strong enough condition.

min/max-width with intrinsic size keywords makes the final size of the image
also depend on the intrinsic size. Don't optimize away reflows when the
intrinsic size changes if they're used.

---

## Comment 8 by pulsebot@bmo.tld
*2019-04-24T20:10:27Z*

Pushed by ealvarez@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d128c93735ff
Fix detection of intrinsic size dependence of images. r=dholbert

---

## Comment 9 by wptsync@mozilla.bugs
*2019-04-25T06:11:03Z*

Created web-platform-tests PR https://github.com/web-platform-tests/wpt/pull/16530 for changes under testing/web-platform/tests

---

## Comment 10 by btara@mozilla.com
*2019-04-25T09:56:11Z*

https://hg.mozilla.org/mozilla-central/rev/d128c93735ff

---
