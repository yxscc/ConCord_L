# Comments for MOZILLA-1672230

## Comment 0 by choller@mozilla.com
*2020-10-20T17:01:23Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try revision 4bd7957a1d421d80ea563573834d25a5c50e0bc7.

For detailed crash information, see attachment.

This is a race on `script->mScript`, we are casting this to bool while it is being traced by the GC. What seems a little weird (to me at least) is that the outcome of this bool check determines if we free `script` afterwards. Marking s-s because I don't know if this is a potential double-free situation of some sort, or just a potential memory leak.

### General information about TSan reports

#### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

#### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

#### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

#### Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in `mozglue/build/TsanOptions.cpp`. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by choller@mozilla.com
*2020-10-20T17:01:26Z*

Created attachment 9182676
Detailed Crash Information

---

## Comment 2 by kmaglione+bmo@mozilla.com
*2020-10-20T19:09:42Z*

I'm pretty sure there's another bug for this. We've definitely discussed it before.

In short, this shouldn't be a problem in practice. The only way this should be able to change behavior in practice is if the script is non-null, and we read `mScript` in the middle of a modification, where only some bytes have been updated, and the mix of bytes we read before and after modification wind up being all 0s where the full set before and after would not be. Which I don't think should actually be possible, because both threads are operating on machine words, which should be update atomically. And the only side-effect would be that we wouldn't free the bytecode that we'd generated for a script in the current session. Which generally doesn't happen, since most sessions already have cached bytecode generated from the last session, which stays mmapped for the entire session regardless of what happens here.

The way to avoid this would be to add a new atomic bool that we set when we decode the script, but the last time we discussed it, it didn't seem worth it.

---

## Comment 3 by continuation@gmail.com
*2020-10-20T19:31:52Z*

Maybe bug 1640445?

---

## Comment 4 by kmaglione+bmo@mozilla.com
*2020-10-20T19:34:21Z*

(In reply to Andrew McCreight [:mccr8] from comment #3)
> Maybe bug 1640445?

Yeah, I think that was it.

---

## Comment 5 by choller@mozilla.com
*2020-10-20T21:03:20Z*

(In reply to Kris Maglione [:kmag] from comment #2)
> I'm pretty sure there's another bug for this. We've definitely discussed it before.
> 
> In short, this shouldn't be a problem in practice. The only way this should be able to change behavior in practice is if the script is non-null, and we read `mScript` in the middle of a modification, where only some bytes have been updated, and the mix of bytes we read before and after modification wind up being all 0s where the full set before and after would not be. Which I don't think should actually be possible, because both threads are operating on machine words, which should be update atomically.

Fwiw, the writing thread is theoretically allowed to write anything to `mScript` here before performing the write (utilize `mScript` as scratch space). The compiler is allowed to make these optimizations and does it in certain cases. Racing on `mScript` is undefined behavior and even if it does not have side-effects right now (which we would have to check for every platform and compiler we use), it is not future-proof code.

Furthermore, if we suppress this, we might miss other data races in `ScriptPreloader` as we would have to suppress both method names involved in the race here. We have had many serious issues related to data races already, some of them initially looked benign as well.

Please let me know if this can be fixed with a reasonable amount of effort. If it is too much of a problem, let me know and we can add a permanent suppression.

---

## Comment 6 by choller@mozilla.com
*2020-10-21T10:26:35Z*

Created attachment 9182891
Bug 1672230 - Add temporary suppression. r?gankro



Depends on D94288

---

## Comment 7 by choller@mozilla.com
*2020-10-21T10:28:38Z*

(I'm adding this temporary suppression because we need it to bring up more mochitests as Tier1)

---

## Comment 8 by continuation@gmail.com
*2020-10-21T18:07:52Z*

I have a patch that I think will fix this race, if you want to wait a day or two. If you are trying to turn on TSan immediately I can revert your suppression.

---

## Comment 9 by choller@mozilla.com
*2020-10-21T18:10:31Z*

(In reply to Andrew McCreight [:mccr8] from comment #8)
> I have a patch that I think will fix this race, if you want to wait a day or two. If you are trying to turn on TSan immediately I can revert your suppression.

Thanks Andrew! The patches for enabling Mochitest Media are already on autoland so we need to keep the suppression for now, but we can just revert it once you landed the fix.

---

## Comment 10 by continuation@gmail.com
*2020-10-21T18:29:42Z*

We can leave this for the suppression I guess. It looks like the hg link didn't make it in here, but hopefully that will get added when the merge happens.

---

## Comment 11 by pulsebot@bmo.tld
*2020-10-21T21:31:20Z*

Pushed by dluca@mozilla.com:
https://hg.mozilla.org/mozilla-central/rev/1d6de431aaaa
Add temporary suppression. r=Gankro

---

## Comment 12 by dluca@mozilla.com
*2020-10-21T21:33:08Z*

https://hg.mozilla.org/mozilla-central/rev/1d6de431aaaa

---

## Comment 13 by release-mgmt-account-bot@mozilla.tld
*2020-10-29T12:00:52Z*

The patch landed in nightly and beta is affected.
:decoder, is this bug important enough to require an uplift?
If not please set `status_beta` to `wontfix`.


For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---
