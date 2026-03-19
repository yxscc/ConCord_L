# Comments for MOZILLA-1656329

## Comment 0 by jkratzer@mozilla.com
*2020-07-30T18:56:14Z*

Created attachment 9167113
log_ffp_asan_7649.log.8002.txt

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 20200730-0e4bc84faa30.

For detailed crash information, see attachment.
General information about TSan reports
Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.
Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.
False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf
Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by twsmith@mozilla.com
*2021-01-06T18:08:55Z*

Created attachment 9195707
testcase.html

---

## Comment 2 by a.beingessner@gmail.com
*2021-01-14T01:42:46Z*

The backtrace is really old so I'm not totally sure what value tsan is complaining about, but mBuiltSynthetics seems like a reasonable candidate. Really none of this seems to be aware of multithreading, so it seems like a problem that the main thread and some other thread are concurrently accessing it? (There's some allusion to multithreaded safety via multiple file descriptors, but I'm not sure that's relevant).

Permalinks to likely problematic lines:

[nsZipArchive::BuildSynthetics](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/modules/libjar/nsZipArchive.cpp#758)

vs

[nsZipArchive::GetItem](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/modules/libjar/nsZipArchive.cpp#476)

---

## Comment 3 by twsmith@mozilla.com
*2021-01-14T02:31:04Z*

Created attachment 9196996
20210111-7643eaee62a3-log.txt

Here is a much newer log.

---

## Comment 4 by jstutte@mozilla.com
*2021-01-14T07:28:09Z*

Guessing from 

```
    #0 nsZipArchive::BuildSynthetics() src/modules/libjar/nsZipArchive.cpp:810:22 (libxul.so+0x1a4b70c)
    #1 nsZipArchive::FindInit(char const*, nsZipFind**) src/modules/libjar/nsZipArchive.cpp:562:17 (libxul.so+0x1a3a6c1)
    #2 nsHyphenationManager::LoadPatternListFromOmnijar(mozilla::Omnijar::Type) src/intl/hyphenation/glue/nsHyphenationManager.cpp:237:8 (libxul.so+0xc354de)
    #3 ...
```

and

```
    #0 nsZipArchive::GetItem(char const*) src/modules/libjar/nsZipArchive.cpp (libxul.so+0x1a39d09)
    #1 nsJAR::GetInputStreamWithSpec(nsTSubstring<char> const&, nsTSubstring<char> const&, nsIInputStream**) src/modules/libjar/nsJAR.cpp:269:18 (libxul.so+0x1a3a8bb)
    #2 
```

and code reading that we are accessing the same zip file, but on the main thread without going through `nsJar` (which seems to add a [protection for multithread usage](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/modules/libjar/nsJAR.h#81) that nsZipArchive on its own does not have).

---

## Comment 5 by jstutte@mozilla.com
*2021-01-14T11:40:43Z*

Might this have some relation to bug 1667192 ?

---

## Comment 6 by jfkthame@gmail.com
*2021-01-14T12:32:23Z*

It looks to me like it would have been a pre-existing issue; bug 1667192 touched code around there, but we were already reading from the omnijar archive prior to that.

Presumably the code in nsHyphenationManager should be migrated from using nsZipArchive to nsJar? (I haven't looked at that API to see quite what it involves...)

---

## Comment 7 by bugmon@mozilla.com
*2021-02-25T03:12:10Z*

Bugmon Analysis:
Verified bug as reproducible on mozilla-central 20210224215151-69be3221f49a.
Failed to bisect testcase (Unable to launch the start build!):
> Start: 7a5cb26a2d518e9cfaf512ba9a06239b573d7f0e (20200227033937)
> End: 0e4bc84faa30e541656e8cd836965512244bd0b0 (20200730093956)
> BuildFlags: BuildFlags(asan=False, tsan=True, debug=False, fuzzing=False, coverage=False, valgrind=False)

---

## Comment 8 by kershaw@mozilla.com
*2021-03-25T15:53:46Z*

I think the correct way to move forward is to make `nsZipArchive` thread-safe. Migrating to use `nsJAR` is not able to fix the problem here, since `nsJAR::mLock` is not used to protect the data members in `nsZipArchive`.
If I am not mistaken, the only place where `nsZipArchive` is touched off main thread is triggered from [here](https://searchfox.org/mozilla-central/rev/6c9ff2820d3aae683ec87c53c79e5108d54f3f76/modules/libjar/nsJARChannel.cpp#339). I think adding a lock at the places below should be enough.
 - `nsZipArchive::GetItem`
 - `nsZipArchive::FindInit`

---

## Comment 9 by kershaw@mozilla.com
*2021-03-25T22:18:07Z*

Created attachment 9211646
Bug 1656329 - Add a mutex to protect nsZipArchive::mFiles and nsZipArchive::mBuiltSynthetics

---

## Comment 10 by pulsebot@bmo.tld
*2021-03-30T08:51:18Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a4a92b2cdf67
Add a mutex to protect nsZipArchive::mFiles and nsZipArchive::mBuiltSynthetics r=valentin

---

## Comment 11 by btara@mozilla.com
*2021-03-30T16:05:35Z*

https://hg.mozilla.org/mozilla-central/rev/a4a92b2cdf67

---

## Comment 12 by release-mgmt-account-bot@mozilla.tld
*2022-06-10T14:57:39Z*

:kershaw, since this bug contains a bisection range, could you fill (if possible) the regressed_by field?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#fuzzing_bisection_without_regressed_by.py).

---

## Comment 13 by mcastelluccio@mozilla.com
*2022-06-10T22:35:17Z*

Sorry, wrong needinfo because of a bug in the bot.

---
