# Comments for MOZILLA-1401471

## Comment 0 by suro001@gmail.com
*2017-09-20T08:04:32Z*

http://searchfox.org/mozilla-central/rev/d08b24e613cac8c9c5a4131452459241010701e0/dom/media/MediaCache.cpp#1441

It is not safe to read mChannelOffset outside the cache monitor because mChannelOffset might be being updated in NotifyDataReceived() off the main thread.

We should always acquire the monitor before accessing mChannelOffset.

---

## Comment 1 by suro001@gmail.com
*2017-09-21T13:53:58Z*

Created attachment 8910741
Bug 1401471. P1 - make StreamAction a struct so we can associate data with each action in the future.

Review commit: https://reviewboard.mozilla.org/r/182192/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/182192/

---

## Comment 2 by suro001@gmail.com
*2017-09-21T13:53:58Z*

Created attachment 8910742
Bug 1401471. P2 - remove SEEK_AND_RESUME.

Review commit: https://reviewboard.mozilla.org/r/182194/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/182194/

---

## Comment 3 by suro001@gmail.com
*2017-09-21T13:53:58Z*

Created attachment 8910743
Bug 1401471. P3 - store the seek target in StreamAction so we won't need to read mChannelOffset outside the cache monitor.

Review commit: https://reviewboard.mozilla.org/r/182196/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/182196/

---

## Comment 4 by suro001@gmail.com
*2017-09-21T13:53:58Z*

Created attachment 8910744
Bug 1401471. P4 - always access mChannelOffset within the cache monitor.

Review commit: https://reviewboard.mozilla.org/r/182198/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/182198/

---

## Comment 5 by mozbugz@squelart.com
*2017-09-21T21:42:51Z*

Comment on attachment 8910741
Bug 1401471. P1 - make StreamAction a struct so we can associate data with each action in the future.

https://reviewboard.mozilla.org/r/182192/#review187720

---

## Comment 6 by mozbugz@squelart.com
*2017-09-21T21:43:40Z*

Comment on attachment 8910742
Bug 1401471. P2 - remove SEEK_AND_RESUME.

https://reviewboard.mozilla.org/r/182194/#review187722

---

## Comment 7 by mozbugz@squelart.com
*2017-09-21T21:50:19Z*

Comment on attachment 8910742
Bug 1401471. P2 - remove SEEK_AND_RESUME.

https://reviewboard.mozilla.org/r/182194/#review187728

::: dom/media/MediaCache.cpp:1131
(Diff revision 1)
>    struct StreamAction
>    {
>      enum
>      {
>        NONE,
>        SEEK,
> -      SEEK_AND_RESUME,
>        RESUME,
>        SUSPEND
>      } mTag = NONE;
> +    bool mResume = false;
>    };

