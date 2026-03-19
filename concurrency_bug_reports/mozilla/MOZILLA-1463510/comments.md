# Comments for MOZILLA-1463510

## Comment 0 by wptsync@mozilla.bugs
*2018-05-22T17:55:38Z*

Sync web-platform-tests PR 11104 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/w3c/web-platform-tests/pull/11104
Details from upstream follow.

arthursonzogni <arthursonzogni@chromium.org> wrote:
>  Fix race condition in frameElement.html.
>  
>  I am working on https://crbug.com/831155. Some tests that are relying
>  on how things are scheduled in Blink are failing.
>  
>  There was a race condition in this test. The iframe "#fr2" was asked to
>  navigate to a first URL, but soon after, a javascript function
>  modifies the iframe.src to navigate elsewhere.
>  
>  What happened when it didn't work?
>  1) The first navigation starts.
>  2) The second navigation is scheduled (See blink's NavigationScheduler)
>  3) The first navigation commits. FrameLoader::CommitProvisionalLoad()
>     executes: frame_->GetNavigationScheduler().Cancel(). It cancels the
>     second navigation.
>  
>  This CL fixes the race condition.
>  
>  Bug: 831155
>  Change-Id: I2dd951140b4c5a671c749348ca0247f1901d8b77
>  Reviewed-on: https://chromium-review.googlesource.com/1069013
>  WPT-Export-Revision: 2394aef69fbf6c5002242b706bd8a34057bfe935

---

## Comment 1 by wptsync@mozilla.bugs
*2018-05-22T18:04:31Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=0ddfcedcda9a1e9467b75706e2491ee23d37ff6e

---

## Comment 2 by wptsync@mozilla.bugs
*2018-05-22T21:33:51Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=874c6b91d65f31b2b9898738a847ebbb053cc5c7

---

## Comment 3 by wptsync@mozilla.bugs
*2018-05-25T02:01:35Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=ccbdd4e72d8e38006385d88e257a2a8005b48ac3

---

## Comment 4 by wptsync@mozilla.bugs
*2018-05-25T04:54:56Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=62562f66751264fdbbb3c0d8ebb32432eb19db3e

---

## Comment 5 by wptsync@mozilla.bugs
*2018-05-25T05:05:46Z*

Ran 1 tests and 4 subtests
OK     : 1
PASS   : 4

---

## Comment 6 by pulsebot@bmo.tld
*2018-06-10T08:47:59Z*

Pushed by james@hoppipolla.co.uk:
https://hg.mozilla.org/integration/mozilla-inbound/rev/4974dd754e87
[wpt PR 11104] - Fix race condition in frameElement.html., a=testonly
https://hg.mozilla.org/integration/mozilla-inbound/rev/6801a998b9dd
[wpt PR 11104] - Update wpt metadata, a=testonly

---

## Comment 7 by ebalazs@mozilla.com
*2018-06-11T09:40:13Z*

https://hg.mozilla.org/mozilla-central/rev/4974dd754e87
https://hg.mozilla.org/mozilla-central/rev/6801a998b9dd

---
