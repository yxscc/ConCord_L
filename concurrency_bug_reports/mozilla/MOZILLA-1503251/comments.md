# Comments for MOZILLA-1503251

## Comment 0 by dpalmeiro@mozilla.com
*2018-10-30T13:34:25Z*

Some events persist even when the profiler is stopped, and they may continue to be referenced in the next profiling session.  They are kept track of using a pointer counter for the TraceLoggerEventPayload pointers, but the actual string data that carries the payload gets cleared on reset.  Instead of clearing, append the data we need into a new DictionaryVector and replace the old one with the new dictionary.

---

## Comment 1 by dpalmeiro@mozilla.com
*2018-10-30T18:43:02Z*

Created attachment 9021292
Keep payload values in the dictionary if they are still alive.

If the JS::ResetTraceLogger() routine is called, then keep track of existing event payloads and keep their existence alive instead of clearing them.  This data can still be referred to in another profiler session and can therefore cause to dangling pointers if we free them.

---

## Comment 2 by pulsebot@bmo.tld
*2018-12-07T19:01:12Z*

Pushed by nerli@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ec925f7dac88
Keep payload values in the dictionary if they are still alive. r=djvj

---

## Comment 3 by dvarga@mozilla.com
*2018-12-08T09:49:15Z*

https://hg.mozilla.org/mozilla-central/rev/ec925f7dac88

---
