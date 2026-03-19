# Comments for MOZILLA-1656067

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-07-29T20:06:37Z*

**Filed by:** bcampen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=311427425&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/UNLvLP-LSfi5FB2kAnAGdg/runs/0/artifacts/public/logs/live_backing.log

---

---

## Comment 1 by choller@mozilla.com
*2020-07-29T20:52:30Z*

This kind of signature with a race on an `nsAutoRef` involved could be potentially dangerous.

---

## Comment 2 by docfaraday@gmail.com
*2020-07-29T21:24:49Z*

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webaudio/blink/HRTFDatabaseLoader.cpp#164

vs

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webaudio/blink/HRTFDatabaseLoader.h#89

on

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webaudio/blink/HRTFDatabaseLoader.h#138

---

## Comment 3 by docfaraday@gmail.com
*2020-07-29T21:32:28Z*

Yeah, this is pretty unsafe.

---

## Comment 4 by padenot@mozilla.com
*2020-07-30T10:53:19Z*

Created attachment 9167009
Bug 1656067 - r?karlt

---

## Comment 5 by karlt@mozbugz.karlt.net
*2020-07-30T23:40:28Z*

The set once and delete when unreferenced nature of the variable here removes the UaF risk associated with `nsAutoRef` races.  There are still the usual undefined behavior characteristics.

---

## Comment 6 by padenot@mozilla.com
*2020-07-31T12:31:57Z*

Comment on attachment 9167009
Bug 1656067 - r?karlt

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: https://bugzilla.mozilla.org/show_bug.cgi?id=1656067#c5 explains the setup here. There is a single store from a thread (from nullptr to a valid pointer value). The windows to cause trouble is very very small. It's however reasonably clear what happens here for a reader of the patch
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Yes
* **Which older supported branches are affected by this flaw?**: all
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: Yes
* **If not, how different, hard to create, and risky will they be?**: This backports cleanly.
* **How likely is this patch to cause regressions; how much testing does it need?**:

---

## Comment 7 by tom@mozilla.com
*2020-07-31T16:19:07Z*

Comment on attachment 9167009
Bug 1656067 - r?karlt

Approved to land. If uplift is warranted (it seems from c5 this isn't likely exploitable?) feel free to request.

---

## Comment 8 by aryx.bugmail@gmx-topmail.de
*2020-08-01T09:55:25Z*

https://hg.mozilla.org/integration/autoland/rev/96b106f417694868b6e2a560a27783862fe54ed6
https://hg.mozilla.org/mozilla-central/rev/96b106f41769

---

## Comment 9 by ryanvm@gmail.com
*2020-08-04T14:13:35Z*

Doesn't seem like this is worth taking on ESR68 given its upcoming EOL, but uplifting to Beta/ESR78 seems reasonable. Please nominate for approval if you agree.

---

## Comment 10 by release-mgmt-account-bot@mozilla.tld
*2020-08-04T14:16:45Z*

Changing the priority to p1 as the bug is tracked by a release manager for the current beta.
See [What Do You Triage](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html) for more information

---

## Comment 11 by padenot@mozilla.com
*2020-08-04T14:22:25Z*

(In reply to Ryan VanderMeulen [:RyanVM] from comment #9)
> Doesn't seem like this is worth taking on ESR68 given its upcoming EOL, but uplifting to Beta/ESR78 seems reasonable. Please nominate for approval if you agree.

I don't think it's worth it.

---
