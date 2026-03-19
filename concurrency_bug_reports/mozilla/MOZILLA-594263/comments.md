# Comments for MOZILLA-594263

## Comment 0 by philringnalda@gmail.com
*2010-09-08T05:24:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1283876215.1283879404.31256.gz
Linux x86-64 mozilla-central leak test build on 2010/09/07 09:16:55
s: moz2-linux64-slave02

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1283906557.1283916650.12286.gz
Linux x86-64 mozilla-central leak test build on 2010/09/07 17:42:37
s: moz2-linux64-slave05

Running Deadlock detector correctness tests...
WARNING: NS_ENSURE_TRUE(zipFile) failed: file /builds/slave/mozilla-central-linux64-debug/build/modules/libjar/nsJAR.cpp, line 165
(timed out!)
(missed token '###!!! ERROR: Potential deadlock detected' in output)
----------------------------------

WARNING: NS_ENSURE_TRUE(zipFile) failed: file /builds/slave/mozilla-central-linux64-debug/build/modules/libjar/nsJAR.cpp, line 165

----------------------------------

NEXT ERROR TEST-UNEXPECTED-FAIL | deadlock not detected

---

## Comment 1 by philringnalda@gmail.com
*2010-09-08T05:29:54Z*

The output from that part of a successful run, which I was going to look at before I blamed it on mwu, is

Running Deadlock detector correctness tests...
WARNING: NS_ENSURE_TRUE(zipFile) failed: file /builds/slave/mozilla-central-linux64-debug/build/modules/libjar/nsJAR.cpp, line 165

but I don't know what it means that there's one on success and two on failure.

---

## Comment 2 by philringnalda@gmail.com
*2010-09-09T02:24:14Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1283987873.1283997014.16045.gz

---

## Comment 3 by philringnalda@gmail.com
*2010-09-09T02:28:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1283991206.1283998671.24971.gz

---

## Comment 4 by philringnalda@gmail.com
*2010-09-09T05:00:51Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1283997273.1284007037.1292.gz

---

## Comment 5 by mak@mozilla.com
*2010-09-09T12:06:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284029216.1284031797.23626.gz

---

## Comment 6 by ehsan.akhgari@gmail.com
*2010-09-09T21:59:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284060404.1284068217.4713.gz

---

## Comment 7 by philringnalda@gmail.com
*2010-09-10T00:19:15Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1284068710.1284076887.12684.gz

---

## Comment 8 by philringnalda@gmail.com
*2010-09-10T19:41:15Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284144195.1284147094.29678.gz

---

## Comment 9 by ehsan.akhgari@gmail.com
*2010-09-12T15:58:59Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284286527.1284292154.8537.gz

---

## Comment 10 by philringnalda@gmail.com
*2010-09-15T21:22:07Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284581345.1284585035.6153.gz

---

## Comment 11 by philringnalda@gmail.com
*2010-09-16T02:16:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284594347.1284602669.3699.gz

---

## Comment 12 by philringnalda@gmail.com
*2010-09-16T04:06:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284597229.1284605091.15383.gz

---

## Comment 13 by philringnalda@gmail.com
*2010-09-16T14:33:33Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284626584.1284634452.5033.gz

---

## Comment 14 by philringnalda@gmail.com
*2010-09-17T06:09:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1284665256.1284669075.24434.gz

---

## Comment 15 by mak@mozilla.com
*2010-09-17T12:39:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284720776.1284723846.27601.gz

---

## Comment 16 by adw@mozilla.com
*2010-09-19T04:41:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284865976.1284871006.5278.gz

---

## Comment 17 by dholbert@mozilla.com
*2010-10-07T20:54:55Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1286480451.1286483574.13356.gz

---

## Comment 18 by mak@mozilla.com
*2010-10-08T12:23:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1286533556.1286538236.19112.gz

---

## Comment 19 by dholbert@mozilla.com
*2010-10-11T20:18:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1286826476.1286828021.11477.gz

