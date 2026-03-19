# Comments for MOZILLA-1398711

## Comment 0 by suro001@gmail.com
*2017-09-11T09:40:05Z*

http://searchfox.org/mozilla-central/rev/00fa5dacedb925022f53d025121f1a919508e7ce/dom/media/MediaCache.cpp#2115

mClosed is updated on the main thread without holding the lock. It is a data race to read mClosed off the main thread in Seek().

http://searchfox.org/mozilla-central/rev/00fa5dacedb925022f53d025121f1a919508e7ce/dom/media/MediaCache.cpp#2286

---

## Comment 1 by suro001@gmail.com
*2017-09-13T02:35:16Z*

Created attachment 8907384
Bug 1398711. P1 - remove unused methods.

Review commit: https://reviewboard.mozilla.org/r/179068/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/179068/

---

## Comment 2 by suro001@gmail.com
*2017-09-13T02:35:16Z*

Created attachment 8907385
Bug 1398711. P2 - write to mClosed only when the cache monitor is held.

This fixes the data race when Seek() read mClosed off the main thread.

Review commit: https://reviewboard.mozilla.org/r/179070/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/179070/

---

## Comment 3 by mozbugz@squelart.com
*2017-09-13T02:38:22Z*

Comment on attachment 8907384
Bug 1398711. P1 - remove unused methods.

https://reviewboard.mozilla.org/r/179068/#review184166

---

## Comment 4 by mozbugz@squelart.com
*2017-09-13T02:54:22Z*

Comment on attachment 8907385
Bug 1398711. P2 - write to mClosed only when the cache monitor is held.

https://reviewboard.mozilla.org/r/179070/#review184168

::: dom/media/MediaCache.h:225
(Diff revision 1)
>    void SetTransportSeekable(bool aIsTransportSeekable);
>    // This must be called (and return) before the ChannelMediaResource
>    // used to create this MediaCacheStream is deleted.
>    void Close();
>    // This returns true when the stream has been closed
>    bool IsClosed() const { return mClosed; }

AFAICS IsClosed() is only called from ChannelMediaResource::IsClosed(), which you nuked in P1, so you could get rid of this one too; that's one fewer instance of mClosed to worry about.

::: dom/media/MediaCache.h:227
(Diff revision 1)
>    bool IsAvailableForSharing() const
>    {
>      return !mClosed && !mIsPrivateBrowsing &&

What about this access?

---

## Comment 5 by suro001@gmail.com
*2017-09-13T03:12:12Z*

Comment on attachment 8907385
Bug 1398711. P2 - write to mClosed only when the cache monitor is held.

https://reviewboard.mozilla.org/r/179070/#review184168

> AFAICS IsClosed() is only called from ChannelMediaResource::IsClosed(), which you nuked in P1, so you could get rid of this one too; that's one fewer instance of mClosed to worry about.

It is used here: http://searchfox.org/mozilla-central/rev/e76c0fee79a34a3612740b33508276f4b37c3ee8/dom/media/MediaCache.cpp#243

It is safe for ResourceStreamIterator to call IsClosed() only after P2 is landed.

> What about this access?

IsAvailableForSharing() is called only on the main thread. I will add a main-thread assertion so it is easier to read and reason about the code.

---

## Comment 6 by mozbugz@squelart.com
*2017-09-13T03:25:48Z*

Comment on attachment 8907385
Bug 1398711. P2 - write to mClosed only when the cache monitor is held.

https://reviewboard.mozilla.org/r/179070/#review184168

> It is used here: http://searchfox.org/mozilla-central/rev/e76c0fee79a34a3612740b33508276f4b37c3ee8/dom/media/MediaCache.cpp#243
> 
> It is safe for ResourceStreamIterator to call IsClosed() only after P2 is landed.

Ah you're right, sorry -- Searchfox didn't find it!

> IsAvailableForSharing() is called only on the main thread. I will add a main-thread assertion so it is easier to read and reason about the code.

Thanks.

---

## Comment 7 by suro001@gmail.com
*2017-09-13T04:41:10Z*

Thanks for the review!

---

## Comment 8 by suro001@gmail.com
*2017-09-13T04:44:13Z*

Comment on attachment 8907384
Bug 1398711. P1 - remove unused methods.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/179068/diff/1-2/

---

## Comment 9 by suro001@gmail.com
*2017-09-13T04:44:13Z*

Comment on attachment 8907385
Bug 1398711. P2 - write to mClosed only when the cache monitor is held.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/179070/diff/1-2/

---

## Comment 10 by pulsebot@bmo.tld
*2017-09-13T04:47:18Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/84abfad4ada9
P1 - remove unused methods. r=gerald
https://hg.mozilla.org/integration/autoland/rev/b420bb292e68
P2 - write to mClosed only when the cache monitor is held. r=gerald

---

## Comment 11 by aryx.bugmail@gmx-topmail.de
*2017-09-13T11:44:28Z*

https://hg.mozilla.org/mozilla-central/rev/84abfad4ada9
https://hg.mozilla.org/mozilla-central/rev/b420bb292e68

---
