# Comments for MOZILLA-769285

## Comment 0 by josh@joshmatthews.net
*2012-06-28T15:04:19Z*

Currently the PB service stores wifi access tokens in the preferences, and clears them on the private-browsing notification. We need to support storing private ones in memory and clearing that list on last-pb-context-exited.

---

## Comment 1 by josh@joshmatthews.net
*2012-06-30T19:30:23Z*

Doug, what is the motivation behind clearing the access token on exiting PB mode? It seems like only the geolocation provider would ever see the token, and I don't really see why we would be worried about reusing a token obtained while in PB mode once PB mode is exited.

---

## Comment 2 by doug.turner@gmail.com
*2012-06-30T19:49:25Z*

We are and should be pretty aggressive about purging what settings get set in pb mode.


google are the folks that set this token.  So, the threat you could imaging is that you:

 enter pb
 go to maps.google.com
 use geo
 they set a geo provider cookie
 then you start searching for on google.com
 exit pb mode

Now if google was evil and violated their Privacy Policy, they could use the cookie set in PB mode with all of your searches.  We purge this cookie to make this threat impossible.

JUST TO BE CLEAR: this isn't happening today, and Google doesn't do this according to their ToS, and having this protection is just belts and suspenders.

---

## Comment 3 by saurabhanandiit@gmail.com
*2012-07-20T06:25:15Z*

@Ehsan,Josh Can you refer https://bugzilla.mozilla.org/show_bug.cgi?id=769283#c1. Since this is on the same pattern as that other one, I'd like to take up this too, if Chris hasn't yet started working on it.

Thanks.

---

## Comment 4 by chrislord.net@gmail.com
*2012-07-20T08:15:52Z*