---

## Comment 20 by philringnalda@gmail.com
*2010-10-13T17:04:55Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1286987156.1286989258.12967.gz

---

## Comment 21 by ehsan.akhgari@gmail.com
*2010-10-18T21:31:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287430408.1287436743.14058.gz

---

## Comment 22 by gavin.sharp@gmail.com
*2010-10-19T04:57:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1287449579.1287456006.6976.gz&fulltext=1#err0

---

## Comment 23 by mak@mozilla.com
*2010-10-19T09:14:14Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287476755.1287478975.15559.gz

---

## Comment 24 by brian@birchill.co.jp
*2010-10-20T01:21:51Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287532861.1287536981.23791.gz

---

## Comment 25 by philringnalda@gmail.com
*2010-10-20T23:39:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287613536.1287617108.28758.gz

---

## Comment 26 by standard8@mozilla.com
*2010-10-21T10:54:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287649253.1287652642.2444.gz

---

## Comment 27 by ehsan.akhgari@gmail.com
*2010-10-22T01:44:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287709433.1287711609.18811.gz

---

## Comment 28 by dholbert@mozilla.com
*2010-10-23T00:48:24Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287793125.1287794181.12702.gz

---

## Comment 29 by tnikkel@gmail.com
*2010-10-25T09:38:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1287993834.1287994736.27735.gz

---

## Comment 30 by ehsan.akhgari@gmail.com
*2010-10-25T23:05:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1288045729.1288047461.24365.gz

---

## Comment 31 by philringnalda@gmail.com
*2010-10-27T03:21:24Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1288143607.1288149025.14676.gz

---

## Comment 32 by josh@joshmatthews.net
*2010-10-28T21:39:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1288299221.1288301376.3554.gz

---

## Comment 33 by ted@mielczarek.org
*2010-11-02T11:49:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1288694243.1288698250.8643.gz

---

## Comment 34 by philringnalda@gmail.com
*2010-11-04T02:38:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1288834883.1288837862.21027.gz

---

## Comment 35 by philringnalda@gmail.com
*2010-11-05T18:16:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1288915524.1288923156.13840.gz

---

## Comment 36 by philringnalda@gmail.com
*2010-11-06T22:26:17Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289075467.1289080354.23496.gz

---

## Comment 37 by philringnalda@gmail.com
*2010-11-06T22:43:43Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289081303.1289083146.3687.gz

---

## Comment 38 by smontagu@smontagu.org
*2010-11-07T11:31:13Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289124028.1289126432.5245.gz

---

## Comment 39 by josh@joshmatthews.net
*2010-11-08T20:06:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289242884.1289246364.3494.gz

---

## Comment 40 by philringnalda@gmail.com
*2010-11-08T22:25:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1289246584.1289254721.13259.gz

---

## Comment 41 by sdwilsh@forerunnerdesigns.com
*2010-11-09T17:33:28Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Places/1289254933.1289263226.24426.gz&fulltext=1#err0

---

## Comment 42 by philringnalda@gmail.com
*2010-11-09T22:46:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289337504.1289342526.1548.gz

---

## Comment 43 by dbaron@dbaron.org
*2010-11-10T18:16:29Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289410958.1289412391.15785.gz
Linux x86-64 mozilla-central leak test build

---

## Comment 44 by philringnalda@gmail.com
*2010-11-11T00:25:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1289427327.1289434018.24703.gz

---

## Comment 45 by philringnalda@gmail.com
*2010-11-11T01:07:35Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1289430821.1289437252.7825.gz

---

## Comment 46 by philringnalda@gmail.com
*2010-11-11T06:38:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1289451221.1289457110.7040.gz

---

## Comment 47 by philringnalda@gmail.com
*2010-11-11T21:02:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1289503414.1289508544.18460.gz

---

## Comment 48 by philringnalda@gmail.com
*2010-11-12T04:48:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1289530472.1289536404.17201.gz

