# Comments for MOZILLA-1644252

## Comment 0 by chutten@mozilla.com
*2020-06-08T20:40:19Z*

As :froydnj mentioned today on Slack, [`SendBatch`](https://searchfox.org/mozilla-central/rev/35b97af64a55d1d30caa4d6e9fabc1a7fbabc509/toolkit/components/telemetry/geckoview/streaming/GeckoViewStreamingTelemetry.cpp#167) could deadlock if something inside it decided to accumulate.

Most of it is framework level stuff like `nsTArray`'s `SwapElements` but it isn't unreasonable that `NS_DispatchToMainThread` might one day decide to accumulate something and stream it over the GV Streaming bridge for Fenix reporting.

At this point I don't think there's much we'll want to do in code to prevent it (there are multiple barriers to adding measurements that would cause the deadlocks, and Project FOG will provide a better way to get metrics from Gecko out via Fenix's Glean in the medium term) but let's at least document the possibility.

---

## Comment 1 by chutten@mozilla.com
*2020-07-07T14:36:17Z*

Created attachment 9161888
Bug 1644252 - Make note of deadlock potential in gv streaming telemetry r?janerik!

---

## Comment 2 by pulsebot@bmo.tld
*2020-07-07T16:17:24Z*

Pushed by chutten@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a5ee74afa9be
Make note of deadlock potential in gv streaming telemetry r=janerik

---

## Comment 3 by abutkovits@mozilla.com
*2020-07-07T21:37:32Z*

https://hg.mozilla.org/mozilla-central/rev/a5ee74afa9be

---
