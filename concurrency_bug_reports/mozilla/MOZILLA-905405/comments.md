# Comments for MOZILLA-905405

## Comment 0 by bent.mozilla@gmail.com
*2013-08-14T21:45:23Z*

Many threads write this value, here's the main thread:

  xul.dll!ScheduleNativeEventCallback - nsappshell.cpp:167
  xul.dll!ProcessNextNativeEvent - nsappshell.cpp:243
  xul.dll!DoProcessNextNativeEvent - nsbaseappshell.cpp:139
  xul.dll!OnProcessNextEvent - nsbaseappshell.cpp:286
  xul.dll!ProcessNextEvent - nsthread.cpp:595
  xul.dll!NS_ProcessNextEvent - nsthreadutils.cpp:238
  xul.dll!Run - messagepump.cpp:81

And here's the timer thread (though any thread that calls Dispatch on the main thread will end up here I think):

  xul.dll!ScheduleNativeEventCallback - nsappshell.cpp:167
  xul.dll!OnDispatchedEvent - nsbaseappshell.cpp:235
  xul.dll!PutEvent - nsthread.cpp:362
  xul.dll!Dispatch - nsthread.cpp:404
  xul.dll!PostTimerEvent - nstimerimpl.cpp:670
  xul.dll!Run - timerthread.cpp:232

TimeStamp is > 128 bits on windows so there's no way this assignment is atomic. If we read at a bad time here http://mxr.mozilla.org/mozilla-central/source/widget/windows/nsAppShell.cpp#241 then I'm not sure if we're going to mess up our reference count somehow.

---

## Comment 1 by roc@ocallahan.org
*2013-08-26T05:36:35Z*

Created attachment 795270
fix

I don't think this matters all that much. The check in ProcessNextNativeEvent is really only a heuristic.

---

## Comment 2 by roc@ocallahan.org
*2013-09-19T04:29:25Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/f4ddfbf313fc

---

## Comment 3 by roc@ocallahan.org
*2013-09-19T11:02:59Z*

Backed out due to build failure.
https://hg.mozilla.org/integration/mozilla-inbound/rev/0ebacd4d0b4a

---

## Comment 4 by roc@ocallahan.org
*2013-09-20T06:23:33Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/1f52d046c2e7

---

## Comment 5 by kwierso@gmail.com
*2013-09-21T02:44:17Z*

https://hg.mozilla.org/mozilla-central/rev/1f52d046c2e7

---

## Comment 6 by jstutte@mozilla.com
*2023-01-26T13:24:56Z*

*** Bug 836556 has been marked as a duplicate of this bug. ***

---