---

## Comment 49 by philringnalda@gmail.com
*2010-11-18T22:12:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1290108486.1290116202.17584.gz

---

## Comment 50 by dholbert@mozilla.com
*2010-11-19T19:03:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1290190721.1290193187.29192.gz

---

## Comment 51 by philringnalda@gmail.com
*2010-11-23T01:13:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1290468357.1290474628.1106.gz

---

## Comment 52 by philringnalda@gmail.com
*2010-11-23T04:17:35Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1290479751.1290485675.17773.gz

---

## Comment 53 by cjones.bugs@gmail.com
*2010-11-24T21:36:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1290629640.1290633532.23938.gz

---

## Comment 54 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2010-11-27T12:43:00Z*

...

http://tinderbox.mozilla.org/showlog.cgi?log=SeaMonkey/1290505031.1290512894.12254.gz
Linux comm-central-trunk leak test build on 2010/11/23 01:37:11

http://tinderbox.mozilla.org/showlog.cgi?log=SeaMonkey/1290669397.1290674939.1571.gz
Linux comm-central-trunk leak test build on 2010/11/24 23:16:37

http://tinderbox.mozilla.org/showlog.cgi?log=SeaMonkey/1290696170.1290700953.27902.gz
Linux comm-central-trunk leak test build on 2010/11/25 06:42:50

---

## Comment 55 by joe@drew.ca
*2010-11-30T22:48:28Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1291146882.1291150976.20195.gz

---

## Comment 56 by philringnalda@gmail.com
*2010-12-10T00:51:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1291936998.1291941267.16295.gz

---

## Comment 57 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2010-12-15T16:47:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=SeaMonkey/1292400626.1292409126.29187.gz
Linux comm-central-trunk leak test build on 2010/12/15 00:10:26
{
Running Deadlock detector correctness tests...
pldhash: for the table at address 0x9bd3b28, the given entrySize of 48 probably favors chaining over double hashing.
(timed out!)
(missed token '###!!! ERROR: Potential deadlock detected' in output)
----------------------------------

pldhash: for the table at address 0x99dd7a8, the given entrySize of 48 probably favors chaining over double hashing.

----------------------------------

NEXT ERROR TEST-UNEXPECTED-FAIL | deadlock not detected
TEST-PASS | Sanity2
TEST-PASS | Sanity3
TEST-PASS | Sanity4
TEST-PASS | TwoThreads
TEST-PASS | ContentionNoDeadlock
Finished running Deadlock detector correctness tests.
}

---

## Comment 58 by philringnalda@gmail.com
*2010-12-22T17:04:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293028296.1293033615.5706.gz

---

## Comment 59 by philringnalda@gmail.com
*2010-12-24T04:02:18Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293157185.1293160002.5417.gz

---

## Comment 60 by philringnalda@gmail.com
*2010-12-28T19:47:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1293561948.1293565482.32142.gz

---

## Comment 61 by philringnalda@gmail.com
*2011-01-04T02:54:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294100986.1294108112.28444.gz

---

## Comment 62 by philringnalda@gmail.com
*2011-01-12T02:32:15Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294794093.1294798384.26754.gz

---

## Comment 63 by cjones.bugs@gmail.com
*2011-01-12T02:45:28Z*

Created attachment 503025
Bump up timeout to try to make orange go away
[Checked in: Comment 66]

---

## Comment 64 by sdwilsh@forerunnerdesigns.com
*2011-01-13T18:06:27Z*

Comment on attachment 503025
Bump up timeout to try to make orange go away
[Checked in: Comment 66]

r=sdwilsh

---

## Comment 65 by philringnalda@gmail.com
*2011-01-13T23:57:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294952910.1294961971.2403.gz

---

## Comment 66 by cjones.bugs@gmail.com
*2011-01-14T00:08:36Z*

http://hg.mozilla.org/mozilla-central/rev/2894886924fc

Sigh.

---
