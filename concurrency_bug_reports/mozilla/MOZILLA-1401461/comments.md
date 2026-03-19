# Comments for MOZILLA-1401461

## Comment 0 by suro001@gmail.com
*2017-09-20T06:31:58Z*

Reading mResource (which might happen off the main thread) is a data race if Revoke() is happening on the main thread at the same time. We will remove Revoke() and constify mResource so it is safe to read mResource on all threads.

[1] http://searchfox.org/mozilla-central/rev/d08b24e613cac8c9c5a4131452459241010701e0/dom/media/ChannelMediaResource.cpp#95
[2] http://searchfox.org/mozilla-central/rev/d08b24e613cac8c9c5a4131452459241010701e0/dom/media/ChannelMediaResource.h#130

---

## Comment 1 by suro001@gmail.com
*2017-09-21T02:59:14Z*

Created attachment 8910572
Bug 1401461. P1 - protect access to ChannelMediaResource::Listener::mResource.

See comment 0 for the rationale. We check |aRequest != mResource->mChannel|
to know if a new channel is being loaded and the call should be aborted.

Review commit: https://reviewboard.mozilla.org/r/182022/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/182022/

---

## Comment 2 by suro001@gmail.com
*2017-09-21T02:59:14Z*

Created attachment 8910573
Bug 1401461. P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel.

Review commit: https://reviewboard.mozilla.org/r/182024/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/182024/

---

## Comment 3 by mozbugz@squelart.com
*2017-09-21T03:06:13Z*

Comment on attachment 8910572
Bug 1401461. P1 - protect access to ChannelMediaResource::Listener::mResource.

https://reviewboard.mozilla.org/r/182022/#review187368

---

## Comment 4 by mozbugz@squelart.com
*2017-09-21T03:07:11Z*

Comment on attachment 8910573
Bug 1401461. P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel.

https://reviewboard.mozilla.org/r/182024/#review187370

---

## Comment 5 by suro001@gmail.com
*2017-09-21T04:34:49Z*

Thanks!

---

## Comment 6 by pulsebot@bmo.tld
*2017-09-21T04:36:20Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0ceb7e5789f4
P1 - remove ChannelMediaResource::Listener::Revoke(). r=gerald
https://hg.mozilla.org/integration/autoland/rev/ddfa978c27f7
P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel. r=gerald

---

## Comment 7 by aryx.bugmail@gmx-topmail.de
*2017-09-21T09:24:40Z*

Backed out for leaking in mochitest run on Windows 7 debug:

https://hg.mozilla.org/integration/autoland/rev/104d47ebd0d94af8ede278d9be6beb6d68f5c4e0
https://hg.mozilla.org/integration/autoland/rev/58e2fc0076b728539fdfb632ae314bd911338759

Push with failures: https://treeherder.mozilla.org/#/jobs?repo=autoland&revision=ddfa978c27f7125395975b1e3f6b6acfd12a753f&filter-resultStatus=testfailed&filter-resultStatus=busted&filter-resultStatus=exception&filter-resultStatus=retry&filter-resultStatus=usercancel&filter-resultStatus=runnable
Failure log: https://treeherder.mozilla.org/logviewer.html#?job_id=132418078&repo=autoland

> TEST-UNEXPECTED-FAIL | leakcheck | default process: 292 bytes leaked (CondVar, Mutex, Runnable, ThreadEventTarget, ThreadTargetSink, ...)

---

## Comment 8 by aryx.bugmail@gmx-topmail.de
*2017-09-21T09:25:16Z*

*** Bug 1401890 has been marked as a duplicate of this bug. ***

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2017-09-21T09:27:36Z*

*** Bug 1401887 has been marked as a duplicate of this bug. ***

---

## Comment 10 by suro001@gmail.com
*2017-09-21T09:48:16Z*

https://treeherder.mozilla.org/logviewer.html#?job_id=132418075&repo=autoland&lineNumber=45025

[5300, Main Thread] ###!!! ASSERTION: Failed Dispatch after xpcom-shutdown-threads: 'false', file z:/build/build/src/xpcom/threads/ThreadEventTarget.cpp, line 136
#01: mozilla::ThreadEventTarget::Dispatch(already_AddRefed<nsIRunnable>,unsigned int) [xpcom/threads/ThreadEventTarget.cpp:136]
#02: nsThread::Dispatch(already_AddRefed<nsIRunnable>,unsigned int) [xpcom/threads/nsThread.cpp:646]
#03: mozilla::FileBlockCache::Close() [dom/media/FileBlockCache.cpp:203]
#04: mozilla::FileBlockCache::~FileBlockCache() [dom/media/FileBlockCache.cpp:177]
#05: mozilla::MediaBlockCacheBase::Release() [dom/media/MediaBlockCacheBase.h:39]
#06: mozilla::MediaCache::~MediaCache() [dom/media/MediaCache.cpp:304]
#07: mozilla::MediaCacheStream::~MediaCacheStream() [dom/media/MediaCache.cpp:2093]
#08: mozilla::ChannelMediaResource::~ChannelMediaResource() [dom/media/ChannelMediaResource.cpp:52]
#09: mozilla::MediaResource::Destroy() [dom/media/MediaResource.cpp:57]
#10: mozilla::MediaResource::Release() [dom/media/MediaResource.cpp:68]
#11: mozilla::ChannelMediaResource::Listener::~Listener() [dom/media/ChannelMediaResource.h:116]
#12: nsCOMPtr<nsIStreamListener>::~nsCOMPtr<nsIStreamListener>() [xpcom/base/nsCOMPtr.h:426]
#13: mozilla::dom::MediaDocumentStreamListener::Release() [dom/html/MediaDocument.cpp:40]
#14: mozilla::dom::VideoDocument::~VideoDocument()

