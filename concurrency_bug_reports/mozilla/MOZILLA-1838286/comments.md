# Comments for MOZILLA-1838286

## Comment 0 by gsvelto@mozilla.com
*2023-06-13T18:08:04Z*

Crash report: https://crash-stats.mozilla.org/report/index/ece269a7-d742-4085-843b-eae8f0230613

Reason: ```EXCEPTION_STACK_BUFFER_OVERRUN / FAST_FAIL_GUARD_ICALL_CHECK_FAILURE```

Top 8 frames of crashing thread:
```
0  ntdll.dll  LdrpICallHandler  
1  ntdll.dll  RtlpExecuteHandlerForException  
2  ntdll.dll  RtlDispatchException  
3  ntdll.dll  KiUserExceptionDispatch  
4  ntdll.dll  LdrpDispatchUserCallTarget  
5  mozglue.dll  mozilla::interceptor::FuncHook<mozilla::interceptor::WindowsDllInterceptor<mozilla::interceptor::VMSharingPolicyShared>, void  const  toolkit/xre/dllservices/mozglue/nsWindowsDllInterceptor.h:150
5  mozglue.dll  patched_BaseThreadInitThunk  toolkit/xre/dllservices/mozglue/WindowsDllBlocklist.cpp:620
6  ntdll.dll  RtlUserThreadStart  
```
This is a low-volume crash but with consistent stacks and reasons. It's intercepted by WER since it's triggered by a `__fastfail()` call. It's unclear what's going on in the crashing thread but in several crashes there's always another thread doing a call to `KERNEL.DLL` which is often `FlushInstructionCache()`. Could this be some kind of race in the interceptor?

---

## Comment 1 by yjuglaret@mozilla.com
*2023-11-02T10:13:39Z*

Created attachment 9361572
write-order.txt

This is caused by a race condition in our interception code indeed. The trampoline address `mOrigFunc` is set *after* we alter the code of the hooked function (see attachment). So if between the two writes, the hooked function gets called on another thread and we reach the part of our patched function that calls the trampoline, we will crash because `mOrigFunc` still has its `nullptr` initial value. This seems to be most commonly happening for `BaseThreadInitThunk`, for which a thread starting between the two writes would result in crash. The crash stack is a bit obscure, but that is because we crash as part of a CFG check failure (which are guarded to force crashing without any possible handling of the exception), rather than a regular null pointer dereference.

---

## Comment 2 by yjuglaret@mozilla.com
*2023-11-02T12:15:50Z*

The race in comment 0 is when execution manages to reach our own function (here, `patched_BaseThreadInitThunk`). But another thread can also be executing the code of the hooked function (here, `BaseThreadInitThunk`) *while* we are altering the code of the hooked function. As far as I can tell, we currently don't do anything to prevent this kind of race either. With our `BaseThreadInitThunk` example, this results in crashes in the signature that I am adding, where the instruction pointer is in the middle of `BaseThreadInitThunk` with a bad instruction.

---

## Comment 3 by yjuglaret@mozilla.com
*2023-11-03T09:53:04Z*

Moving the race condition from comment 2 to separate bug 1862920 because these issues can be fixed independently.

---

## Comment 4 by yjuglaret@mozilla.com
*2023-11-03T10:21:10Z*

Created attachment 9361792
Bug 1838286 - Fix a race condition with in-process DLL interception. r=handyman,#win-reviewers


If a thread starts running a detoured function right after we
succesfully commited our 13-bytes patch, there is a short delay where it
can reach the patched_XXX function and try to call stub_XXX while
stub_XXX.mOrigFunc is still a null pointer.

We fix this specific race condition, which materializes mostly as
crashes in patched_BaseThreadInitThunk when trying to call
stub_BaseThreadInitThunk in the current code base.

---

## Comment 5 by pulsebot@bmo.tld
*2023-11-03T17:02:55Z*

Pushed by yjuglaret@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/23d10245957f
Fix a race condition with in-process DLL interception. r=win-reviewers,gstoll

---

## Comment 6 by ctuns@mozilla.com
*2023-11-04T09:23:17Z*

https://hg.mozilla.org/mozilla-central/rev/23d10245957f

---

## Comment 7 by yjuglaret@mozilla.com
*2023-11-06T08:21:31Z*

Comment on attachment 9361792
Bug 1838286 - Fix a race condition with in-process DLL interception. r=handyman,#win-reviewers

### Beta/Release Uplift Approval Request
* **User impact if declined**: Crashes, coming most likely from users of third-party products (in particular, antivirus) that create threads early in the Firefox process.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Very simple stability patch that performs a memory write earlier than before. Does not alter behavior, except in the race condition scenario that we intend to fix.
* **String changes made/needed**: 
* **Is Android affected?**: No

---

## Comment 8 by dsmith@mozilla.com
*2023-11-06T14:36:32Z*

Comment on attachment 9361792
Bug 1838286 - Fix a race condition with in-process DLL interception. r=handyman,#win-reviewers

Approved for 120.0b8

---

## Comment 9 by pulsebot@bmo.tld
*2023-11-06T17:08:23Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/32ca71a71f6a

---

## Comment 10 by ryanvm@gmail.com
*2023-12-07T02:14:39Z*

Please nominate this for ESR115 approval when you get a chance.

---

## Comment 11 by yjuglaret@mozilla.com
*2023-12-11T07:16:13Z*

Comment on attachment 9361792
Bug 1838286 - Fix a race condition with in-process DLL interception. r=handyman,#win-reviewers

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: 115 branch is affected and the fix is simple with very low risk.
* **User impact if declined**: Crashes, coming most likely from users of third-party products (in particular, antivirus) that create threads early in the Firefox process.
* **Fix Landed on Version**: 120
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Very simple stability patch that performs a memory write earlier than before. Does not alter behavior, except in the race condition scenario that we intend to fix. Verified in 120.

---

## Comment 12 by ryanvm@gmail.com
*2023-12-11T14:44:00Z*

Comment on attachment 9361792
Bug 1838286 - Fix a race condition with in-process DLL interception. r=handyman,#win-reviewers

Approved for 115.6esr.

---

## Comment 13 by pulsebot@bmo.tld
*2023-12-11T14:46:43Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/5722386fbf57

---
