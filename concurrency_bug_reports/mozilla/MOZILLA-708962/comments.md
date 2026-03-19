# Comments for MOZILLA-708962

## Comment 0 by philringnalda@gmail.com
*2011-12-09T06:28:55Z*

https://tbpl.mozilla.org/php/getParsedLog.php?id=7845289&tree=Mozilla-Inbound
Rev4 MacOSX Snow Leopard 10.6 mozilla-inbound debug test xpcshell on 2011-12-08 21:35:26 PST for push 59c363453713

--- Mutex : Connection::sharedDBMutex (currently acquired)
 calling context
stacks_disabled+0[stacks_disabled +0x0]

###!!! Deadlock may happen NOW!

###!!! ASSERTION: Potential deadlock detected:
Cyclical dependency starts at
Mutex : Connection::sharedDBMutex (currently acquired)
Cycle completed at
Mutex : Connection::sharedDBMutex (currently acquired)

###!!! Deadlock may happen NOW!

: 'Error', file /builds/slave/m-in-osx64-dbg/build/obj-firefox/xpcom/build/BlockingResourceBase.cpp, line 161
XRE_TelemetryAccumulate+0x0001B6DE [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x016C084E]
XRE_AddManifestLocation+0x0000798F [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x01C7485F]
XRE_ChildProcessTypeToString+0x0000C30D [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x0000E22D]
XRE_ChildProcessTypeToString+0x0000F920 [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x00011840]
XRE_ChildProcessTypeToString+0x0000C1FC [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x0000E11C]
js::SecurityWrapper<js::Wrapper>::~SecurityWrapper()+0x0028D951 [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x016A4D81]
XRE_TelemetryAccumulate+0x00008E70 [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x016ADFE0]
XRE_TelemetryAccumulate+0x0001AAD0 [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x016BFC40]
XRE_TelemetryAccumulate+0x0001AF6B [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x016C00DB]
XRE_TelemetryAccumulate+0x0001B74F [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x016C08BF]
XRE_AddManifestLocation+0x0000798F [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x01C7485F]
XRE_ChildProcessTypeToString+0x0000C30D [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x0000E22D]
XRE_AddManifestLocation+0x0000918D [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/XUL +0x01C7605D]
PR_JoinThread+0x000001D6 [/Users/cltbld/talos-slave/test/build/NightlyDebug.app/Contents/MacOS/libnspr4.dylib +0x00022E66]
_pthread_start+0x0000014B [/usr/lib/libSystem.B.dylib +0x00039FD6]
###!!! ASSERTION: Potential deadlock detected:
Cyclical dependency starts at
Mutex : Connection::sharedDBMutex (currently acquired)
Cycle completed at
Mutex : Connection::sharedDBMutex (currently acquired)

###!!! Deadlock may happen NOW!

: 'Error', file /builds/slave/m-in-osx64-dbg/build/obj-firefox/xpcom/build/BlockingResourceBase.cpp, line 161
<<<<<<<
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Crash dump filename: /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/3633E3AC-5EC4-4328-BA3B-BA357E2A0466.dmp
Operating system: Mac OS X
                  10.6.8 10K549
CPU: amd64
     family 6 model 23 stepping 10
     2 CPUs

Crash reason:  EXC_BAD_ACCESS / KERN_INVALID_ADDRESS
Crash address: 0x0

Thread 14 (crashed)
 0  libmozalloc.dylib + 0x1ac5
    rbx = 0x706312f8   r12 = 0x056ed350   r13 = 0x706312f8   r14 = 0x0248a1f0
    r15 = 0x02631c70   rip = 0x00022ac5   rsp = 0x056ed310   rbp = 0x056ed320
    Found by: given as instruction pointer in context
 1  XUL + 0x12a1f
    rip = 0x00037a20   rsp = 0x056ed330
    Found by: stack scanning

---

## Comment 1 by tbplbot@gmail.com
*2011-12-09T20:13:16Z*

philor
https://tbpl.mozilla.org/php/getParsedLog.php?id=7858749&tree=Mozilla-Inbound
Rev3 MacOSX Leopard 10.5.8 mozilla-inbound debug test xpcshell on 2011-12-09 11:04:49

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 12 (crashed)

---

## Comment 2 by tbplbot@gmail.com
*2011-12-13T18:04:46Z*

