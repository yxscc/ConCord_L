# Comments for MOZILLA-1845646

## Comment 0 by hikezoe.birchill@mozilla.com
*2023-07-27T03:33:08Z*

Created attachment 9345942
A patch containing the new wpt

The race is the root cause of bug 1841305. And I believe with the fix for the race we can drop a workaround for the same root cause issue in our mochitests introduced in  https://hg.mozilla.org/integration/autoland/rev/49393cd5db23 .

Attaching file contains a wpt to cause the race at least on my local Linux box.

---

## Comment 1 by hikezoe.birchill@mozilla.com
*2024-02-15T02:51:58Z*

With restricting to the scroll position updates in the first paint data, fixing the race was so hard. So I'd like to start with the approach with the restriction here in this bug, and later if we could still see this race we can extend the approach to address non-first paint cases. 

One caveat is that I can no longer see the test failure attached in comment 0 locally without any changes on the current m-c. That said, the test,  after-scrollable-range-shrinkage-004.html surely fails without any changes, but doesn't fail the approach as far as I can tell.

---

## Comment 2 by hikezoe.birchill@mozilla.com
*2024-02-15T02:56:51Z*

One more note; I saw [scroll-behavior-main-frame-root.html failed on a try run](https://treeherder.mozilla.org/jobs?repo=try&selectedTaskRun=aK1kVZcYQsmcYEbfoBhe0A.0&resultStatus=testfailed%2Cbusted%2Cexception%2Csuccess%2Cusercancel%2Crunning%2Cpending%2Crunnable&revision=1ad605742ca3611656a4766cc7d4b1bb85a57dde) which includes both fixes for this bug and bug 1871760, it maybe mean that it's in fact non-first paint cases, but I am not sure.  Anyways since then I haven't seen any failures, so I'd go with the current approach for now.

---

## Comment 3 by hikezoe.birchill@mozilla.com
*2024-02-15T02:58:32Z*

Created attachment 9380331
Bug 1845646 - Make sure to update scroll position updates in the first paint where the referent id hasn't been received. r?botond

---

## Comment 4 by hikezoe.birchill@mozilla.com
*2024-02-15T02:58:41Z*

Created attachment 9380332
Bug 1845646 - Drop the workaround introduced in bug 1437295. r?botond

---

## Comment 5 by hikezoe.birchill@mozilla.com
*2024-02-15T02:58:51Z*

Created attachment 9380333
Bug 1845646 - Drop PASS or FAIL annotations from the tests which had been affected by bug 1845646. r?botond

---

## Comment 6 by phab-bot@bmo.tld
*2024-02-25T22:54:38Z*

Comment on attachment 9380332
Bug 1845646 - Drop the workaround introduced in bug 1437295. r?botond

Revision D201922 was moved to bug 1881985. Setting attachment 9380332 to obsolete.

---

## Comment 7 by pulsebot@bmo.tld
*2024-02-26T05:26:17Z*

Pushed by hikezoe.birchill@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1d4a8f6f0ca8
Make sure to update scroll position updates in the first paint where the referent id hasn't been received. r=botond
https://hg.mozilla.org/integration/autoland/rev/76a3e268757c
Drop PASS or FAIL annotations from the tests which had been affected by bug 1845646. r=botond

---

## Comment 8 by wptsync@mozilla.bugs
*2024-02-26T05:27:36Z*

Created web-platform-tests PR https://github.com/web-platform-tests/wpt/pull/44780 for changes under testing/web-platform/tests

---

## Comment 9 by pstanciu@mozilla.com
*2024-02-26T17:02:22Z*

https://hg.mozilla.org/mozilla-central/rev/1d4a8f6f0ca8
https://hg.mozilla.org/mozilla-central/rev/76a3e268757c

---

## Comment 10 by wptsync@mozilla.bugs
*2024-02-26T17:37:49Z*

Upstream PR merged by moz-wptsync-bot

---

## Comment 11 by wptsync@mozilla.bugs
*2024-02-26T17:41:08Z*

Upstream PR merged

---

## Comment 12 by hikezoe.birchill@mozilla.com
*2024-03-11T00:51:43Z*

Created attachment 9390414
Bug 1845646 - Explicitly set android.windowSoftInputMode to GeckoView test runner. r?#geckoview-reviewers


And add a caveat about windowSoftInputMode in a document.

We implement interactive-widget [1] in a way that the content is laid out as if
the window doesn't get resized even if the application window gets resized by
the software keyboard. To make this way work, using `adjustResize` is mandatory.

An alternative approach to implement it is to change windowSoftInputMode value
depending on each content's interactive-widget value in each Android Activity,
i.e., set to `adjustResize` on `interactive-widget=resizes-content` mode, set to
`adjustUnspecified` on `interactive-widget=resizes-visual` or on
`interactive-widget=overlays-mode`. It will force applications to do more work.

[1] https://drafts.csswg.org/css-viewport/#interactive-widget-section

---

## Comment 13 by hikezoe.birchill@mozilla.com
*2024-03-11T00:52:17Z*

Created attachment 9390418
Bug 1845646 - Tweak viewport stuff while the dynamic toolbar is moving for interactive-widget. r?botond

---

## Comment 14 by phab-bot@bmo.tld
*2024-03-11T00:58:07Z*

Comment on attachment 9390414
Bug 1845646 - Explicitly set android.windowSoftInputMode to GeckoView test runner. r?#geckoview-reviewers

Revision D204165 was moved to bug 1831649. Setting attachment 9390414 to obsolete.

---

## Comment 15 by phab-bot@bmo.tld
*2024-03-11T00:58:37Z*

Comment on attachment 9390418
Bug 1845646 - Tweak viewport stuff while the dynamic toolbar is moving for interactive-widget. r?botond

Revision D204169 was moved to bug 1831649. Setting attachment 9390418 to obsolete.

---
