# Comments for MOZILLA-587171

## Comment 0 by honzab.moz@firemni.cz
*2010-08-13T21:41:16Z*

After redirects are asynchronous, there seems to be a race condition during redirect processing.  See bug 536294 comment 34.

We should check this race condition is really valid and if so, fix it.

---

## Comment 1 by josh@joshmatthews.net
*2010-09-15T20:14:49Z*

Created attachment 475605
Pass SetPriority IPC messages to redirected channels.


WIP patch to trigger SetPriority on the redirected channel.

---

## Comment 2 by josh@joshmatthews.net
*2010-09-16T22:23:03Z*

Comment on attachment 475605
Pass SetPriority IPC messages to redirected channels.

I'm not certain if this is the best way to do it.  It does avoid any race in the child, in that if there is a redirected channel it will be updated.  I don't know whether it's better to apply the priority to both channels or just the new one, however.

---

## Comment 3 by honzab.moz@firemni.cz
*2010-09-17T19:45:19Z*

Comment on attachment 475605
Pass SetPriority IPC messages to redirected channels.

You must check that mChannelListener->mRedirectChannel is not *this here otherwise we will have an infin. recursion.

---

## Comment 4 by josh@joshmatthews.net
*2010-09-18T08:13:45Z*

Created attachment 476501
Pass SetPriority IPC messages to redirected channels.


Good catch, thanks.

---

## Comment 5 by honzab.moz@firemni.cz
*2010-10-06T17:02:13Z*

Comment on attachment 476501
Pass SetPriority IPC messages to redirected channels.

You should also set the priority on mChannel.  The redirect might get vetoed and the priority setting should then take effect on the original channel.  With this patch it will be lost.

r=honzab with that change.

---

## Comment 6 by josh@joshmatthews.net
*2010-10-06T18:32:02Z*

Created attachment 481290
Pass SetPriority IPC messages to redirected channels.

Comments addressed.

---

## Comment 7 by josh@joshmatthews.net
*2010-10-08T04:53:57Z*

http://hg.mozilla.org/mozilla-central/rev/8e118657e810

---
