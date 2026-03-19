# Comments for MOZILLA-1669150

## Comment 0 by prathikshaprasadsuman@gmail.com
*2020-10-05T08:06:14Z*

We need to add a test to avoid regressing the race condition from Bug 1667762.

---

## Comment 1 by prathikshaprasadsuman@gmail.com
*2020-11-05T18:31:18Z*

Created attachment 9186066
Bug 1669150 - Add test to prevent regression of a race condition in logins backup deletion code that's preventing the login backup from getting deleted. r?sfoster

---

## Comment 2 by pulsebot@bmo.tld
*2020-11-09T16:30:51Z*

Pushed by prathikshaprasadsuman@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/ffc1bdd8e811
Add test to prevent regression of a race condition in logins backup deletion code that's preventing the login backup from getting deleted. r=sfoster

---

## Comment 3 by nbeleuzu@mozilla.com
*2020-11-09T21:57:56Z*

https://hg.mozilla.org/mozilla-central/rev/ffc1bdd8e811

---