(In reply to Saurabh Anand [:sawrubh] from comment #3)
> @Ehsan,Josh Can you refer
> https://bugzilla.mozilla.org/show_bug.cgi?id=769283#c1. Since this is on the
> same pattern as that other one, I'd like to take up this too, if Chris
> hasn't yet started working on it.
> 
> Thanks.

Hi Saurabh - I'm currently stuck working on some layout stuff and haven't looked at these yet. You can safely assume that if I've not commented on the bug, you can take it. Thanks!

---

## Comment 5 by josh@joshmatthews.net
*2012-09-26T03:31:00Z*

Created attachment 664773
Use separate access tokens for private and public geolocation requests.

---

## Comment 6 by josh@joshmatthews.net
*2012-09-26T03:33:54Z*

Comment on attachment 664773
Use separate access tokens for private and public geolocation requests.

>+GonkGPSGeolocationProvider::Watch(nsIGeolocationUpdate* aCallback, const bool& aPrivate)

Note to self: get rid of the cost ref before pushing.

---

## Comment 7 by doug.turner@gmail.com
*2012-09-26T03:55:55Z*

Comment on attachment 664773
Use separate access tokens for private and public geolocation requests.

Review of attachment 664773:
-----------------------------------------------------------------

::: dom/system/NetworkGeolocationProvider.js
@@ +141,5 @@
>      // check to see if we have an access token:
>      let accessToken = "";
>      try {
>        let accessTokenPrefName = "geo.wifi.access_token." + url;
> +      if (this.lastRequestPrivate)

I don't understand why you're using preferences when we are in private browsing mode.  It seems like you could just remember the access token in-memory.

::: dom/system/gonk/GonkGPSGeolocationProvider.cpp
@@ +499,5 @@
>    return NS_OK;
>  }
>  
>  NS_IMETHODIMP
> +GonkGPSGeolocationProvider::Watch(nsIGeolocationUpdate* aCallback, const bool& aPrivate)

does this idl change really translate into a |const bool& aPrivate|

::: xpcom/system/nsIGeolocationProvider.idl
@@ +53,2 @@
>     */
> +  void watch(in nsIGeolocationUpdate callback, in boolean requestPrivate);

bump the uuid.

---

## Comment 8 by josh@joshmatthews.net
*2012-09-28T21:50:33Z*

I don't believe Fennec uses the network geolocation provider. Mark, can you confirm?

---

## Comment 9 by doug.turner@gmail.com
*2012-10-10T16:41:39Z*

fennec does *not*.

---

## Comment 10 by ehsan.akhgari@gmail.com
*2012-11-23T15:48:24Z*

Josh, can you drive this bug please?  Thanks!

---

## Comment 11 by josh@joshmatthews.net
*2012-11-23T21:13:45Z*

Created attachment 684787
Use separate access tokens for private and public geolocation requests.

---

## Comment 12 by doug.turner@gmail.com
*2012-11-28T05:28:53Z*

Comment on attachment 684787
Use separate access tokens for private and public geolocation requests.

Review of attachment 684787:
-----------------------------------------------------------------

::: browser/components/privatebrowsing/src/nsPrivateBrowsingService.js
@@ +442,5 @@
>          // clear all auth tokens
>          let sdr = Cc["@mozilla.org/security/sdr;1"].
>                    getService(Ci.nsISecretDecoderRing);
>          sdr.logoutAndTeardown();
>      

extra white space

::: dom/system/NetworkGeolocationProvider.js
@@ +82,5 @@
> +  this.lastRequestPrivate = false;
> +
> +  let obsSvc = Cc["@mozilla.org/observer/service;1"]
> +                 .getService(Components.interfaces.nsIObserverService);
> +  obsSvc.addObserver(privateBrowsingObserver, "last-pb-context-exited", false);

Services.obs.addObserver ?

---

## Comment 13 by josh@joshmatthews.net
*2012-11-28T16:20:46Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/7c45205a61a0

---

## Comment 14 by josh@joshmatthews.net
*2012-11-28T16:52:24Z*

Backed out for android: https://hg.mozilla.org/integration/mozilla-inbound/rev/9659f41bda78

---

## Comment 15 by ehsan.akhgari@gmail.com
*2012-11-28T18:23:18Z*

(In reply to comment #14)
> Backed out for android:
> https://hg.mozilla.org/integration/mozilla-inbound/rev/9659f41bda78

Hmm, should you just add a requestPrivate argument to AndroidLocationProvider::Watch?

---

## Comment 16 by josh@joshmatthews.net
*2012-11-28T18:27:40Z*

Yes. I also need to update an xpcshell test.

---

## Comment 17 by josh@joshmatthews.net
*2012-12-06T18:44:44Z*

Created attachment 689290
Latest patch

---

## Comment 18 by ehsan.akhgari@gmail.com
*2012-12-07T02:44:19Z*

Created attachment 689526
Fixed patch

---

## Comment 19 by josh@joshmatthews.net
*2012-12-07T02:56:58Z*

This patch needs to remove browser/components/privatebrowsing/test/unit/test_geoClearCookie.js, since it's broken and obsolete now.

---

## Comment 20 by ehsan.akhgari@gmail.com
*2012-12-07T03:13:14Z*

Created attachment 689534
per-window PB test

---

## Comment 21 by josh@joshmatthews.net
*2012-12-07T04:01:19Z*

https://hg.mozilla.org/mozilla-central/rev/adefa1214235
https://hg.mozilla.org/mozilla-central/rev/739f20de3c1e

---

## Comment 22 by alex.lakatos.qa@gmail.com
*2012-12-19T16:04:00Z*

(In reply to Josh Matthews [:jdm] from comment #19)
> This patch needs to remove
> browser/components/privatebrowsing/test/unit/test_geoClearCookie.js, since
> it's broken and obsolete now.
We've got a similar test under Mozmill automation:
http://hg.mozilla.org/qa/mozmill-tests/file/default/tests/functional/testPrivateBrowsing/testGeolocation.js
Does that mean ours is obsolete as well and should be removed?

---

## Comment 23 by josh@joshmatthews.net
*2012-12-19T16:27:28Z*

Yes. There is no way for external tests to access the token from private geolocation requests.

---

## Comment 24 by hskupin@gmail.com
*2012-12-19T17:08:12Z*

What do you mean with 'external tests'? Don't we expose it to any public interface?

---

## Comment 25 by josh@joshmatthews.net
*2012-12-19T17:12:09Z*

No. It's a variable internal to a JS file that implements an XPCOM component.

---