It is too late for ~Listener() to drop its reference to ChannelMediaResource. We still need Revoke() to manually break the reference cycle.

---

## Comment 11 by suro001@gmail.com
*2017-09-21T13:51:06Z*

Comment on attachment 8910572
Bug 1401461. P1 - protect access to ChannelMediaResource::Listener::mResource.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182022/diff/1-2/

---

## Comment 12 by suro001@gmail.com
*2017-09-21T13:51:06Z*

Comment on attachment 8910573
Bug 1401461. P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182024/diff/1-2/

---

## Comment 13 by mozbugz@squelart.com
*2017-09-21T21:39:20Z*

Comment on attachment 8910572
Bug 1401461. P1 - protect access to ChannelMediaResource::Listener::mResource.

https://reviewboard.mozilla.org/r/182022/#review187716

r+ as-is. Suggestion for another bug:

::: dom/media/ChannelMediaResource.h:135
(Diff revision 2)
> +    Mutex mMutex;
> +    // mResource should only be modified on the main thread with the lock.
> +    // So it can be read without lock on the main thread or on other threads
> +    // with the lock.
>      RefPtr<ChannelMediaResource> mResource;

Not an actual issue for this bug, just thinking out loud:
I've seen this pattern in a few places. Would it be worth having a templated class that ensures this kind of variable is correctly accessed?
E.g.:
template<typename T>
class OnlyWrittenOnMutexedMainThread
{
public:
  // special member functions as needed...
  // Write on main thread with lock.
  T& Ref(MutexAutoLock& aProofOfLock) { MOZ_ASSERT(NS_IsMainThread();) return mVar; }
  // Read on main thread without lock.
  const T& Get() { MOZ_ASSERT(NS_IsMainThread();) return mVar; }
  // Read elsewhere with lock.
  const T& Get(MutexAutoLock& aProofOfLock) { return mVar; }
private:
  T mVar;
}

---

## Comment 14 by mozbugz@squelart.com
*2017-09-21T21:40:38Z*

Comment on attachment 8910573
Bug 1401461. P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel.

https://reviewboard.mozilla.org/r/182024/#review187718

Still r+.

---

## Comment 15 by suro001@gmail.com
*2017-09-22T02:16:56Z*

Comment on attachment 8910572
Bug 1401461. P1 - protect access to ChannelMediaResource::Listener::mResource.

https://reviewboard.mozilla.org/r/182022/#review187716

> Not an actual issue for this bug, just thinking out loud:
> I've seen this pattern in a few places. Would it be worth having a templated class that ensures this kind of variable is correctly accessed?
> E.g.:
> template<typename T>
> class OnlyWrittenOnMutexedMainThread
> {
> public:
>   // special member functions as needed...
>   // Write on main thread with lock.
>   T& Ref(MutexAutoLock& aProofOfLock) { MOZ_ASSERT(NS_IsMainThread();) return mVar; }
>   // Read on main thread without lock.
>   const T& Get() { MOZ_ASSERT(NS_IsMainThread();) return mVar; }
>   // Read elsewhere with lock.
>   const T& Get(MutexAutoLock& aProofOfLock) { return mVar; }
> private:
>   T mVar;
> }

Yeah, I thought about that too. But I stopped immediately for I couldn't find a good name for this class, or for below members. http://searchfox.org/mozilla-central/rev/15ce5cb2db0c85abbabe39a962b0e697c9ef098f/dom/media/MediaCache.h#444-467 I believe the idea that if you can't find a good name for a function or class, it probably means you haven't though it through.

---

## Comment 16 by pulsebot@bmo.tld
*2017-09-22T02:18:36Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e3c36a62b5b1
P1 - protect access to ChannelMediaResource::Listener::mResource. r=gerald
https://hg.mozilla.org/integration/autoland/rev/20a0000f97bc
P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel. r=gerald

---

## Comment 17 by pulsebot@bmo.tld
*2017-09-22T03:40:00Z*

Backout by philringnalda@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/c5cd3ceffc28
Backed out 2 changesets for being the wrong patches

---

## Comment 18 by pulsebot@bmo.tld
*2017-09-22T09:08:43Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d0a767cd8383
P1 - protect access to ChannelMediaResource::Listener::mResource. r=gerald
https://hg.mozilla.org/integration/autoland/rev/c8bf13603933
P2 - don't call mChannelStatistics.AddBytes() if the data is from an old channel. r=gerald

---

## Comment 19 by kwierso@gmail.com
*2017-09-22T21:32:32Z*

https://hg.mozilla.org/mozilla-central/rev/d0a767cd8383
https://hg.mozilla.org/mozilla-central/rev/c8bf13603933

---
