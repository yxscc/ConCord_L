# Comments for MOZILLA-1667762

## Comment 0 by prathikshaprasadsuman@gmail.com
*2020-09-28T12:15:38Z*

See https://bugzilla.mozilla.org/show_bug.cgi?id=1647934#c7.

---

## Comment 1 by prathikshaprasadsuman@gmail.com
*2020-09-29T12:01:55Z*

Created attachment 9178426
Bug 1667762 - Fix a race condition in logins backup deletion code that's preventing the backup from getting deleted. r?sfoster

---

## Comment 2 by pulsebot@bmo.tld
*2020-10-06T06:04:23Z*

Pushed by sfoster@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/43467c261c23
Fix a race condition in logins backup deletion code that's preventing the backup from getting deleted. r=sfoster

---

## Comment 3 by btara@mozilla.com
*2020-10-06T16:20:45Z*

https://hg.mozilla.org/mozilla-central/rev/43467c261c23

---

## Comment 4 by timea.babos@softvision.com
*2020-10-07T12:14:08Z*

Verified-fixed on latest Nightly 83.0a1 (2020-10-06) (64-bit) on Windows 7/10, MacOS 10.15 and Ubuntu 16.04. The logins backup json will no longer be restored after it was deleted.

---
