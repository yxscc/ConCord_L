# Comments for MOZILLA-595604

## Comment 0 by scoobidiver@netcourrier.com
*2010-09-12T08:09:26Z*

Build : Mozilla/5.0 (Windows NT 6.1; WOW64; rv:2.0b6pre) Gecko/20100911 Firefox/4.0b6pre

This is a new crash signature.
According to all the comments, it happens when running peacekeeper benchmark.
The first comment was written about b6pre/20100909 build.
I can not reproduce.

Signature	js_GetPropertyHelper(JSContext*, JSObject*, int, unsigned int, js::Value*)
UUID	79462e1a-4f8d-48a3-84a9-823942100911
Time 	2010-09-11 10:09:14.459319
Uptime	9735
Last Crash	73212 seconds (20.3 hours) before submission
Install Age	9840 seconds (2.7 hours) since version was first installed.
Product	Firefox
Version	4.0b6pre
Build ID	20100911044632
Branch	2.0
OS	Windows NT
OS Version	6.1.7600
CPU	x86
CPU Info	AuthenticAMD family 16 model 5 stepping 2
Crash Reason	EXCEPTION_ACCESS_VIOLATION
Crash Address	0x5b184110
User Comments	Peacekeeper benchmark. Fading orange squares test
App Notes 	AdapterVendorID: 10de, AdapterDeviceID: 0611

Crashing Thread
Frame 	Module 	Signature [Expand] 	Source
0 	xul.dll 	js_GetPropertyHelper 	js/src/jsobj.cpp:4779
1 	xul.dll 	js_GetProperty 	js/src/jsobj.cpp:4863
2 	xul.dll 	js::mjit::ic::GetProp 	js/src/methodjit/PolyIC.cpp:2067

---

## Comment 1 by jypenator@gmail.com
*2010-09-13T07:30:12Z*

These two crashes happens also when running Peacekeeper with method JIT. Once is different (hint of a dead lock), the other similar to the one reported buy on the GetProp:

http://crash-stats.mozilla.com/report/index/e641c148-d549-415f-b9dd-6499b2100913
http://crash-stats.mozilla.com/report/index/bp-824eb3e8-6e14-4ad6-a300-091212100913

---

## Comment 2 by dmandelin@mozilla.com
*2010-09-13T19:58:39Z*

I get the ic::GetProp version. Apparently a bogus object (address looks like it might be ok, but contents are mostly 0xdadadada) is getting read in from the stack. I wonder if this could be a thread/GC fault.

---

## Comment 3 by dmandelin@mozilla.com
*2010-09-14T01:16:45Z*

We know the cause now. The call IC update() method calls the compiler, but without pushing a frame for the function being compiled. This is required so that if the compiler fails, we can throw an exception from the function we are trying to call. It also happens that the compiler, in the callprop_str case, calls js_GetClassPrototype with a NULL scope chain. This does the lookup using the current scope chain. But this is wrong if we haven't pushed a frame: we're using the scope chain of the caller instead of the callee.

The crash here could probably be quick-fixed by passing globalObj to js_GetClassPrototype in the compiler. But we want to fix it better by pushing the frame. This will take a little longer, because the update() function needs to be rearranged a bit for that to work. But hopefully I can still get it knocked off tomorrow.

---

## Comment 4 by dmandelin@mozilla.com
*2010-09-14T22:27:44Z*

Created attachment 475265
Patch

---

## Comment 5 by dvander@alliedmods.net
*2010-09-15T01:07:14Z*

Comment on attachment 475265
Patch

I like the new UncachedCallResult, just one nit:

>+        // TODO check on this condition.

TODO

---

## Comment 6 by dvander@alliedmods.net
*2010-09-15T01:07:46Z*

Also, we could avoid bloating CallICInfo by passing in regs.pc from before the call, but seems unimportant.

---

## Comment 7 by dmandelin@mozilla.com
*2010-09-15T18:39:25Z*

http://hg.mozilla.org/tracemonkey/rev/0618119a1f3d

Thanks for catching the TODO. We went over it verbally, which is probably why I forgot to delete the comment.

---

## Comment 8 by dchubrick@gmail.com
*2010-09-16T05:04:58Z*

Hi All, new to this too. I started getting this crash too with pre7. Not sure if you all got this hammered out yet, but here's my log from today's build just in case. I got a different memory address and different thread than above though.

I was wondering initially if this was due the acceleration, but I turned everything off/disabled and still dropping out on me. Appears from this thread it isn't.


Signature	@cb1eddd2
UUID	16b8bd84-a106-45d7-9b39-8a7b02100915
Process Type	
Time 	2010-09-15 21:36:19.682194
Uptime	83
Last Crash	340 seconds (5.7 minutes) before submission
Install Age	731 seconds (12.2 minutes) since version was first installed.
Product	Firefox
Version	4.0b7pre
Build ID	20100915073756
Branch	2.0
OS	Windows NT
OS Version	6.0.6002 Service Pack 2
CPU	x86
CPU Info	GenuineIntel family 6 model 15 stepping 13
Crash Reason	EXCEPTION_ACCESS_VIOLATION_EXEC
Crash Address	ffffffffcb1eddd2
User Comments	Clean profile - everything set to off/disabled, still crashing
App Notes 	AdapterVendorID: 10de, AdapterDeviceID: 0427
Processor Notes 	No module was identified as Flash
EMCheckCompatibility	True
Bugzilla - Report this Crash
Crashing Thread
Frame 	Module 	Signature [Expand] 	Source
0 		@cb1eddd2 	
1 	xul.dll 	JSObject::getProperty 	js/src/jsobj.h:1042
2 	xul.dll 	js::mjit::ic::GetProp 	js/src/methodjit/PolyIC.cpp:2077

---

## Comment 9 by dchubrick@gmail.com
*2010-09-16T05:21:36Z*

Also, d452582b-1991-4670-8271-68bc72100915

That's first one for me.

---

## Comment 10 by sayrer@gmail.com
*2010-09-16T16:42:03Z*

http://hg.mozilla.org/mozilla-central/rev/0618119a1f3d

---

## Comment 11 by scoobidiver@netcourrier.com
*2010-09-18T17:29:16Z*

*** Bug 597313 has been marked as a duplicate of this bug. ***

---