mbrubeck%mozilla.com
https://tbpl.mozilla.org/php/getParsedLog.php?id=7906823&tree=Firefox
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test xpcshell on 2011-12-13 09:33:50

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 14 (crashed)

---

## Comment 3 by tbplbot@gmail.com
*2011-12-13T18:05:20Z*

mwu%mozilla.com
https://tbpl.mozilla.org/php/getParsedLog.php?id=7906823&tree=Firefox
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test xpcshell on 2011-12-13 09:33:50

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 14 (crashed)

---

## Comment 4 by tbplbot@gmail.com
*2011-12-15T16:54:52Z*

vporof
https://tbpl.mozilla.org/php/getParsedLog.php?id=7953504&tree=Try
Rev3 MacOSX Leopard 10.5.8 try debug test xpcshell on 2011-12-15 07:26:52

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 10 (crashed)

---

## Comment 5 by tbplbot@gmail.com
*2011-12-18T21:14:30Z*

philor
https://tbpl.mozilla.org/php/getParsedLog.php?id=8018843&tree=Firefox
Rev4 MacOSX Snow Leopard 10.6 mozilla-central debug test xpcshell on 2011-12-18 12:37:51

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 15 (crashed)

---

## Comment 6 by tbplbot@gmail.com
*2011-12-20T18:56:28Z*

philor
https://tbpl.mozilla.org/php/getParsedLog.php?id=8048516&tree=Larch
Rev4 MacOSX Snow Leopard 10.6 larch debug test xpcshell on 2011-12-19 19:21:09

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 14 (crashed)

---

## Comment 7 by tbplbot@gmail.com
*2011-12-24T10:12:32Z*

Ms2ger%gmail.com
https://tbpl.mozilla.org/php/getParsedLog.php?id=8139913&tree=Firefox
Rev4 MacOSX Snow Leopard 10.6 mozilla-central debug test xpcshell on 2011-12-24 01:46:41

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 15 (crashed)

---

## Comment 8 by tbplbot@gmail.com
*2011-12-30T19:28:09Z*

philor
https://tbpl.mozilla.org/php/getParsedLog.php?id=8235423&tree=Mozilla-Inbound
Rev3 MacOSX Leopard 10.5.8 mozilla-inbound debug test xpcshell on 2011-12-30 10:31:27

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 13 (crashed)

---

## Comment 9 by khuey@kylehuey.com
*2011-12-31T16:36:40Z*

What's happening here is that Telemetry calls into the service manager while a storage lock is being held, and the service manager spins the event loop causing us to reenter storage and attempt to acquire the lock again.

That getting a service can spin the event loop is pretty terrifying.

---

## Comment 10 by khuey@kylehuey.com
*2011-12-31T16:40:31Z*

(In reply to Kyle Huey [:khuey] (khuey@mozilla.com) from comment #9)
> That getting a service can spin the event loop is pretty terrifying.

And I mean that in the "we almost certainly have potential sg:crit bugs in code that didn't know that when it was written" sense.

---

## Comment 11 by tbplbot@gmail.com
*2012-01-01T18:44:20Z*

khuey
https://tbpl.mozilla.org/php/getParsedLog.php?id=8265954&tree=Firefox
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test xpcshell on 2012-01-01 10:17:24

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 11 (crashed)

---

## Comment 12 by vladan.bugzilla@gmail.com
*2012-01-09T16:13:25Z*

Created attachment 587002
Start Telemetry service at application start to avoid deadlock from GetService spinning event loop.

---

## Comment 13 by vladan.bugzilla@gmail.com
*2012-01-10T21:07:16Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a537453b1d66

---

## Comment 14 by tbplbot@gmail.com
*2012-01-11T01:03:39Z*

edmorley
https://tbpl.mozilla.org/php/getParsedLog.php?id=8460084&tree=Profiling
Rev3 MacOSX Leopard 10.5.8 profiling debug test xpcshell on 2012-01-10 15:24:37

TEST-UNEXPECTED-FAIL | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | test failed (with xpcshell return code: 1), see following log:
PROCESS-CRASH | /Users/cltbld/talos-slave/test/build/xpcshell/tests/extensions/cookie/test/unit/test_eviction.js | application crashed (minidump found)
Thread 14 (crashed)

---

## Comment 15 by emorley@mozilla.com
*2012-01-11T02:48:28Z*

https://hg.mozilla.org/mozilla-central/rev/a537453b1d66

---
