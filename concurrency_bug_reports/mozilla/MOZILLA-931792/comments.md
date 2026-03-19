# Comments for MOZILLA-931792

## Comment 0 by choller@mozilla.com
*2013-10-28T14:18:36Z*

TSan shows a race in the Canary class of nsThread.cpp:


WARNING: ThreadSanitizer: data race (pid=521)
  Write of size 4 at 0x7f41cfe47948 by main thread:
    #0 Canary xpcom/threads/nsThread.cpp:507 (libxul.so+0x000002d375cf)
    #1 Canary xpcom/threads/nsThread.cpp:515 (libxul.so+0x000002d367c1)
    #2 NS_ProcessNextEvent xpcom/glue/nsThreadUtils.cpp:251 (libxul.so+0x000002cc7659)
    #3 Run ipc/glue/MessagePump.cpp:85 (libxul.so+0x0000022a34f0)
    #4 RunInternal ipc/chromium/src/base/message_loop.cc:220 (libxul.so+0x000002dc5900)
    #5 Run widget/xpwidgets/nsBaseAppShell.cpp:161 (libxul.so+0x000002184a86)
    #6 Run toolkit/components/startup/nsAppStartup.cpp:268 (libxul.so+0x000001e923e9)
    #7 XRE_mainRun toolkit/xre/nsAppRunner.cpp:3886 (libxul.so+0x0000008e6eac)
    #8 XRE_main toolkit/xre/nsAppRunner.cpp:3954 (libxul.so+0x0000008e72c2)
    #9 XRE_main toolkit/xre/nsAppRunner.cpp:4156 (libxul.so+0x0000008e7a40)
    #10 do_main browser/app/nsBrowserApp.cpp:275 (exe+0x000000082ec0)
    #11 __libc_start_main /build/buildd/eglibc-2.15/csu/libc-start.c:226 (libc.so.6+0x00000002176c)

  Previous read of size 4 at 0x7f41cfe47948 by thread T14:
    #0 ~Canary xpcom/threads/nsThread.cpp:518 (libxul.so+0x000002d36b11)
    #1 NS_ProcessNextEvent xpcom/glue/nsThreadUtils.cpp:251 (libxul.so+0x000002cc7659)
    #2 ThreadFunc xpcom/threads/nsThread.cpp:250 (libxul.so+0x000002d3543c)
    #3 _pt_root nsprpub/pr/src/pthreads/ptthread.c:213 (libnspr4.so+0x00000003df5d)

  Thread T14 'Cache I/O' (tid=546, running) created by main thread at:
[...]

SUMMARY: ThreadSanitizer: data race xpcom/threads/nsThread.cpp:507 Canary


Right now, this looks like a false positive to me, because one access is on the constructor, and the other is in the destructor:

>  Canary() {
> [...]
>        sOutputFD = env_var_flag ? (env_var_flag[0] ?
>                                    open(env_var_flag, flags, mode) :
>                                    STDERR_FILENO) : 0;
> [...]
>  }
>
>  ~Canary() {
>    if (sOutputFD != 0 && EventLatencyIsImportant())
>      ualarm(0, 0);
>  }


The tool seems to assume that we're racing on sOutputFD. I don't know if that's possible by the standard though. I'm filing this bug so we can track the issue and I'll ping the TSan developers.

---

## Comment 1 by choller@mozilla.com
*2013-10-28T14:32:16Z*

As kcc pointed out on the TSan list, the sOutputFD field is static (duh!) and the constructor of one object is racing with the destructor of another object. This should be fixed.

---

## Comment 2 by choller@mozilla.com
*2013-10-28T14:36:07Z*

Brad, you wrote this code long ago, could you take a look or suggest someone to fix it?

---

## Comment 3 by tbsaunde+mozbugs@tbsaunde.org
*2013-10-28T16:56:57Z*

(In reply to Christian Holler (:decoder) from comment #1)
> As kcc pointed out on the TSan list, the sOutputFD field is static (duh!)
> and the constructor of one object is racing with the destructor of another
> object. This should be fixed.

the obvious fix would be to move the EventLatencyMatters() checks before the sOutputFD checks, but that would be kind of sad because it would be a tad slower and I don't think there's a sane optimization that actually breaks this code.  The fd is only ever written on the main thread and the off main thread reads can race those writes but they don't matter because the off main thread check will fail.

On the other hand I wonder if we could just open and close this fd once at shutdown and startup when theyres only one thread.
However I wonder if we could just init and close the fd before and after we have any other threads.

---

## Comment 4 by lassey@chromium.org
*2013-10-28T17:33:09Z*

Created attachment 823445
canary_tsan.patch

Assuming this isn't an ASAN build, calling NS_IsNainThread() first shouldn't be a perf hit.

If we're really worried about that I think adding a 'if (sOutputFD == 0) return;' at the top of the constructor would be safe, though would probably still make Tsan complain.

---

## Comment 5 by tbsaunde+mozbugs@tbsaunde.org
*2013-10-28T17:57:13Z*

(In reply to Brad Lassey [:blassey] (use needinfo?) from comment #4)
> Created attachment 823445
> canary_tsan.patch
> 
> Assuming this isn't an ASAN build, calling NS_IsNainThread() first shouldn't
> be a perf hit.

Well, it will always be a load from tls instead of a normal load so I'm not really worried.

---

## Comment 6 by tbsaunde+mozbugs@tbsaunde.org
*2013-10-29T20:59:21Z*

Created attachment 824249
bug 931792 - only init sCanaryOutputFD once

I don't see any reason we can't just deal with this if we need to when we create the main thread and thus not possible have any silly races.

---

## Comment 7 by benjamin@smedbergs.us
*2013-10-30T19:55:43Z*

Comment on attachment 824249
bug 931792 - only init sCanaryOutputFD once

Since we're making this init at startup, can we put this in nsThreadManager::Init? Having the aMainThread check in the nsThread constructor seems a little odd.

---

## Comment 8 by tbsaunde+mozbugs@tbsaunde.org
*2013-10-30T20:03:43Z*

(In reply to Benjamin Smedberg  [:bsmedberg] from comment #7)
> Comment on attachment 824249
> bug 931792 - only init sCanaryOutputFD once
> 
> Since we're making this init at startup, can we put this in
> nsThreadManager::Init? Having the aMainThread check in the nsThread
> constructor seems a little odd.

it means making sCanaryOutputFD non-static, but if that's fine with you I have no objection.

---

## Comment 9 by benjamin@smedbergs.us
*2013-10-30T20:48:58Z*

Comment on attachment 823445
canary_tsan.patch

I'm told this patch isn't useful.

---

## Comment 10 by tbsaunde+mozbugs@tbsaunde.org
*2013-10-31T18:11:48Z*

Created attachment 825414
bug 931792 - only init sCanaryOutputFD once

I'm not sure I like this any more, but here you go.

---

## Comment 11 by tbsaunde+mozbugs@tbsaunde.org
*2013-11-07T21:59:35Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/be317170d5ae

---

## Comment 12 by cbook@mozilla.com
*2013-11-08T12:44:28Z*

https://hg.mozilla.org/mozilla-central/rev/be317170d5ae

---
