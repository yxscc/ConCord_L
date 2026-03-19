# Comments for MOZILLA-1309614

## Comment 0 by gijskruitbosch+bugs@gmail.com
*2016-10-12T16:14:00Z*

In the beta 50 experiment, a lot of users passively disabled the "undo" functionality for automatic migration by creating/modifying bookmarks. The number of users that hit this case was much higher than expected.

After investigating some of the code at issue, Marco and I somewhat suspect that at least some of these users are hitting a case where the initial creation of some default bookmark structures triggers our observer so we "prematurely" disable automatic migration. We should fix the startup sequence and/or the observers so that this doesn't happen.

---

## Comment 1 by gijskruitbosch+bugs@gmail.com
*2016-10-13T16:12:53Z*

Created attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

Review commit: https://reviewboard.mozilla.org/r/85602/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/85602/

---

## Comment 2 by mak@mozilla.com
*2016-10-17T15:27:54Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

https://reviewboard.mozilla.org/r/85602/#review85104

::: browser/components/migration/MigrationUtils.jsm:343
(Diff revision 1)
> +        Services.obs.removeObserver(onPlacesInited, TOPIC_PLACES_DEFAULTS_FINISHED);
> +        doMigrate();
> +      };
> -        let onImportComplete = function() {
> +      let onImportComplete = function() {
> +        Services.obs.addObserver(onPlacesInited, TOPIC_PLACES_DEFAULTS_FINISHED, false);
> -          browserGlue.observe(null, TOPIC_DID_IMPORT_BOOKMARKS, "");
> +        browserGlue.observe(null, TOPIC_DID_IMPORT_BOOKMARKS, "");

I'm not sure I understand..

We send initial-migration-will-import-default-bookmarks so nsBrowserglue does NOT invoke _initPlaces.

Then we wait for places-browser-init-complete... but this is fired by _initPlaces once it's done.

when we get (never?) places-browser-init-complete we send initial-migration-did-import-default-bookmarks that calls _initPlaces...

Something's wrong or am I misreading this?
From what I see looks like now we always skip initing Places if there is a migration...

::: browser/components/nsBrowserGlue.js:1610
(Diff revision 1)
> +        try {
> -        yield this._distributionCustomizer.applyBookmarks();
> +          yield this._distributionCustomizer.applyBookmarks();
> -        yield this.ensurePlacesDefaultQueriesInitialized();
> +          yield this.ensurePlacesDefaultQueriesInitialized();
> +        } catch (e) {
> +          Cu.reportError(e);
> +        }

I agree this is not critical, but could you please explain why we need to try/catch it now?
If it's to be sure we always notify finishing, you coud probably do that using the fact we are in a task, so you could 

Task.spawn(...).catch(ex => ...).then(notify)

It actually seems to make sense.

---

## Comment 3 by gijskruitbosch+bugs@gmail.com
*2016-10-17T15:47:00Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

https://reviewboard.mozilla.org/r/85602/#review85118

::: browser/components/migration/MigrationUtils.jsm:343
(Diff revision 1)
> +        Services.obs.removeObserver(onPlacesInited, TOPIC_PLACES_DEFAULTS_FINISHED);
> +        doMigrate();
> +      };
> -        let onImportComplete = function() {
> +      let onImportComplete = function() {
> +        Services.obs.addObserver(onPlacesInited, TOPIC_PLACES_DEFAULTS_FINISHED, false);
> -          browserGlue.observe(null, TOPIC_DID_IMPORT_BOOKMARKS, "");
> +        browserGlue.observe(null, TOPIC_DID_IMPORT_BOOKMARKS, "");

We send `initial-migration-will-import-default-bookmarks` here, then we call `importFromURL` to get default bookmarks, then we send `initial-migration-did-import-default-bookmarks` (so TOPIC_DID vs TOPIC_WILL import bookmarks) which triggers `_initPlaces` in nsBrowserGlue, so we wait for that to have finished, and then we continue with the migration.

Would comments help? Or renaming the topic constants, or reorganizing the code somehow, maybe using Task w/ yields instead of the callback-y code?

::: browser/components/nsBrowserGlue.js:1610
(Diff revision 1)
> +        try {
> -        yield this._distributionCustomizer.applyBookmarks();
> +          yield this._distributionCustomizer.applyBookmarks();
> -        yield this.ensurePlacesDefaultQueriesInitialized();
> +          yield this.ensurePlacesDefaultQueriesInitialized();
> +        } catch (e) {
> +          Cu.reportError(e);
> +        }

It's in a try catch a little further down (in the else block) when we run the same code, so I thought we should be consistent.

A .catch would also work. The difference would be how much of the remaining code would still run. I'll "and and" and do both, I guess. Leaving the issue open for now.

---

## Comment 4 by mak@mozilla.com
*2016-10-17T15:52:19Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

https://reviewboard.mozilla.org/r/85602/#review85118

> We send `initial-migration-will-import-default-bookmarks` here, then we call `importFromURL` to get default bookmarks, then we send `initial-migration-did-import-default-bookmarks` (so TOPIC_DID vs TOPIC_WILL import bookmarks) which triggers `_initPlaces` in nsBrowserGlue, so we wait for that to have finished, and then we continue with the migration.
> 
> Would comments help? Or renaming the topic constants, or reorganizing the code somehow, maybe using Task w/ yields instead of the callback-y code?

ah sorry, I missed that onImportComplete is invoked by importFromURL... maybe using a task would help clarifying the order?

---

## Comment 5 by gijskruitbosch+bugs@gmail.com
*2016-10-18T10:46:31Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/85602/diff/1-2/

---

## Comment 6 by mak@mozilla.com
*2016-10-18T16:18:57Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

https://reviewboard.mozilla.org/r/85602/#review85612

::: browser/components/nsBrowserGlue.js:1696
(Diff revision 2)
>            }
>          }
>          this._idleService.addIdleObserver(this, this._bookmarksBackupIdleTime);
>        }
>  
>        Services.obs.notifyObservers(null, "places-browser-init-complete", "");