Now that you're adding more tag-specific data, I'm thinking `Variant` may be a better choice?
(Though only one tag carries data at the moment, so it wouldn't actually help yet.)

So up to you if you want to change now, or it can be done if a future bug if we need to store data with other tags.

But at least, could you please add a comment above 'mResume', to indicate that it's only relevant in the SEEK case?

---

## Comment 8 by mozbugz@squelart.com
*2017-09-21T21:51:15Z*

Comment on attachment 8910743
Bug 1401471. P3 - store the seek target in StreamAction so we won't need to read mChannelOffset outside the cache monitor.

https://reviewboard.mozilla.org/r/182196/#review187726

---

## Comment 9 by mozbugz@squelart.com
*2017-09-21T21:52:07Z*

Comment on attachment 8910744
Bug 1401471. P4 - always access mChannelOffset within the cache monitor.

https://reviewboard.mozilla.org/r/182198/#review187730

---

## Comment 10 by suro001@gmail.com
*2017-09-22T02:28:37Z*

Comment on attachment 8910742
Bug 1401471. P2 - remove SEEK_AND_RESUME.

https://reviewboard.mozilla.org/r/182194/#review187728

> Now that you're adding more tag-specific data, I'm thinking `Variant` may be a better choice?
> (Though only one tag carries data at the moment, so it wouldn't actually help yet.)
> 
> So up to you if you want to change now, or it can be done if a future bug if we need to store data with other tags.
> 
> But at least, could you please add a comment above 'mResume', to indicate that it's only relevant in the SEEK case?

I will add a comment. I would like to avoid the complexity of Variant<> for the redundancy is acceptable given we have only a few members. I wish we had something like Rust enum which allows you to associate data with each enum variant.

---

## Comment 11 by suro001@gmail.com
*2017-09-22T02:34:02Z*

Comment on attachment 8910741
Bug 1401471. P1 - make StreamAction a struct so we can associate data with each action in the future.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182192/diff/1-2/

---

## Comment 12 by suro001@gmail.com
*2017-09-22T02:34:02Z*

Comment on attachment 8910742
Bug 1401471. P2 - remove SEEK_AND_RESUME.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182194/diff/1-2/

---

## Comment 13 by suro001@gmail.com
*2017-09-22T02:34:02Z*

Comment on attachment 8910743
Bug 1401471. P3 - store the seek target in StreamAction so we won't need to read mChannelOffset outside the cache monitor.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182196/diff/1-2/

---

## Comment 14 by suro001@gmail.com
*2017-09-22T02:34:02Z*

Comment on attachment 8910744
Bug 1401471. P4 - always access mChannelOffset within the cache monitor.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182198/diff/1-2/

---

## Comment 15 by suro001@gmail.com
*2017-09-22T02:37:13Z*

Thanks for the review!

---

## Comment 16 by pulsebot@bmo.tld
*2017-09-22T02:39:42Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ff9dbb6a6692
P1 - make StreamAction a struct so we can associate data with each action in the future. r=gerald
https://hg.mozilla.org/integration/autoland/rev/f871c6aa4d90
P2 - remove SEEK_AND_RESUME. r=gerald
https://hg.mozilla.org/integration/autoland/rev/554875cb6a2e
P3 - store the seek target in StreamAction so we won't need to read mChannelOffset outside the cache monitor. r=gerald
https://hg.mozilla.org/integration/autoland/rev/6a2c85349226
P4 - always access mChannelOffset within the cache monitor. r=gerald

---

## Comment 17 by pulsebot@bmo.tld
*2017-09-22T03:40:02Z*

Backout by philringnalda@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/fec2e3f42ddf
Backed out 4 changesets because it depends on 1401461 which is being backed out

---

## Comment 18 by suro001@gmail.com
*2017-09-22T09:09:00Z*

Comment on attachment 8910741
Bug 1401471. P1 - make StreamAction a struct so we can associate data with each action in the future.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182192/diff/2-3/

---

## Comment 19 by suro001@gmail.com
*2017-09-22T09:09:00Z*

Comment on attachment 8910742
Bug 1401471. P2 - remove SEEK_AND_RESUME.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182194/diff/2-3/

---

## Comment 20 by suro001@gmail.com
*2017-09-22T09:09:00Z*

Comment on attachment 8910743
Bug 1401471. P3 - store the seek target in StreamAction so we won't need to read mChannelOffset outside the cache monitor.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182196/diff/2-3/

---

## Comment 21 by suro001@gmail.com
*2017-09-22T09:09:00Z*

Comment on attachment 8910744
Bug 1401471. P4 - always access mChannelOffset within the cache monitor.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/182198/diff/2-3/

---

## Comment 22 by pulsebot@bmo.tld
*2017-09-22T09:11:22Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6726a06cf080
P1 - make StreamAction a struct so we can associate data with each action in the future. r=gerald
https://hg.mozilla.org/integration/autoland/rev/aa7c1fc82e56
P2 - remove SEEK_AND_RESUME. r=gerald
https://hg.mozilla.org/integration/autoland/rev/2682041ff5dc
P3 - store the seek target in StreamAction so we won't need to read mChannelOffset outside the cache monitor. r=gerald
https://hg.mozilla.org/integration/autoland/rev/f62add483860
P4 - always access mChannelOffset within the cache monitor. r=gerald

---

## Comment 23 by kwierso@gmail.com
*2017-09-22T21:32:34Z*

https://hg.mozilla.org/mozilla-central/rev/6726a06cf080
https://hg.mozilla.org/mozilla-central/rev/aa7c1fc82e56
https://hg.mozilla.org/mozilla-central/rev/2682041ff5dc
https://hg.mozilla.org/mozilla-central/rev/f62add483860

---
