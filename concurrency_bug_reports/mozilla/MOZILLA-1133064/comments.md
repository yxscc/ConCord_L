# Comments for MOZILLA-1133064

## Comment 0 by froydnj+bz@gmail.com
*2015-02-13T21:16:46Z*

Created attachment 8564348
media-metadata-decode-race.txt

[The stacks here are partially garbage, but I'm posting this in hopes that somebody more knowledgeable about the media innards might be able to see what is going on here.]

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by froydnj+bz@gmail.com
*2015-02-25T16:48:43Z*

bholley asked to be CC'd on dom/media/ bugs...bholley, do you know what might be going on here?

---

## Comment 2 by bholley@mozilla.com
*2015-02-25T20:06:30Z*

Would be helpful to have a link to the revision this was taken from so that I can look at line numbers.

Anyway, I'm totally willing to believe that metadata decoding is racey as hell. I'm doing a bunch of refactoring to fix up the threading model in this code, so I'll file a bug to improve the metadata decoding situation.

---

## Comment 3 by suro001@gmail.com
*2015-03-23T03:07:23Z*

I am also curious about the revision and line numbers. Since most data are protected by the decoder monitor, what else could it race?

---

## Comment 4 by bholley@mozilla.com
*2015-03-23T18:26:43Z*

(In reply to JW Wang [:jwwang] from comment #3)
> I am also curious about the revision and line numbers. Since most data are
> protected by the decoder monitor, what else could it race?

Bug 1136873 should land today - let's see if it's still there after that.

---

## Comment 5 by ajones@mozilla.com
*2015-10-04T21:56:07Z*

Does this issue still exist?

---

## Comment 6 by kwright@mozilla.com
*2021-01-27T00:17:37Z*

This is a stack for something that appears to be removed. I assume this fixed since it doesn't exist anymore.

---
