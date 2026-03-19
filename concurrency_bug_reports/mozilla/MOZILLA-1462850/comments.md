# Comments for MOZILLA-1462850

## Comment 0 by wptsync@mozilla.bugs
*2018-05-19T01:22:46Z*

Sync web-platform-tests PR 11082 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/w3c/web-platform-tests/pull/11082
Details from upstream follow.

Mike Pennisi <mike@mikepennisi.com> wrote:
>  [css-fonts] Avoid race condition
>  
>  @gsnedders @Ms2ger I'm not certain that my rationale is sound, so I've over-explained a bit to help you show me if/where I've gone wrong.
>  
>  ---
>  
>  The modified test primes the document's font source by declaring a
>  `font-face` rule and deferring tests until the font has been loaded. The
>  sub-tests are expressed in terms of a FontFace which is dynamically
>  generated via a `<style>` tag but which shares the same URL.
>  
>  Prior to this patch, the test assumed that the declaration of the second
>  FontFace would be reflected in a synchronously-triggered reflow (via
>  access of the `offsetWidth` property). This is not guaranteed because
>  each parse of a `<style>` element creates a new FontFace object [1] which
>  must be loaded [2] with the potentially CORS-enabled fetch method of the
>  HTML specification [3].
>  
>  Practically speaking, this caused the Firefox and Chrome browsers to
>  consistently fail the sub-tests.
>  
>  Update the test to define a unique FontFace for every subtest and to
>  explicitly wait for it to be available for rendering. Annotate the test
>  as "long" to accomodate the additional time spent waiting.
>  
>  [1] > A CSS @font-face rule automatically defines a corresponding
>      > FontFace object, which is automatically placed in the document’s
>      > font source when the rule is parsed.
>  
>      https://www.w3.org/TR/css-font-loading-3/#font-face-css-connection
>  
>  [2] > When a user-agent needs to load a font face, it must do so by
>      > calling the load() method of the corresponding FontFace object.
>  
>      https://www.w3.org/TR/css-font-loading-3/#font-face-set-css
>  
>  [3] > For font loads, user agents must use the potentially CORS-enabled
>      > fetch method defined by the [HTML5] specification for URL's
>      > defined within @font-face rules.
>  
>      https://www.w3.org/TR/css-fonts-3/#font-fetching-requirements

---

## Comment 1 by wptsync@mozilla.bugs
*2018-05-19T01:43:42Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=789fa693f388220ab2cc8c8f900736976fa3d6f6

---

## Comment 2 by wptsync@mozilla.bugs
*2018-06-13T00:27:45Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=8006d7577227e67d8d535e42ef51373c9888a0f3

---

## Comment 3 by wptsync@mozilla.bugs
*2018-06-14T16:26:17Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=5f00cc63d8cb9b64f79641b6c500c57bfb7857c4

---

## Comment 4 by wptsync@mozilla.bugs
*2018-08-20T15:09:50Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=c858d7fd81d1b69b4d835860e8c1d0ccf7b38523

---

## Comment 5 by wptsync@mozilla.bugs
*2018-08-23T13:13:49Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=3ab63756edbe55021d3e47bfa584cbf22069bb3e

---

## Comment 6 by wptsync@mozilla.bugs
*2018-08-23T13:14:08Z*

Failed to get results from try push

---

## Comment 7 by wptsync@mozilla.bugs
*2018-08-24T09:46:45Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=70446c1d12a7897297a83d35ddfe1da027676ae7

---

## Comment 8 by pulsebot@bmo.tld
*2018-08-29T12:05:26Z*

Pushed by wptsync@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/f2058e8755b3
[wpt PR 11082] - [css-fonts] Avoid race condition, a=testonly
https://hg.mozilla.org/integration/mozilla-inbound/rev/d9c00afaa47c
[wpt PR 11082] - Update wpt metadata, a=testonly

---

## Comment 9 by csabou@mozilla.com
*2018-08-29T18:09:52Z*

https://hg.mozilla.org/mozilla-central/rev/f2058e8755b3
https://hg.mozilla.org/mozilla-central/rev/d9c00afaa47c

---
