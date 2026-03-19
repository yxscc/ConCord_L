# Comments for MOZILLA-1466508

## Comment 0 by ckerschb@christophkerschbaumer.com
*2018-06-04T11:54:26Z*

As discussed within [1] the srcdoc frame might not be loaded before the document.write happens, we should fix that race condition!

[1] https://bugzilla.mozilla.org/show_bug.cgi?id=965637#c43

---

## Comment 1 by ckerschb@christophkerschbaumer.com
*2018-06-04T12:09:42Z*

Created attachment 8983030
bug_1466508_fix_race_within_wpt_test.patch

---

## Comment 2 by pulsebot@bmo.tld
*2018-06-04T13:09:30Z*

Pushed by ryanvm@gmail.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/0c71a38c8c5c
Fix race condition within wpt test policy-inherited-correctly-by-plznavigate.html. r=jgraham

---

## Comment 3 by wptsync@mozilla.bugs
*2018-06-04T13:14:17Z*

Created web-platform-tests PR https://github.com/web-platform-tests/wpt/pull/11325 for changes under testing/web-platform/tests

---

## Comment 4 by wptsync@mozilla.bugs
*2018-06-04T13:39:58Z*

Upstream web-platform-tests status checks passed, PR will merge once commit reaches central.

---

## Comment 5 by bzbarsky@mit.edu
*2018-06-04T18:18:49Z*

The new test is racy in a different way: The code in the script can run _after_ the load event from the frame has fired, in which case none of the test will get run....

---

## Comment 6 by wptsync@mozilla.bugs
*2018-06-04T18:23:04Z*

Upstream PR merged

---

## Comment 7 by dluca@mozilla.com
*2018-06-04T18:58:08Z*

https://hg.mozilla.org/mozilla-central/rev/0c71a38c8c5c

---

## Comment 8 by ckerschb@christophkerschbaumer.com
*2018-06-04T19:46:03Z*

Created attachment 8983166
bug_1466508_fix_race_within_wpt_test_part2.patch

Boris, thanks for taking another look here. Here is a new version, what do you think?

---

## Comment 9 by bzbarsky@mit.edu
*2018-06-04T23:42:30Z*

Comment on attachment 8983166
bug_1466508_fix_race_within_wpt_test_part2.patch

This looks better, yes.

That said, do we need to make sure that the <script async defer> bit runs _after_ all this stuff?  I haven't looked into exactly what that does, but I'm a bit suspicious.

---

## Comment 10 by ckerschb@christophkerschbaumer.com
*2018-06-05T09:43:08Z*

Created attachment 8983340
bug_1466508_fix_race_within_wpt_test_part2.patch

(In reply to Boris Zbarsky [:bz] (no decent commit message means r-) from comment #9)
> That said, do we need to make sure that the <script async defer> bit runs
> _after_ all this stuff?  I haven't looked into exactly what that does, but
> I'm a bit suspicious.

Boris, most of the web platform tests simply use <script async defer ...> for testing the CSP error reporting within a test. I looked through the various wpt tests in our tree and also found [1] which generates that script using JS. Since we are already on this test file, we might also just do the same to make sure there is no race within this test.

[1] https://dxr.mozilla.org/mozilla-central/source/testing/web-platform/tests/content-security-policy/object-src/object-src-2_2.html#47-50

---

## Comment 11 by bzbarsky@mit.edu
*2018-06-05T20:27:15Z*

> most of the web platform tests simply use <script async defer ...> for testing the CSP error
> reporting within a test.

Right.  Is that supported by the spec?  That is, does the spec require such a script to run after the CSP reporting bits have happened?

---

## Comment 12 by bzbarsky@mit.edu
*2018-06-05T20:27:24Z*

Comment on attachment 8983340
bug_1466508_fix_race_within_wpt_test_part2.patch

r=me

---

## Comment 13 by ckerschb@christophkerschbaumer.com
*2018-06-06T11:27:12Z*

(In reply to Boris Zbarsky [:bz] (no decent commit message means r-) from comment #11)
> > most of the web platform tests simply use <script async defer ...> for testing the CSP error
> > reporting within a test.
> 
> Right.  Is that supported by the spec?  That is, does the spec require such
> a script to run after the CSP reporting bits have happened?

Sorry, I think I can't follow what you mean. The wpt tests use a script to query information from a pseudo server to check if CSP reports were send correctly. The spec only requires policy reports to be send when a resource load was blocked by CSP, not in what order that needs to happen.

---

## Comment 14 by pulsebot@bmo.tld
*2018-06-06T11:56:16Z*

Pushed by mozilla@christophkerschbaumer.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/fac57eb7e7aa
Fix race condition within wpt test policy-inherited-correctly-by-plznavigate.html part 2. r=bz

---

## Comment 15 by bzbarsky@mit.edu
*2018-06-06T14:38:53Z*

> The wpt tests use a script to query information from a pseudo server to check if CSP reports were send correctly.

Right.  My question is whether the spec requires the reports to be sent and received on the server before this script would hit the server with its query.  If not, then the tests are all racy and we should get a bug filed on them upstream or something...

---

## Comment 16 by ckerschb@christophkerschbaumer.com
*2018-06-06T15:04:48Z*

(In reply to Boris Zbarsky [:bz] (no decent commit message means r-) from comment #15)
> > The wpt tests use a script to query information from a pseudo server to check if CSP reports were send correctly.
> 
> Right.  My question is whether the spec requires the reports to be sent and
> received on the server before this script would hit the server with its
> query.  If not, then the tests are all racy and we should get a bug filed on
> them upstream or something...

I am pretty sure all those tests suffer from that race condition. I filed Bug 1467155 to get that updated and fixed.

---

## Comment 17 by btara@mozilla.com
*2018-06-06T17:11:17Z*

https://hg.mozilla.org/mozilla-central/rev/fac57eb7e7aa

---

## Comment 18 by wptsync@mozilla.bugs
*2018-06-07T13:37:59Z*

Created web-platform-tests PR https://github.com/web-platform-tests/wpt/pull/11416 for changes under testing/web-platform/tests

---
