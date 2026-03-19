# Comments for MOZILLA-1173939

## Comment 0 by mak@mozilla.com
*2015-06-11T20:08:05Z*

Deselect all checkboxes from Options/privacy/Location Bar, then select one, all checkboxes are enabled.
This is due to race condition between the handler in privacy.js and the one in UnifiedComplete.js (and nsPlacesAutocomplete.js).
At this point it would be better to move all the handling to toolkit.

Keeping this since I started investigating it, but not a priority atm, the user can easily fix the checkboxes if this should ever happen.

---

## Comment 1 by mak@mozilla.com
*2015-06-11T20:08:46Z*

note: browser_privacypane_5.js is passing for luck, it's not testing deep enough and indeed missed this.

---

## Comment 2 by mak@mozilla.com
*2015-06-25T05:36:41Z*

*** Bug 1177316 has been marked as a duplicate of this bug. ***

---

## Comment 3 by adw@mozilla.com
*2015-07-06T18:07:41Z*

*** Bug 1180474 has been marked as a duplicate of this bug. ***

---

## Comment 4 by mak@mozilla.com
*2015-07-09T21:36:52Z*

Created attachment 8631825
wip

this works, but has still one issue, flipping enabled to true in about:config seems to race with the browser.urlbar.suggest change handler yet.
it also needs some cleanup and an xpcshell-test.

---

## Comment 5 by mak@mozilla.com
*2015-07-15T07:19:19Z*

Created attachment 8633941
patch v1

This moves most of the logic to the search component, the only requirement left is that the search component is initialized when the given pref pane is open (so we'll likely have to add init code to the search pane in bug 1181173).

As a side note, current Firefox (through tabbrowser.xml) initializes both autocomplete components, new and old, to allow properly registering/unregistering open pages and allow to switch between the components on the fly. So I added some code to avoid handling pref changes twice. We'll be able to simplify some code once unified hits release and we can deprecate the old component.

---

## Comment 6 by adw@mozilla.com
*2015-07-15T22:19:37Z*

Comment on attachment 8633941
patch v1

Review of attachment 8633941:
-----------------------------------------------------------------

::: toolkit/components/places/nsPlacesAutoComplete.js
@@ +832,2 @@
>  
> +    // Make sure to initialize the properties when first called with init = true.

This comment doesn't make sense anymore.

---

## Comment 7 by pulsebot@bmo.tld
*2015-07-16T11:39:38Z*

https://hg.mozilla.org/integration/fx-team/rev/bee4bb9284f3

---

## Comment 8 by ttaubert@mozilla.com
*2015-07-17T08:19:47Z*

https://hg.mozilla.org/mozilla-central/rev/bee4bb9284f3

---

## Comment 9 by phorea@mozilla.com
*2015-08-19T14:19:18Z*

Verified as fixed using Dev Edition 42.0a2 2015-08-18 under win 7 64-bit and Mac OS X 10.9.5.

---