I still think sending this notification should be moved to a .then after the .catch, so we are sure it's always fired, since stuff begins to depend on it to proceed.

---

## Comment 7 by gijskruitbosch+bugs@gmail.com
*2016-10-18T19:42:30Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/85602/diff/2-3/

---

## Comment 8 by gijskruitbosch+bugs@gmail.com
*2016-10-18T19:42:34Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

https://reviewboard.mozilla.org/r/85602/#review85612

> I still think sending this notification should be moved to a .then after the .catch, so we are sure it's always fired, since stuff begins to depend on it to proceed.

Good idea, done!

---

## Comment 9 by pulsebot@bmo.tld
*2016-10-18T19:44:30Z*

Pushed by gijskruitbosch@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/fe3994d56a50
finish initializing places before we import stuff, r=mak

---

## Comment 10 by philringnalda@gmail.com
*2016-10-19T02:34:45Z*

https://hg.mozilla.org/mozilla-central/rev/fe3994d56a50

---

## Comment 11 by gijskruitbosch+bugs@gmail.com
*2016-10-19T08:30:55Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

Approval Request Comment
[Feature/regressing bug #]: n/a
[User impact if declined]: places initialization in a new profile will race with automigration. This could cause its own problems, but the main concern is that it will sometimes lead to the "undo" functionality of automigration to be disabled prematurely. We would like to avoid that in order to get more data about why/when/how often users don't want the data we automatically migrated from other browsers.
[Describe test coverage new/current, TreeHerder]: this is on the startup codepath. Unfortunately there isn't a whole lot of testing of the case where we do migrate data, but we will definitely be automatically testing the other (more common case) extensively.
[Risks and why]: low-ish - the change is relatively straightforward, and fixes indeterminacy which is usually a source of bugs. Aurora is getting on a bit, but we'll still have the full beta cycle and some weeks on aurora to shake out issues with this patch. Note especially also that the beta cycle for 51 will be particularly long, lasting over 2 months.
[String/UUID change made/needed]: nope.

---

## Comment 12 by gijskruitbosch+bugs@gmail.com
*2016-10-19T08:35:17Z*

(In reply to :Gijs Kruitbosch from comment #11)
> Comment on attachment 8800731
> Bug 1309614 - finish initializing places before we import stuff,
> 
> Approval Request Comment
> [Feature/regressing bug #]: n/a

Oops. So this is related to the automatic migration feature which we'd like to test again in beta 51 (we already did some testing on beta 50). We likely won't ship with 51, but because of the nature of startup migration (it only happens when you've got a fresh Firefox install with no previous Firefox data on your machine) testing only on nightly/aurora won't give us the data we need to make decisions about release.

---

## Comment 13 by gchang@mozilla.com
*2016-10-20T08:30:25Z*

Comment on attachment 8800731
Bug 1309614 - finish initializing places before we import stuff,

Fix a startup issue related to automigration. Take it in 51 aurora.

Hi Florin,
Can this verification be added in tests of bug 1279240?

---

## Comment 14 by cbook@mozilla.com
*2016-10-20T13:55:11Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/87189846bebf

---

## Comment 15 by alexandru.simonca@softvision.ro
*2016-10-27T14:25:40Z*

Hi Gijs,
Could you please detail how the auto migration feature works? 
I have tried to reproduce this issue on a Windows 10 x64 machine with Firefox Nightly 52.0a1 (id: 20161026030210). I only get the "auto-import from the default browser" screen and if I "skip" this step (by hitting "cancel" or closing the window, I suppose) the browser is opened and nothing else happens. Please note that I have Chrome as my default web browser set in Windows default programs.
How do I trigger the auto-migration process?

---

## Comment 16 by gijskruitbosch+bugs@gmail.com
*2016-10-28T10:33:58Z*

(In reply to Alexandru Simonca, QA (:asimonca) from comment #15)
> Hi Gijs,
> Could you please detail how the auto migration feature works? 
> I have tried to reproduce this issue on a Windows 10 x64 machine with
> Firefox Nightly 52.0a1 (id: 20161026030210). I only get the "auto-import
> from the default browser" screen

Where does it say "auto"? This is the normal import wizard, I think.

> and if I "skip" this step (by hitting
> "cancel" or closing the window, I suppose) the browser is opened and nothing
> else happens. Please note that I have Chrome as my default web browser set
> in Windows default programs.
> How do I trigger the auto-migration process?

You would need a build with the pref set.

Here's some for Aurora:

https://treeherder.mozilla.org/#/jobs?repo=try&revision=f7cf32229912e61dc6706c6f206619716552d248

Nightly:

https://treeherder.mozilla.org/#/jobs?repo=try&revision=a404f40259478c45d642da3deaf926e5725a47a7

---

## Comment 17 by alexandru.simonca@softvision.ro
*2016-10-28T13:34:10Z*


(In reply to :Gijs Kruitbosch from comment #16)

> Where does it say "auto"? This is the normal import wizard, I think.

"In the beta 50 experiment, a lot of users passively disabled the "undo" functionality for automatic migration by creating/modifying bookmarks."

I can trigger the "normal import wizard" by deleting all profiles on the machine, but if I hit "Cancel" in that screen the browser opens and nothing else happens and if I do import data from other browsers the data is imported with no issues and, again nothing else happens. 
 
I am trying to trigger that message that prompts the user to "Keep" or "Don't Keep" the auto-imported data from other browsers so I can modify a bookmark and see if I can still "undo" the import or not. 

https://bug1248077.bmoattachments.org/attachment.cgi?id=8746784

---

## Comment 18 by gijskruitbosch+bugs@gmail.com
*2016-10-28T13:44:20Z*

(In reply to Alexandru Simonca, QA (:asimonca) from comment #17)
> (In reply to :Gijs Kruitbosch from comment #16)
> 
> > Where does it say "auto"? This is the normal import wizard, I think.
> 
> "In the beta 50 experiment, a lot of users passively disabled the "undo"
> functionality for automatic migration by creating/modifying bookmarks."
> 
> I can trigger the "normal import wizard" by deleting all profiles on the
> machine, but if I hit "Cancel" in that screen the browser opens and nothing
> else happens and if I do import data from other browsers the data is
> imported with no issues and, again nothing else happens. 

Right, we only offer undo if we imported *automatically*. In that case you would not see the wizard.

If you're trying to see issues with beta builds, you will need to use older beta builds - the automigration code was preffed off again already.

> I am trying to trigger that message that prompts the user to "Keep" or
> "Don't Keep" the auto-imported data from other browsers so I can modify a
> bookmark and see if I can still "undo" the import or not. 

So as noted, you would need a special build, and you would need to make sure Firefox is not the default browser when you run the initial build, so we automatically (without the wizard) import data from another browser (so you would also need to make sure that the default browser had some measure of data available on it).

But what you're describing isn't what this bug is about. It's expected that if you modify a bookmark, we disable the undo functionality. What we're trying to address is that this case seemed to be triggered by so many people, that we suspected this wasn't a manual bookmarks change those users were making, but somehow the "oh, a bookmark changed" observers were triggered without user interaction, by changes the rest of Firefox was making (automatically).

I don't know how easy it is to reproduce and verify this manually, tbh, and I'm not sure if trying to do so would be productive - unless you can reproduce problems with e.g. Firefox 50b5 where we don't offer you the undo option after we import things automatically, and telemetry indicates this is because you modified a bookmark (but you didn't do any such thing).

---

## Comment 19 by alexandru.simonca@softvision.ro
*2016-10-31T15:48:23Z*

Marking this issue with qe-verify - based on Comment #18

---
