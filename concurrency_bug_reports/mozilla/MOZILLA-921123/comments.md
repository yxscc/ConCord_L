# Comments for MOZILLA-921123

## Comment 0 by eitan@monotonous.org
*2013-09-26T18:27:38Z*

This was first observed by Marco when swiping quickly through items in the Firefox OS screen reader.

I was able to reproduce this on a desktop debug build, with the following js:
setInterval(
  function () {
    speechSynthesis.cancel();
    speechSynthesis.speak(new SpeechSynthesisUtterance("Hello, this is a test!"));
    console.log("interrupted");
  },10);

After between 100 or 400 iterations, we reach a race condition with the following call stack:

#0  0x0000003a2fabb4fd in nanosleep () from /lib64/libc.so.6
#1  0x0000003a2fabb3a1 in sleep () from /lib64/libc.so.6
#2  0x00007f8b5a2b9b70 in ah_crap_handler (signum=11) at /home/eitan/Mozilla/mozilla-central/toolkit/xre/nsSigHandlers.cpp:88
#3  0x00007f8b5a2c56f8 in nsProfileLock::FatalSignalHandler (signo=11, info=0x7fff141fff70, context=0x7fff141ffe40)
    at /home/eitan/Mozilla/mozilla-central/profile/dirserviceprovider/src/nsProfileLock.cpp:190
#4  0x00007f8b5dd6c7e3 in AsmJSFaultHandler (signum=11, info=0x7fff141fff70, context=0x7fff141ffe40)
    at /home/eitan/Mozilla/mozilla-central/js/src/jit/AsmJSSignalHandlers.cpp:987
#5  <signal handler called>
#6  0x00007f8b5b79cbb2 in mozilla::dom::SynthStreamListener::DoNotifyStarted (this=0x7f8b3ef69440)
    at /home/eitan/Mozilla/mozilla-central/content/media/webspeech/synth/nsSpeechTask.cpp:34
#7  0x00007f8b5b79d620 in nsRunnableMethodImpl<void (mozilla::dom::SynthStreamListener::*)(), void, true>::Run (this=0x7f8b38eaca90)
    at ../../../../dist/include/nsThreadUtils.h:382
#8  0x00007f8b5b0e9244 in mozilla::MediaStreamGraphImpl::RunInStableState (this=0x7f8b37dc5080)
    at /home/eitan/Mozilla/mozilla-central/content/media/MediaStreamGraph.cpp:1502
#9  0x00007f8b5b0e8b9f in mozilla::(anonymous namespace)::MediaStreamGraphStableStateRunnable::Run (this=0x7f8b3ef69bc0)
    at /home/eitan/Mozilla/mozilla-central/content/media/MediaStreamGraph.cpp:1375
#10 0x00007f8b5ca09ea9 in nsThread::ProcessNextEvent (this=0x7f8b622467e0, mayWait=false, result=0x7fff1420068f)
    at /home/eitan/Mozilla/mozilla-central/xpcom/threads/nsThread.cpp:622
#11 0x00007f8b5c98ca9c in NS_ProcessNextEvent (thread=0x7f8b622467e0, mayWait=false) at /home/eitan/Mozilla/mozilla-central/xpcom/glue/nsThreadUtils.cpp:238
#12 0x00007f8b5bf83915 in mozilla::ipc::MessagePump::Run (this=0x7f8b5262ae40, aDelegate=0x7f8b52604180)
    at /home/eitan/Mozilla/mozilla-central/ipc/glue/MessagePump.cpp:81
#13 0x00007f8b5caaaf69 in MessageLoop::RunInternal (this=0x7f8b52604180) at /home/eitan/Mozilla/mozilla-central/ipc/chromium/src/base/message_loop.cc:220
#14 0x00007f8b5caaaefa in MessageLoop::RunHandler (this=0x7f8b52604180) at /home/eitan/Mozilla/mozilla-central/ipc/chromium/src/base/message_loop.cc:213
#15 0x00007f8b5caaae8b in MessageLoop::Run (this=0x7f8b52604180) at /home/eitan/Mozilla/mozilla-central/ipc/chromium/src/base/message_loop.cc:187
#16 0x00007f8b5be4461c in nsBaseAppShell::Run (this=0x7f8b5166c190) at /home/eitan/Mozilla/mozilla-central/widget/xpwidgets/nsBaseAppShell.cpp:161
#17 0x00007f8b5baf943e in nsAppStartup::Run (this=0x7f8b517931a0) at /home/eitan/Mozilla/mozilla-central/toolkit/components/startup/nsAppStartup.cpp:269
#18 0x00007f8b5a2b071a in XREMain::XRE_mainRun (this=0x7fff14200c70) at /home/eitan/Mozilla/mozilla-central/toolkit/xre/nsAppRunner.cpp:3868
#19 0x00007f8b5a2b0a20 in XREMain::XRE_main (this=0x7fff14200c70, argc=4, argv=0x7fff14202148, aAppData=0x7fff14200e20)
    at /home/eitan/Mozilla/mozilla-central/toolkit/xre/nsAppRunner.cpp:3936
#20 0x00007f8b5a2b0c81 in XRE_main (argc=4, argv=0x7fff14202148, aAppData=0x7fff14200e20, aFlags=0)
    at /home/eitan/Mozilla/mozilla-central/toolkit/xre/nsAppRunner.cpp:4138
#21 0x0000000000404497 in do_main (argc=4, argv=0x7fff14202148, xreDirectory=0x7f8b6222c540) at /home/eitan/Mozilla/mozilla-central/browser/app/nsBrowserApp.cpp:275
#22 0x000000000040487a in main (argc=4, argv=0x7fff14202148) at /home/eitan/Mozilla/mozilla-central/browser/app/nsBrowserApp.cpp:635

---

## Comment 1 by eitan@monotonous.org
*2013-09-26T19:36:49Z*

Created attachment 810721
Fix case where utterance is cancelled before it is started.

The utterance is cancelled before their are enough samples for the stream to start. Also, in effect, we were sending 'end' events with no 'start' events.

---

## Comment 2 by smaug@mozilla.com
*2013-09-27T01:00:04Z*

Comment on attachment 810721
Fix case where utterance is cancelled before it is started.

s/NS_LITERAL_STRING("")/EmptyString()/

---

## Comment 3 by eitan@monotonous.org
*2013-09-27T17:03:35Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/2cf806c4ef2a

---

## Comment 4 by kwierso@gmail.com
*2013-09-28T02:20:00Z*

https://hg.mozilla.org/mozilla-central/rev/2cf806c4ef2a

---
