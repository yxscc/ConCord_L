# Comments for MOZILLA-1226015

## Comment 0 by eitan@monotonous.org
*2015-11-18T22:36:55Z*

An utterance could be short lived if it fails immediately after speak, or if it an empty string that completes "speaking" instantly.

Consider the following js:
speechSynthesis.speak(new SpeechSynthesisUtterance());
speechSynthesis.cancel();

If called from a child content process the protocol will be created and then destroyed before the cancel is sent to the parent process.

---

## Comment 1 by eitan@monotonous.org
*2015-11-19T02:18:02Z*

Created attachment 8689297
Have child send __delete__ in speech synth request protocol, fixes race.

---

## Comment 2 by smaug@mozilla.com
*2015-11-20T18:31:04Z*

I tried and failed to understand where we're crashing and why the patch fixes that.

---

## Comment 3 by smaug@mozilla.com
*2015-11-20T19:20:37Z*

Comment on attachment 8689297
Have child send __delete__ in speech synth request protocol, fixes race.

+ if ((flags & eFailAtStart) != 0) {
I would just do
if (flags & eFailAtStart)

---

## Comment 4 by pulsebot@bmo.tld
*2015-12-01T02:59:48Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a9f0334501a9

---

## Comment 5 by cbook@mozilla.com
*2015-12-01T14:33:47Z*

https://hg.mozilla.org/mozilla-central/rev/a9f0334501a9

---
