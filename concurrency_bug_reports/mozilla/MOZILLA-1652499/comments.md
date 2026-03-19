# Comments for MOZILLA-1652499

## Comment 0 by docfaraday@gmail.com
*2020-07-13T16:05:35Z*

Created attachment 9163233
tsan output

This is down in webrtc.org. Logging only, so probably not too dangerous. Probably makes sense to suppress.

---

## Comment 1 by docfaraday@gmail.com
*2020-07-15T17:38:25Z*

I'm guessing it probably makes sense to suppress this, and once we update webrtc.org, see if we still need the suppression.

---

## Comment 2 by docfaraday@gmail.com
*2020-07-16T15:13:34Z*

Created attachment 9164052
Bug 1652499: Suppress TSan race detection in webrtc.org's Loggable. r?dminor

---

## Comment 3 by docfaraday@gmail.com
*2020-07-17T14:10:38Z*

Try looks good.

https://treeherder.mozilla.org/#/jobs?repo=try&revision=80b0d8448258efa636b6e55d0e1b3118cf87ab97&selectedTaskRun=NO2r6QZQSK2qY0XJ9KXU1A.0

---

## Comment 4 by pulsebot@bmo.tld
*2020-07-17T14:12:00Z*

Pushed by bcampen@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8867ea045e20
Suppress TSan race detection in webrtc.org's Loggable. r=dminor

---

## Comment 5 by choller@mozilla.com
*2020-07-17T14:17:48Z*

Byron, the suppression you added here is likely too broad. Please keep in mind that any `race:` entry applies to *every* part of the stack. And I think `Loggable` is a bit too generic.

In this particular case, you could match on the global variable `rtc::LogMessage::min_sev_` that is being mentioned in the race report with a single `race:` line. Can you please make the necessary adjustment? Thanks

---

## Comment 6 by abutkovits@mozilla.com
*2020-07-17T21:32:39Z*

https://hg.mozilla.org/mozilla-central/rev/8867ea045e20

---
