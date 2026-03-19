# Comments for MOZILLA-1931419

## Comment 0 by dkeeler@mozilla.com
*2024-11-14T19:54:31Z*

Right now, in theory, multiple contexts could cause concurrent OSKeyStore operations to occur. This may be causing problems, and in any case isn't what we want.

---

## Comment 1 by dkeeler@mozilla.com
*2024-11-14T20:07:49Z*

Created attachment 9437817
Bug 1931419 - prevent concurrent OSKeyStore operations r?jschanck

---

## Comment 2 by dkeeler@mozilla.com
*2024-11-14T20:08:12Z*

Created attachment 9437818
Bug 1931419 - remove unused code from LibSecret r?jschanck

---

## Comment 3 by dkeeler@mozilla.com
*2024-11-14T20:08:27Z*

Created attachment 9437819
Bug 1931419 - use preexisting unique pointer support for GError in LibSecret r?jschanck

---

## Comment 4 by pulsebot@bmo.tld
*2024-11-15T16:42:52Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4a79d6d46faf
prevent concurrent OSKeyStore operations r=jschanck
https://hg.mozilla.org/integration/autoland/rev/a9002a0c31d3
remove unused code from LibSecret r=jschanck
https://hg.mozilla.org/integration/autoland/rev/4f118f965b7a
use preexisting unique pointer support for GError in LibSecret r=jschanck

---

## Comment 5 by smolnar@mozilla.com
*2024-11-15T21:09:18Z*

https://hg.mozilla.org/mozilla-central/rev/4a79d6d46faf
https://hg.mozilla.org/mozilla-central/rev/a9002a0c31d3
https://hg.mozilla.org/mozilla-central/rev/4f118f965b7a

---
