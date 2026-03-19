# Comments for MOZILLA-1654377

## Comment 0 by standard8@mozilla.com
*2020-07-21T20:13:49Z*

When I rewrote maybeReloadEngines in bug 1610293, one thing I changed was to additionally remove app-provided engines.

This went via the add-on manager to uninstall the WebExtension, and then remove the engine.

In bug 1653976, Thunderbird has shown there's an intermittent failure on test_reload_engines.js.

After debugging, the cause is seen to be that the `engine-removed` notification does not happen until after `engines-reloaded` is completed. This is an issue because as a result we might be incorrectly setting `useDBForOrder` when we don't want to.

We were slightly uncomfortable with this set-up when the patch landed but it seemed to work fine. I now think we should remove the engine from the search service, then remove it from the add-on manager and not assert if it is app-provided and missing from the list.

---

## Comment 1 by standard8@mozilla.com
*2020-07-21T21:17:37Z*

Created attachment 9165219
Bug 1654377 - In maybeReloadEngines remove search engines from the list before uninstalling the WebExtension. r?daleharvey!


This avoids calling into removeEngine, and ensure we don't get potential issues with race conditions that might cause useDBForOrder to be set when we don't want it to be.

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2020-07-22T12:18:32Z*

Set release status flags based on info from the regressing bug 1610293

---

## Comment 3 by pulsebot@bmo.tld
*2020-07-23T11:42:16Z*

Pushed by mbanner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/9162a11a7128
In maybeReloadEngines remove search engines from the list before uninstalling the WebExtension. r=daleharvey

---

## Comment 4 by btara@mozilla.com
*2020-07-23T16:23:57Z*

https://hg.mozilla.org/mozilla-central/rev/9162a11a7128

---
