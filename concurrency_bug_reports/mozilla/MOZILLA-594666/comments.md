# Comments for MOZILLA-594666

## Comment 0 by philringnalda@gmail.com
*2010-09-09T05:19:48Z*

Not the first time, but I successfully ignored it once or twice before.

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1284004614.1284008724.9077.gz&fulltext=1
WINNT 5.2 mozilla-central debug test jsreftest on 2010/09/08 20:56:54
s: win32-slave06

REFTEST TEST-START | file:///e:/builds/moz2_slave/mozilla-central-win32-debug-unittest-jsreftest/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-7-of-8.js
++DOMWINDOW == 8 (0628EC60) [serial = 965] [outer = 0562E350]
563938: Cache DST offsets to improve SunSpider score
Exhaustively testing timestamps [29, 34) of 39...
Testing timestamp 29...
Testing timestamp 30...
--DOMWINDOW == 7 (0623C870) [serial = 964] [outer = 0562E350] [url = data:text/html,%3C%21%2D%2DCLEAR%2D%2D%3E]
Testing timestamp 31...
Testing timestamp 32...
Testing timestamp 33...
All tests passed!

*** Potential deadlock between Lock@8138f78 and Lock@6c61f78

Current stack:
gfxASurface::operator=[xul +0x8D625]
XRE_AddManifestLocation[xul +0x142798F]
XRE_AddManifestLocation[xul +0x14221E8]
XRE_AddManifestLocation[xul +0x14259D6]
XRE_AddManifestLocation[xul +0x142613C]
XRE_GetFileFromPath[xul +0x6434CD]
NS_NewNativeLocalFile_P[xul +0x13FC3CE]
NS_NewNativeLocalFile_P[xul +0x13FC351]
NS_NewNativeLocalFile_P[xul +0x13FC313]
NS_NewNativeLocalFile_P[xul +0x13FC1D6]
XRE_GetFileFromPath[xul +0x642650]
XRE_GetFileFromPath[xul +0x649931]
XRE_GetFileFromPath[xul +0x64B2FE]
XRE_GetFileFromPath[xul +0x64C218]
js::TypedArray::operator=[xul +0xABB23E]
js::TypedArray::operator=[xul +0xABC236]
std::_Init_locks::operator=[xul +0x181B8D5]
std::_Init_locks::operator=[xul +0x18348B4]
std::_Init_locks::operator=[xul +0x18345D1]
js::TypedArray::operator=[xul +0xDE8CB2]
js::TypedArray::operator=[xul +0xDE8729]
js::TypedArray::operator=[xul +0xDE6556]
js::TypedArray::operator=[xul +0xDE82E7]
js::TypedArray::operator=[xul +0xDE7C25]
XRE_AddManifestLocation[xul +0x142842A]
gfxASurface::operator=[xul +0x5437B3]
gfxASurface::operator=[xul +0x3B76CD]
ShutdownHooker[xul +0x1457A96]
ShutdownHooker[xul +0x14579D2]
ShutdownHooker[xul +0x14578B3]
mozilla::layers::LayerManagerOGL::operator=[xul +0x1302430]
DumpJSValue[xul +0x12B5392]
DumpJSValue[xul +0x12261FA]
gfxASurface::operator=[xul +0x51C2C]
firefox+2532[firefox +0x2532]
firefox+1CCE[firefox +0x1CCE]
firefox+75B6[firefox +0x75B6]
firefox+740D[firefox +0x740D]
ProcessIdToSessionId[kernel32 +0x2F23B]

Previous stack:
gfxASurface::operator=[xul +0x8D625]
XRE_AddManifestLocation[xul +0x142798F]
XRE_AddManifestLocation[xul +0x14221E8]
XRE_AddManifestLocation[xul +0x14259D6]
XRE_AddManifestLocation[xul +0x142613C]
XRE_GetFileFromPath[xul +0x6434CD]
NS_NewNativeLocalFile_P[xul +0x13FC3CE]
NS_NewNativeLocalFile_P[xul +0x13FC351]
NS_NewNativeLocalFile_P[xul +0x13FC313]
NS_NewNativeLocalFile_P[xul +0x13FC1D6]
XRE_GetFileFromPath[xul +0x642650]
XRE_GetFileFromPath[xul +0x649931]
XRE_GetFileFromPath[xul +0x64B2FE]
XRE_GetFileFromPath[xul +0x64C218]
js::TypedArray::operator=[xul +0xABB23E]
js::TypedArray::operator=[xul +0xABC236]
std::_Init_locks::operator=[xul +0x181B8D5]
std::_Init_locks::operator=[xul +0x18348B4]
std::_Init_locks::operator=[xul +0x18345D1]
js::TypedArray::operator=[xul +0xDE8CB2]
js::TypedArray::operator=[xul +0xDE8729]
js::TypedArray::operator=[xul +0xDE6556]
js::TypedArray::operator=[xul +0xDE82E7]
js::TypedArray::operator=[xul +0xDE7C25]
XRE_AddManifestLocation[xul +0x142842A]
gfxASurface::operator=[xul +0x5437B3]
gfxASurface::operator=[xul +0x3B76CD]
ShutdownHooker[xul +0x1457A96]
ShutdownHooker[xul +0x14579D2]
ShutdownHooker[xul +0x14578B3]
mozilla::layers::LayerManagerOGL::operator=[xul +0x1302430]
DumpJSValue[xul +0x12B5392]
DumpJSValue[xul +0x12261FA]
gfxASurface::operator=[xul +0x51C2C]
firefox+2532[firefox +0x2532]
firefox+1CCE[firefox +0x1CCE]
firefox+75B6[firefox +0x75B6]
firefox+740D[firefox +0x740D]
ProcessIdToSessionId[kernel32 +0x2F23B]

###!!! ASSERTION: Potential deadlock between Lock@8138f78 and Lock@6c61f78: 'Error', file e:/builds/moz2_slave/mozilla-central-win32-debug/build/obj-firefox/xpcom/build/nsAutoLock.cpp, line 318
xul!gfxASurface::operator=+0x000000000005B6F1
xul!XRE_AddManifestLocation+0x00000000000104AF
xul!XRE_AddManifestLocation+0x000000000000AD08
xul!XRE_AddManifestLocation+0x000000000000E4F6
xul!XRE_AddManifestLocation+0x000000000000EC5C
xul!XRE_GetFileFromPath+0x000000000002020D
xul!NS_NewNativeLocalFile_P+0x0000000000004B8E
xul!NS_NewNativeLocalFile_P+0x0000000000004B11
xul!NS_NewNativeLocalFile_P+0x0000000000004AD3
xul!NS_NewNativeLocalFile_P+0x0000000000004996
xul!XRE_GetFileFromPath+0x000000000001F390
xul!XRE_GetFileFromPath+0x0000000000026671
xul!XRE_GetFileFromPath+0x000000000002803E
xul!XRE_GetFileFromPath+0x0000000000028F58
xul!js::TypedArray::operator=+0x00000000000D376E
xul!js::TypedArray::operator=+0x00000000000D4766
xul!std::_Init_locks::operator=+0x000000000000E4E5
xul!std::_Init_locks::operator=+0x00000000000274C4
xul!std::_Init_locks::operator=+0x00000000000271E1
xul!js::TypedArray::operator=+0x00000000004011E2
xul!js::TypedArray::operator=+0x0000000000400C59
xul!js::TypedArray::operator=+0x00000000003FEA86
xul!js::TypedArray::operator=+0x0000000000400817
xul!js::TypedArray::operator=+0x0000000000400155
xul!XRE_AddManifestLocation+0x0000000000010F4A
xul!gfxASurface::operator=+0x000000000051187F
xul!XRE_AddManifestLocation+0x0000000000010BA5
xul!NS_InvokeByIndex_P+0x0000000000000027
xul!XRE_AddManifestLocation+0x0000000000014B01
xul!XRE_AddManifestLocation+0x0000000000010F4A
xul!gfxASurface::operator=+0x000000000051187F
xul!gfxASurface::operator=+0x0000000000385799
xul!ShutdownHooker+0x00000000000071A6
xul!ShutdownHooker+0x00000000000070E2
xul!ShutdownHooker+0x0000000000006FC3
xul!mozilla::layers::LayerManagerOGL::operator=+0x000000000004BBE0
xul!DumpJSValue+0x0000000000242192
xul!DumpJSValue+0x00000000001B2FFA
xul!gfxASurface::operator=+0x000000000001FCF8
0x0000000000402532
0x0000000000401CCE
0x00000000004075B6
0x000000000040740D
kernel32!ProcessIdToSessionId+0x0000000000000209

*** Potential deadlock between Lock@8138f78 and Lock@6c61f78

Current stack:
gfxASurface::operator=[xul +0x8D625]
XRE_AddManifestLocation[xul +0x1427C41]
XRE_AddManifestLocation[xul +0x1427EE2]
XRE_AddManifestLocation[xul +0x1425B07]
XRE_AddManifestLocation[xul +0x142613C]
XRE_GetFileFromPath[xul +0x6434CD]
NS_NewNativeLocalFile_P[xul +0x13FC3CE]
NS_NewNativeLocalFile_P[xul +0x13FC351]
NS_NewNativeLocalFile_P[xul +0x13FC313]
NS_NewNativeLocalFile_P[xul +0x13FC1D6]
XRE_GetFileFromPath[xul +0x642650]
XRE_GetFileFromPath[xul +0x649931]
XRE_GetFileFromPath[xul +0x64B2FE]
XRE_GetFileFromPath[xul +0x64C218]
js::TypedArray::operator=[xul +0xABB23E]
js::TypedArray::operator=[xul +0xABC236]
std::_Init_locks::operator=[xul +0x181B8D5]
std::_Init_locks::operator=[xul +0x18348B4]
std::_Init_locks::operator=[xul +0x18345D1]
js::TypedArray::operator=[xul +0xDE8CB2]
js::TypedArray::operator=[xul +0xDE8729]
js::TypedArray::operator=[xul +0xDE6556]
js::TypedArray::operator=[xul +0xDE82E7]
js::TypedArray::operator=[xul +0xDE7C25]
XRE_AddManifestLocation[xul +0x142842A]
gfxASurface::operator=[xul +0x5437B3]
gfxASurface::operator=[xul +0x3B76CD]
ShutdownHooker[xul +0x1457A96]
ShutdownHooker[xul +0x14579D2]
ShutdownHooker[xul +0x14578B3]
mozilla::layers::LayerManagerOGL::operator=[xul +0x1302430]
DumpJSValue[xul +0x12B5392]
DumpJSValue[xul +0x12261FA]
gfxASurface::operator=[xul +0x51C2C]
firefox+2532[firefox +0x2532]
firefox+1CCE[firefox +0x1CCE]
firefox+75B6[firefox +0x75B6]
firefox+740D[firefox +0x740D]
ProcessIdToSessionId[kernel32 +0x2F23B]

Previous stack:
gfxASurface::operator=[xul +0x8D625]
XRE_AddManifestLocation[xul +0x142798F]
XRE_AddManifestLocation[xul +0x14221E8]
XRE_AddManifestLocation[xul +0x14259D6]
XRE_AddManifestLocation[xul +0x142613C]
XRE_GetFileFromPath[xul +0x6434CD]
NS_NewNativeLocalFile_P[xul +0x13FC3CE]
NS_NewNativeLocalFile_P[xul +0x13FC351]
NS_NewNativeLocalFile_P[xul +0x13FC313]
NS_NewNativeLocalFile_P[xul +0x13FC1D6]
XRE_GetFileFromPath[xul +0x642650]
XRE_GetFileFromPath[xul +0x649931]
XRE_GetFileFromPath[xul +0x64B2FE]
XRE_GetFileFromPath[xul +0x64C218]
js::TypedArray::operator=[xul +0xABB23E]
js::TypedArray::operator=[xul +0xABC236]
std::_Init_locks::operator=[xul +0x181B8D5]
std::_Init_locks::operator=[xul +0x18348B4]
std::_Init_locks::operator=[xul +0x18345D1]
js::TypedArray::operator=[xul +0xDE8CB2]
js::TypedArray::operator=[xul +0xDE8729]
js::TypedArray::operator=[xul +0xDE6556]
js::TypedArray::operator=[xul +0xDE82E7]
js::TypedArray::operator=[xul +0xDE7C25]
XRE_AddManifestLocation[xul +0x142842A]
gfxASurface::operator=[xul +0x5437B3]
gfxASurface::operator=[xul +0x3B76CD]
ShutdownHooker[xul +0x1457A96]
ShutdownHooker[xul +0x14579D2]
ShutdownHooker[xul +0x14578B3]
mozilla::layers::LayerManagerOGL::operator=[xul +0x1302430]
DumpJSValue[xul +0x12B5392]
DumpJSValue[xul +0x12261FA]
gfxASurface::operator=[xul +0x51C2C]
firefox+2532[firefox +0x2532]
firefox+1CCE[firefox +0x1CCE]
firefox+75B6[firefox +0x75B6]
firefox+740D[firefox +0x740D]
ProcessIdToSessionId[kernel32 +0x2F23B]

###!!! ASSERTION: Potential deadlock between Lock@8138f78 and Lock@6c61f78: 'Error', file e:/builds/moz2_slave/mozilla-central-win32-debug/build/obj-firefox/xpcom/build/nsAutoLock.cpp, line 318
xul!gfxASurface::operator=+0x000000000005B6F1
xul!XRE_AddManifestLocation+0x0000000000010761
xul!XRE_AddManifestLocation+0x0000000000010A02
xul!XRE_AddManifestLocation+0x000000000000E627
xul!XRE_AddManifestLocation+0x000000000000EC5C
xul!XRE_GetFileFromPath+0x000000000002020D
xul!NS_NewNativeLocalFile_P+0x0000000000004B8E
xul!NS_NewNativeLocalFile_P+0x0000000000004B11
xul!NS_NewNativeLocalFile_P+0x0000000000004AD3
xul!NS_NewNativeLocalFile_P+0x0000000000004996
xul!XRE_GetFileFromPath+0x000000000001F390
xul!XRE_GetFileFromPath+0x0000000000026671
xul!XRE_GetFileFromPath+0x000000000002803E
xul!XRE_GetFileFromPath+0x0000000000028F58
xul!js::TypedArray::operator=+0x00000000000D376E
xul!js::TypedArray::operator=+0x00000000000D4766
xul!std::_Init_locks::operator=+0x000000000000E4E5
xul!std::_Init_locks::operator=+0x00000000000274C4
xul!std::_Init_locks::operator=+0x00000000000271E1
xul!js::TypedArray::operator=+0x00000000004011E2
xul!js::TypedArray::operator=+0x0000000000400C59
xul!js::TypedArray::operator=+0x00000000003FEA86
xul!js::TypedArray::operator=+0x0000000000400817
xul!js::TypedArray::operator=+0x0000000000400155
xul!XRE_AddManifestLocation+0x0000000000010F4A
xul!gfxASurface::operator=+0x000000000051187F
xul!XRE_AddManifestLocation+0x0000000000010BA5
xul!NS_InvokeByIndex_P+0x0000000000000027
xul!XRE_AddManifestLocation+0x0000000000014B01
xul!XRE_AddManifestLocation+0x0000000000010F4A
xul!gfxASurface::operator=+0x000000000051187F
xul!gfxASurface::operator=+0x0000000000385799
xul!ShutdownHooker+0x00000000000071A6
xul!ShutdownHooker+0x00000000000070E2
xul!ShutdownHooker+0x0000000000006FC3
xul!mozilla::layers::LayerManagerOGL::operator=+0x000000000004BBE0
xul!DumpJSValue+0x0000000000242192
xul!DumpJSValue+0x00000000001B2FFA
xul!gfxASurface::operator=+0x000000000001FCF8
0x0000000000402532
0x0000000000401CCE
0x00000000004075B6
0x000000000040740D
kernel32!ProcessIdToSessionId+0x0000000000000209

*** Potential deadlock between Lock@8138f78 and Lock@6c61f78

Current stack:
gfxASurface::operator=[xul +0x8D625]
XRE_AddManifestLocation[xul +0x14285FE]
XRE_AddManifestLocation[xul +0x1427D26]
XRE_AddManifestLocation[xul +0x1427CBE]
XRE_AddManifestLocation[xul +0x1427EE2]
XRE_AddManifestLocation[xul +0x1425B07]
XRE_AddManifestLocation[xul +0x142613C]
XRE_GetFileFromPath[xul +0x6434CD]
NS_NewNativeLocalFile_P[xul +0x13FC3CE]
NS_NewNativeLocalFile_P[xul +0x13FC351]
NS_NewNativeLocalFile_P[xul +0x13FC313]
NS_NewNativeLocalFile_P[xul +0x13FC1D6]
XRE_GetFileFromPath[xul +0x642650]
XRE_GetFileFromPath[xul +0x649931]
XRE_GetFileFromPath[xul +0x64B2FE]
XRE_GetFileFromPath[xul +0x64C218]
js::TypedArray::operator=[xul +0xABB23E]
js::TypedArray::operator=[xul +0xABC236]
std::_Init_locks::operator=[xul +0x181B8D5]
std::_Init_locks::operator=[xul +0x18348B4]
std::_Init_locks::operator=[xul +0x18345D1]
js::TypedArray::operator=[xul +0xDE8CB2]
js::TypedArray::operator=[xul +0xDE8729]
js::TypedArray::operator=[xul +0xDE6556]
js::TypedArray::operator=[xul +0xDE82E7]
js::TypedArray::operator=[xul +0xDE7C25]
XRE_AddManifestLocation[xul +0x142842A]
gfxASurface::operator=[xul +0x5437B3]
gfxASurface::operator=[xul +0x3B76CD]
ShutdownHooker[xul +0x1457A96]
ShutdownHooker[xul +0x14579D2]
ShutdownHooker[xul +0x14578B3]
mozilla::layers::LayerManagerOGL::operator=[xul +0x1302430]
DumpJSValue[xul +0x12B5392]
DumpJSValue[xul +0x12261FA]
gfxASurface::operator=[xul +0x51C2C]
firefox+2532[firefox +0x2532]
firefox+1CCE[firefox +0x1CCE]
firefox+75B6[firefox +0x75B6]
firefox+740D[firefox +0x740D]
ProcessIdToSessionId[kernel32 +0x2F23B]

Previous stack:
gfxASurface::operator=[xul +0x8D625]
XRE_AddManifestLocation[xul +0x142798F]
XRE_AddManifestLocation[xul +0x14221E8]
XRE_AddManifestLocation[xul +0x14259D6]
XRE_AddManifestLocation[xul +0x142613C]
XRE_GetFileFromPath[xul +0x6434CD]
NS_NewNativeLocalFile_P[xul +0x13FC3CE]
NS_NewNativeLocalFile_P[xul +0x13FC351]
NS_NewNativeLocalFile_P[xul +0x13FC313]
NS_NewNativeLocalFile_P[xul +0x13FC1D6]
XRE_GetFileFromPath[xul +0x642650]
XRE_GetFileFromPath[xul +0x649931]
XRE_GetFileFromPath[xul +0x64B2FE]
XRE_GetFileFromPath[xul +0x64C218]
js::TypedArray::operator=[xul +0xABB23E]
js::TypedArray::operator=[xul +0xABC236]
std::_Init_locks::operator=[xul +0x181B8D5]
std::_Init_locks::operator=[xul +0x18348B4]
std::_Init_locks::operator=[xul +0x18345D1]
js::TypedArray::operator=[xul +0xDE8CB2]
js::TypedArray::operator=[xul +0xDE8729]
js::TypedArray::operator=[xul +0xDE6556]
js::TypedArray::operator=[xul +0xDE82E7]
js::TypedArray::operator=[xul +0xDE7C25]
XRE_AddManifestLocation[xul +0x142842A]
gfxASurface::operator=[xul +0x5437B3]
gfxASurface::operator=[xul +0x3B76CD]
ShutdownHooker[xul +0x1457A96]
ShutdownHooker[xul +0x14579D2]
ShutdownHooker[xul +0x14578B3]
mozilla::layers::LayerManagerOGL::operator=[xul +0x1302430]
DumpJSValue[xul +0x12B5392]
DumpJSValue[xul +0x12261FA]
gfxASurface::operator=[xul +0x51C2C]
firefox+2532[firefox +0x2532]
firefox+1CCE[firefox +0x1CCE]
firefox+75B6[firefox +0x75B6]
firefox+740D[firefox +0x740D]
ProcessIdToSessionId[kernel32 +0x2F23B]

###!!! ASSERTION: Potential deadlock between Lock@8138f78 and Lock@6c61f78: 'Error', file e:/builds/moz2_slave/mozilla-central-win32-debug/build/obj-firefox/xpcom/build/nsAutoLock.cpp, line 318
--DOMWINDOW == 6 (05FF84B8) [serial = 963] [outer = 0562E350] [url = file:///e:/builds/moz2_slave/mozilla-central-win32-debug-unittest-jsreftest/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-6-of-8.js]
REFTEST TEST-PASS | file:///e:/builds/moz2_slave/mozilla-central-win32-debug-unittest-jsreftest/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-7-of-8.js |   item 1
REFTEST INFO | Loading a blank page
++DOMWINDOW == 7 (06565758) [serial = 966] [outer = 0562E350]
REFTEST TEST-UNEXPECTED-FAIL | file:///e:/builds/moz2_slave/mozilla-central-win32-debug-unittest-jsreftest/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-7-of-8.js | assertion count 3 is more than expected 0 assertions

---

## Comment 1 by philringnalda@gmail.com
*2010-10-02T16:17:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1285976283.1285979535.4641.gz
WINNT 5.2 tracemonkey debug test jsreftest on 2010/10/01 16:38:03
s: win32-slave40

---

## Comment 2 by tbplbot@gmail.com
*2010-10-02T16:26:24Z*

philringnalda%gmail.com
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1285811007.1285813467.27533.gz
WINNT 5.2 tracemonkey debug test jsreftest on 2010/09/29 18:43:27

s: mw32-ix-slave11
REFTEST TEST-UNEXPECTED-FAIL | file:///e:/builds/moz2_slave/tracemonkey-win32-debug-unittest-jsreftest/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-6-of-8.js | assertion count 3 is more than expected 0 assertions

---

## Comment 3 by jruderman@gmail.com
*2010-10-18T04:36:31Z*

*** Bug 600071 has been marked as a duplicate of this bug. ***

---

## Comment 4 by dbaron@dbaron.org
*2010-12-03T19:20:23Z*

*** Bug 614472 has been marked as a duplicate of this bug. ***

---

## Comment 5 by dbaron@dbaron.org
*2010-12-03T19:20:30Z*

*** Bug 613356 has been marked as a duplicate of this bug. ***

---

## Comment 6 by dbaron@dbaron.org
*2010-12-03T19:21:22Z*

Created attachment 495063
a good set of backtraces for js1_5/Regress/regress-321874.js

The set of backtraces in comment 0 are bad; the other bugs have useful stacks, and here's another set.

---

## Comment 7 by dbaron@dbaron.org
*2010-12-03T19:24:51Z*

It's not clear to me whether this is an XPCOM bug or a DOM bug.  Ignore the backtraces in comment 0 of this bug; the other bugs, and the attachment on this bug, have good ones.

---

## Comment 8 by philringnalda@gmail.com
*2010-12-04T05:16:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1291437569.1291439099.696.gz
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test jsreftest on 2010/12/03 20:39:29
s: talos-r3-leopard-033

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/mozilla-central_leopard-o-debug_test-jsreftest/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-246911.js

---

## Comment 9 by philringnalda@gmail.com
*2010-12-04T05:24:47Z*

Quickly running out of space in the summary...

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1291438033.1291439583.2713.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2010/12/03 20:47:13
s: talos-r3-snow-041

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/mozilla-central_snowleopard-debug_test-jsreftest/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/regress-154693.js

---

## Comment 10 by hsivonen@mozilla.com
*2010-12-07T09:29:04Z*

(In reply to comment #7)
> It's not clear to me whether this is an XPCOM bug or a DOM bug.  Ignore the
> backtraces in comment 0 of this bug; the other bugs, and the attachment on this
> bug, have good ones.

To me, this looks like a networking bug. Surely there aren't supposed to be restrictions on calling nsBaseChannel::AsyncOpen. That is, I'd expect two calls to AsyncOpen for different streams not to deadlock with each other even if the event loop hasn't spun between the calls. FWIW, the stacks in attachment 495063 were made possible by the patch for bug 543062, but this bug has been reported long before that code landed.

---

## Comment 11 by philringnalda@gmail.com
*2010-12-07T16:49:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1291737884.1291739851.7141.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2010/12/07 08:04:44
s: talos-r3-w7-007

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/tracemonkey_win7-debug_test-jsreftest/build/jsreftest/tests/jsreftest.html?test=ecma/Expressions/11.5.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 12 by jstenback+bmo@gmail.com
*2010-12-13T22:15:43Z*

Jason, can you look into Henri's claim that this is a networking bug? Either way I don't think this blocks based on what we know so far.

---

## Comment 13 by philringnalda@gmail.com
*2010-12-16T06:31:41Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1292478237.1292480268.6549.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2010/12/15 21:43:57
s: talos-r3-w7-045

REFTEST TEST-START | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/lexical-001.js
...
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/lexical-001.js | assertion count 3 is more than expected 0 assertions

Happens more often than you would guess from the number of comments here - I have trouble finding this bug, and so I quite often just blow off the orange.

---

## Comment 14 by philringnalda@gmail.com
*2010-12-16T15:36:36Z*

*** Bug 619681 has been marked as a duplicate of this bug. ***

---

## Comment 15 by josh@joshmatthews.net
*2010-12-16T21:24:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292531972.1292533973.28621.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/16 12:39:32

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-466787.js | assertion count 3 is more than expected 0 assertions

---

## Comment 16 by philringnalda@gmail.com
*2010-12-17T00:44:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292544022.1292545547.23599.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2010/12/16 16:00:22
s: talos-r3-snow-027

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/15.9.3.2-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 17 by philringnalda@gmail.com
*2010-12-17T00:58:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292544976.1292547092.31038.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/16 16:16:16
s: talos-r3-w7-042

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-452742-02.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-465135.js | assertion count 3 is more than expected 0 assertions

---

## Comment 18 by philringnalda@gmail.com
*2010-12-17T02:11:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292549233.1292551250.18020.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/16 17:27:13
s: talos-r3-w7-051

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/decompilation/regress-350991.js | assertion count 3 is more than expected 0 assertions

---

## Comment 19 by philringnalda@gmail.com
*2010-12-17T02:48:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292551365.1292553402.27787.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/16 18:02:45
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-006.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-119.js | assertion count 3 is more than expected 0 assertions

---

## Comment 20 by philringnalda@gmail.com
*2010-12-17T03:48:19Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292554058.1292556079.8103.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/16 18:47:38
s: talos-r3-w7-033

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-280769-5.js | assertion count 3 is more than expected 0 assertions

---

## Comment 21 by philringnalda@gmail.com
*2010-12-18T15:54:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292660491.1292662481.25743.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/18 00:21:31
s: talos-r3-w7-020

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/extensions/watch-replaced-setter.js | assertion count 3 is more than expected 0 assertions

---

## Comment 22 by Ms2ger@gmail.com
*2010-12-20T15:45:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292834923.1292836321.23795.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2010/12/20 00:48:43
s: talos-r3-snow-037

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/date-004.js | assertion count 3 is more than expected 0 assertions

---

## Comment 23 by philringnalda@gmail.com
*2010-12-20T16:20:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292858433.1292860610.10140.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/20 07:20:33
s: talos-r3-w7-026

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-375794.js | assertion count 3 is more than expected 0 assertions

---

## Comment 24 by smichaud@pobox.com
*2010-12-20T21:39:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292877903.1292879934.27335.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/20 12:45:03
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-456470.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_6/Array/regress-290592.js | assertion count 3 is more than expected 0 assertions

---

## Comment 25 by philringnalda@gmail.com
*2010-12-21T00:58:03Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292890668.1292892702.19554.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/20 16:17:48
s: talos-r3-w7-042

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/regress-355834.js | assertion count 3 is more than expected 0 assertions

---

## Comment 26 by tbplbot@gmail.com
*2010-12-21T11:39:23Z*

dao%mozilla.com
http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292926235.1292927882.4769.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2010/12/21 02:10:35

s: talos-r3-snow-024
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-360969-05.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-352797-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 27 by tbplbot@gmail.com
*2010-12-21T21:03:31Z*

bjarne%runitsoft.com
http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1292951555.1292952978.29059.gz
Rev3 MacOSX Snow Leopard 10.6.2 tryserver debug test jsreftest on 2010/12/21 09:12:35

s: talos-r3-snow-016
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/regress-154693.js | assertion count 3 is more than expected 0 assertions

---

## Comment 28 by philringnalda@gmail.com
*2010-12-21T22:10:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292966490.1292968446.998.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/21 13:21:30
s: talos-r3-w7-031

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-310993.js | assertion count 3 is more than expected 0 assertions

---

## Comment 29 by philringnalda@gmail.com
*2010-12-21T23:36:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292972045.1292974070.27720.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/21 14:54:05
s: talos-r3-w7-031

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-347306-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 30 by philringnalda@gmail.com
*2010-12-22T01:59:06Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1292980430.1292982456.702.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/21 17:13:50
s: talos-r3-w7-043

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-465366.js | assertion count 3 is more than expected 0 assertions

---

## Comment 31 by tbplbot@gmail.com
*2010-12-22T04:30:39Z*

philringnalda%gmail.com
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1292986276.1292987899.27199.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2010/12/21 18:51:16

s: talos-r3-snow-044
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/regress-154693.js | assertion count 3 is more than expected 0 assertions

---

## Comment 32 by philringnalda@gmail.com
*2010-12-22T17:07:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293030974.1293032984.2971.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/22 07:16:14
s: talos-r3-w7-047

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/regress-359062.js | assertion count 3 is more than expected 0 assertions

---

## Comment 33 by philringnalda@gmail.com
*2010-12-22T23:33:29Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293057443.1293059462.16254.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/22 14:37:23
s: talos-r3-w7-037

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-330951.js | assertion count 3 is more than expected 0 assertions

---

## Comment 34 by philringnalda@gmail.com
*2010-12-22T23:45:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293059028.1293061030.22971.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/22 15:03:48
s: talos-r3-w7-029

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-352797-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 35 by philringnalda@gmail.com
*2010-12-23T01:00:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293063494.1293065588.9220.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/22 16:18:14
s: talos-r3-w7-020

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-429252.js | assertion count 3 is more than expected 0 assertions

---

## Comment 36 by philringnalda@gmail.com
*2010-12-23T01:47:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Places/1292864985.1292866972.2129.gz
Rev3 WINNT 6.1 places debug test jsreftest on 2010/12/20 09:09:45
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/extensions/regress-103087.js | assertion count 3 is more than expected 0 assertions

---

## Comment 37 by philringnalda@gmail.com
*2010-12-23T07:05:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293085682.1293087599.623.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/22 22:28:02
s: talos-r3-w7-016

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-116228.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-353079.js | assertion count 3 is more than expected 0 assertions

---

## Comment 38 by philringnalda@gmail.com
*2010-12-24T04:01:26Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293160227.1293162188.13395.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/23 19:10:27
s: talos-r3-w7-046

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-355829-03.js | assertion count 3 is more than expected 0 assertions

---

## Comment 39 by philringnalda@gmail.com
*2010-12-24T04:04:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293158286.1293159782.4120.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2010/12/23 18:38:06
s: talos-r3-snow-032

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-321757.js | assertion count 3 is more than expected 0 assertions

---

## Comment 40 by philringnalda@gmail.com
*2010-12-25T02:49:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293243020.1293244975.17290.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/24 18:10:20
s: talos-r3-w7-039

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-407957.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/regress-351606.js | assertion count 3 is more than expected 0 assertions

---

## Comment 41 by philringnalda@gmail.com
*2010-12-28T02:04:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293499258.1293501211.28759.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/27 17:20:58
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/unbrand-this.js | assertion count 3 is more than expected 0 assertions

---

## Comment 42 by philringnalda@gmail.com
*2010-12-28T03:50:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293503725.1293505694.15805.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/27 18:35:25
s: talos-r3-w7-050

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Object/regress-382503.js | assertion count 3 is more than expected 0 assertions

---

## Comment 43 by philringnalda@gmail.com
*2010-12-28T19:07:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293560483.1293562384.19733.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/28 10:21:23
s: talos-r3-w7-028

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/String/15.5.3.js | assertion count 3 is more than expected 0 assertions

---

## Comment 44 by philringnalda@gmail.com
*2010-12-28T19:56:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293563177.1293565118.30380.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/28 11:06:17
s: talos-r3-w7-031

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/extensions/11.6.1-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 45 by philringnalda@gmail.com
*2010-12-28T23:11:50Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1293576156.1293577667.16641.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2010/12/28 14:42:36
s: talos-r3-snow-009

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-365869.js | assertion count 3 is more than expected 0 assertions

---

## Comment 46 by philringnalda@gmail.com
*2010-12-29T22:45:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293660351.1293662302.20542.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/29 14:05:51
s: talos-r3-w7-027

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-465567-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 47 by philringnalda@gmail.com
*2010-12-30T19:28:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293734782.1293736697.17646.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/30 10:46:22
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-460886-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 48 by philringnalda@gmail.com
*2010-12-31T01:54:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293757015.1293758981.7388.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2010/12/30 16:56:55
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-334807-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 49 by philringnalda@gmail.com
*2011-01-01T20:25:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293910975.1293912981.11175.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/01 11:42:55
s: talos-r3-w7-030

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/lexical-038.js | assertion count 3 is more than expected 0 assertions

---

## Comment 50 by philringnalda@gmail.com
*2011-01-02T18:22:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1293990283.1293992196.7490.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/02 09:44:43
s: talos-r3-w7-015

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-455605.js | assertion count 3 is more than expected 0 assertions

---

## Comment 51 by philringnalda@gmail.com
*2011-01-03T16:18:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294068219.1294070206.12245.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/03 07:23:39
s: talos-r3-w7-029

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-184.js | assertion count 3 is more than expected 0 assertions

---

## Comment 52 by philringnalda@gmail.com
*2011-01-04T01:18:15Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294101203.1294103321.2662.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/03 16:33:23
s: talos-r3-w7-038

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/extensions/regress-394709.js | assertion count 3 is more than expected 0 assertions

---

## Comment 53 by philringnalda@gmail.com
*2011-01-04T04:08:52Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294111225.1294113179.20332.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/03 19:20:25
s: talos-r3-w7-004

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Expressions/11.13.2-3.js | assertion count 3 is more than expected 0 assertions

---

## Comment 54 by philringnalda@gmail.com
*2011-01-04T18:39:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294163871.1294165862.30624.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/04 09:57:51
s: talos-r3-w7-039

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-338307.js | assertion count 3 is more than expected 0 assertions

---

## Comment 55 by philringnalda@gmail.com
*2011-01-04T20:59:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294172364.1294174354.6912.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/04 12:19:24
s: talos-r3-w7-020

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/13.1.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-406572.js | assertion count 3 is more than expected 0 assertions

---

## Comment 56 by philringnalda@gmail.com
*2011-01-05T05:49:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294203701.1294205592.20836.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/04 21:01:41
s: talos-r3-w7-026

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/date-002.js | assertion count 3 is more than expected 0 assertions

---

## Comment 57 by philringnalda@gmail.com
*2011-01-05T16:35:51Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294242866.1294244721.26741.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/05 07:54:26
s: talos-r3-w7-041

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-290575.js | assertion count 3 is more than expected 0 assertions

---

## Comment 58 by philringnalda@gmail.com
*2011-01-05T19:17:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294253011.1294254387.4528.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/05 10:43:31
s: talos-r3-snow-029

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Boolean/15.6.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 59 by philringnalda@gmail.com
*2011-01-05T20:59:31Z*

Branching out, first reftest rather than jsreftest:

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294257559.1294260563.2849.gz
Rev3 WINNT 6.1 tracemonkey debug test reftest on 2011/01/05 11:59:19
s: talos-r3-w7-033

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/reftest/tests/layout/reftests/font-matching/weightmapping-12579.html | assertion count 3 is more than expected 0 assertions

---

## Comment 60 by philringnalda@gmail.com
*2011-01-05T21:29:10Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294260405.1294262296.11466.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/05 12:46:45
s: talos-r3-w7-049

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Function/arguments-001.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/10.6.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/15.5.5.1.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/regress-348685.js | assertion count 3 is more than expected 0 assertions

---

## Comment 61 by dholbert@mozilla.com
*2011-01-06T00:28:19Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294270379.1294272308.28023.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/05 15:32:59
s: talos-r3-w7-029

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/B.1.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 62 by philringnalda@gmail.com
*2011-01-06T01:29:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294275472.1294276931.18889.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/05 16:57:52
s: talos-r3-snow-018

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/destructuring-order.js | assertion count 3 is more than expected 0 assertions

---

## Comment 63 by philringnalda@gmail.com
*2011-01-06T03:15:19Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294281120.1294283134.16733.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/05 18:32:00
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Object/add-property-non-extensible.js | assertion count 3 is more than expected 0 assertions

---

## Comment 64 by philringnalda@gmail.com
*2011-01-06T05:36:33Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294287889.1294289877.16578.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/05 20:24:49
s: talos-r3-w7-030

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_2/statements/break.js | assertion count 3 is more than expected 0 assertions

---

## Comment 65 by philringnalda@gmail.com
*2011-01-06T06:03:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294290599.1294292551.29936.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/05 21:09:59
s: talos-r3-w7-029

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Math/15.8.1.8-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 66 by philringnalda@gmail.com
*2011-01-06T20:16:07Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294331978.1294333439.11804.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/06 08:39:38
s: talos-r3-snow-011

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-353454.js | assertion count 3 is more than expected 0 assertions

---

## Comment 67 by philringnalda@gmail.com
*2011-01-07T06:06:07Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294375449.1294377428.14680.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/06 20:44:09
s: talos-r3-w7-047

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_2/regexp/RegExp_dollar_number.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-453492.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/decompilation/regress-352609.js | assertion count 3 is more than expected 0 assertions

---

## Comment 68 by philringnalda@gmail.com
*2011-01-07T16:07:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294398527.1294400363.27849.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/07 03:08:47
s: talos-r3-w7-051

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Statements/12.6.2-7.js | assertion count 3 is more than expected 0 assertions

---

## Comment 69 by philringnalda@gmail.com
*2011-01-07T20:13:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294428129.1294430181.25087.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/07 11:22:09
s: talos-r3-w7-047

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Number/15.7.4.2-2-n.js | assertion count 3 is more than expected 0 assertions

---

## Comment 70 by philringnalda@gmail.com
*2011-01-07T20:34:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294429335.1294431265.30292.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/07 11:42:15
s: talos-r3-w7-043

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_4/Regress/date-001-n.js | assertion count 3 is more than expected 0 assertions

---

## Comment 71 by philringnalda@gmail.com
*2011-01-08T03:33:26Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294453092.1294455201.18355.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/07 18:18:12
s: talos-r3-w7-032

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Number/15.7.3.4-3.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-295666.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-507424.js | assertion count 3 is more than expected 0 assertions

---

## Comment 72 by philringnalda@gmail.com
*2011-01-08T03:35:55Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294454300.1294455771.21376.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/07 18:38:20
s: talos-r3-snow-039

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-325925.js | assertion count 3 is more than expected 0 assertions

---

## Comment 73 by philringnalda@gmail.com
*2011-01-08T03:37:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294455248.1294457210.28371.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/07 18:54:08
s: talos-r3-w7-019

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Array/regress-451906.js | assertion count 3 is more than expected 0 assertions

---

## Comment 74 by philringnalda@gmail.com
*2011-01-08T03:53:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294455992.1294458093.519.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/07 19:06:32
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-410852.js | assertion count 3 is more than expected 0 assertions

---

## Comment 75 by philringnalda@gmail.com
*2011-01-08T07:20:52Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294468080.1294470270.28672.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/07 22:28:00
s: talos-r3-w7-049

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/15.3.4.5.js | assertion count 3 is more than expected 0 assertions

---

## Comment 76 by philringnalda@gmail.com
*2011-01-08T07:26:17Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294468255.1294469702.25736.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/07 22:30:55
s: talos-r3-snow-047

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/GC/regress-352606.js | assertion count 3 is more than expected 0 assertions

---

## Comment 77 by tbplbot@gmail.com
*2011-01-09T02:03:15Z*

philringnalda%gmail.com
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294535620.1294537066.16132.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/08 17:13:40

s: talos-r3-snow-033
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/regress-154693.js | assertion count 3 is more than expected 0 assertions

---

## Comment 78 by philringnalda@gmail.com
*2011-01-09T08:52:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294561187.1294562690.12394.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/09 00:19:47
s: talos-r3-snow-043

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-8-of-8.js | assertion count 3 is more than expected 0 assertions

---

## Comment 79 by philringnalda@gmail.com
*2011-01-10T21:51:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294693664.1294695594.11896.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/10 13:07:44
s: talos-r3-w7-041

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/decompilation/regress-346642-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 80 by philringnalda@gmail.com
*2011-01-11T03:14:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294713105.1294715139.14282.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/10 18:31:45
s: talos-r3-w7-009

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Statements/12.6.3-10.js | assertion count 3 is more than expected 0 assertions

---

## Comment 81 by philringnalda@gmail.com
*2011-01-11T07:58:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294730270.1294732155.28213.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/10 23:17:50
s: talos-r3-w7-028

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/15.9.5.1.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Date/15.9.1.2-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 82 by josh@joshmatthews.net
*2011-01-11T15:16:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294750273.1294752293.27652.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/11 04:51:13

s: talos-r3-w7-021
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-465234.js | assertion count 3 is more than expected 0 assertions

---

## Comment 83 by philringnalda@gmail.com
*2011-01-11T20:22:14Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294774666.1294776614.9011.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/11 11:37:46
s: talos-r3-w7-046

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_2/statements/break.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-427196-03.js | assertion count 3 is more than expected 0 assertions

---

## Comment 84 by philringnalda@gmail.com
*2011-01-11T20:39:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294774846.1294777059.11217.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/11 11:40:46
s: talos-r3-w7-028

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-346904.js | assertion count 3 is more than expected 0 assertions

---

## Comment 85 by philringnalda@gmail.com
*2011-01-11T20:55:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294775968.1294777901.15575.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/11 11:59:28
s: talos-r3-w7-004

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-103.js | assertion count 3 is more than expected 0 assertions

---

## Comment 86 by philringnalda@gmail.com
*2011-01-12T00:46:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294789708.1294791686.24151.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/11 15:48:28
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-461108.js | assertion count 3 is more than expected 0 assertions

---

## Comment 87 by philringnalda@gmail.com
*2011-01-12T05:29:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294807473.1294809451.18473.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/11 20:44:33
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-380581.js | assertion count 3 is more than expected 0 assertions

---

## Comment 88 by philringnalda@gmail.com
*2011-01-12T15:30:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294826309.1294827903.10227.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/12 01:58:29
s: talos-r3-snow-053

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/13.5.1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 89 by philringnalda@gmail.com
*2011-01-12T15:32:50Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294825415.1294827533.8108.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/12 01:43:35
s: talos-r3-w7-026

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-349493.js | assertion count 3 is more than expected 0 assertions

---

## Comment 90 by philringnalda@gmail.com
*2011-01-12T19:10:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294855119.1294856668.28715.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/12 09:58:39
s: talos-r3-snow-007

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/SourceText/6-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 91 by philringnalda@gmail.com
*2011-01-13T00:58:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294875768.1294877737.6290.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/12 15:42:48
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Exceptions/regress-123002.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-414755.js | assertion count 3 is more than expected 0 assertions

---

## Comment 92 by philringnalda@gmail.com
*2011-01-13T01:53:03Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1294880939.1294882904.31441.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/12 17:08:59
s: talos-r3-w7-030

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/LexicalConventions/7.4.2-9-n.js | assertion count 3 is more than expected 0 assertions

---

## Comment 93 by philringnalda@gmail.com
*2011-01-13T01:54:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294880839.1294882774.30723.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/12 17:07:19
s: talos-r3-w7-037

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-522123.js | assertion count 3 is more than expected 0 assertions

---

## Comment 94 by josh@joshmatthews.net
*2011-01-13T02:47:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294883650.1294885673.13028.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/12 17:54:10

s: talos-r3-w7-025
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-453492.js | assertion count 3 is more than expected 0 assertions

---

## Comment 95 by philringnalda@gmail.com
*2011-01-13T05:01:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294890152.1294892237.18673.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/12 19:42:32
s: talos-r3-w7-037

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/boolean-001.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-351693.js | assertion count 3 is more than expected 0 assertions

---

## Comment 96 by philringnalda@gmail.com
*2011-01-13T06:05:06Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294896251.1294898153.12912.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/12 21:24:11
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-352217.js | assertion count 3 is more than expected 0 assertions

---

## Comment 97 by philringnalda@gmail.com
*2011-01-13T16:43:35Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294933969.1294935892.6189.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 07:52:49
s: talos-r3-w7-018

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-119.js | assertion count 3 is more than expected 0 assertions

---

## Comment 98 by philringnalda@gmail.com
*2011-01-13T18:51:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294942095.1294944057.9222.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 10:08:15
s: talos-r3-w7-035

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Number/15.7.4.2.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-224956.js | assertion count 3 is more than expected 0 assertions

---

## Comment 99 by philringnalda@gmail.com
*2011-01-13T22:11:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294954054.1294956028.3747.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 13:27:34
s: talos-r3-w7-050

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-315974.js | assertion count 3 is more than expected 0 assertions

---

## Comment 100 by philringnalda@gmail.com
*2011-01-14T00:08:59Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294960567.1294962647.6557.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 15:16:07
s: talos-r3-w7-014

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-274888.js | assertion count 3 is more than expected 0 assertions

---

## Comment 101 by philringnalda@gmail.com
*2011-01-14T02:18:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294968180.1294970177.13889.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 17:23:00
s: talos-r3-w7-044

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_4/Regress/function-002.js | assertion count 3 is more than expected 0 assertions

---

## Comment 102 by philringnalda@gmail.com
*2011-01-14T03:43:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294973191.1294975193.6666.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 18:46:31
s: talos-r3-w7-039

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/LexicalConventions/7.2-5-n.js | assertion count 3 is more than expected 0 assertions

---

## Comment 103 by philringnalda@gmail.com
*2011-01-14T04:02:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1294975168.1294977172.16276.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/13 19:19:28
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-350253.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/jit/regress-462459-05.js | assertion count 3 is more than expected 0 assertions

---

## Comment 104 by philringnalda@gmail.com
*2011-01-14T16:45:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295019560.1295021618.21374.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/14 07:39:20
s: talos-r3-w7-043

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-455748.js | assertion count 3 is more than expected 0 assertions

---

## Comment 105 by philringnalda@gmail.com
*2011-01-14T17:45:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Places/1295015160.1295016868.27361.gz
Rev3 MacOSX Snow Leopard 10.6.2 places debug test jsreftest on 2011/01/14 06:26:00
s: talos-r3-snow-009

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-346494.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-288688.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_5/regress/regress-577648-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 106 by philringnalda@gmail.com
*2011-01-14T17:47:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Places/1295016447.1295018567.5552.gz
Rev3 WINNT 6.1 places debug test jsreftest on 2011/01/14 06:47:27
s: talos-r3-w7-041

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-352885-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-469234.js | assertion count 3 is more than expected 0 assertions

---

## Comment 107 by philringnalda@gmail.com
*2011-01-14T18:54:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295028647.1295030697.1826.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/14 10:10:47
s: talos-r3-w7-045

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/extensions/11.6.1-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 108 by philringnalda@gmail.com
*2011-01-14T18:55:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Places/1295028657.1295030667.1719.gz
Rev3 WINNT 6.1 places debug test jsreftest on 2011/01/14 10:10:57
s: talos-r3-w7-046

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/eval/undeclared-name-in-nested-strict-eval.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-111557.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-313967-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-353079.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-474771.js | assertion count 3 is more than expected 0 assertions

---

## Comment 109 by dholbert@mozilla.com
*2011-01-14T21:05:24Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295036112.1295037686.6194.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/14 12:15:12

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/13.5.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 110 by philringnalda@gmail.com
*2011-01-14T22:30:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295041653.1295043315.3834.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/14 13:47:33
s: talos-r3-snow-006

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Date/regress-301738-02.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-461110.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/extensions/expclo2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 111 by dholbert@mozilla.com
*2011-01-14T23:31:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295044792.1295046799.21864.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/14 14:39:52
s: talos-r3-w7-052

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-178722.js | assertion count 3 is more than expected 0 assertions

---

## Comment 112 by dholbert@mozilla.com
*2011-01-15T00:40:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295049137.1295051215.12984.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/14 15:52:17
s: talos-r3-w7-045

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-416834.js | assertion count 3 is more than expected 0 assertions

---

## Comment 113 by philringnalda@gmail.com
*2011-01-15T01:09:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295051081.1295052720.20429.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/14 16:24:41
s: talos-r3-snow-006

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-317714-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 114 by philringnalda@gmail.com
*2011-01-15T17:08:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295107014.1295108964.21602.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/15 07:56:54
s: talos-r3-w7-032

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Array/15.4.4.11-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 115 by philringnalda@gmail.com
*2011-01-16T23:52:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295220105.1295221579.32417.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/16 15:21:45
s: talos-r3-snow-038

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-455758-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 116 by philringnalda@gmail.com
*2011-01-17T18:18:06Z*

*** Bug 626445 has been marked as a duplicate of this bug. ***

---

## Comment 117 by philringnalda@gmail.com
*2011-01-17T18:18:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295284022.1295285651.27482.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/17 09:07:02
s: talos-r3-snow-034

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/String/15.5.4.11-6.js | assertion count 3 is more than expected 0 assertions

---

## Comment 118 by philringnalda@gmail.com
*2011-01-17T21:46:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295297063.1295299052.23388.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/17 12:44:23
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-352649.js | assertion count 3 is more than expected 0 assertions

---

## Comment 119 by philringnalda@gmail.com
*2011-01-17T22:42:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295300168.1295302155.4350.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/17 13:36:08
s: talos-r3-w7-015

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_2/function/regexparg-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 120 by philringnalda@gmail.com
*2011-01-18T01:53:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295312911.1295315069.30893.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/17 17:08:31
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-465483.js | assertion count 3 is more than expected 0 assertions

---

## Comment 121 by philringnalda@gmail.com
*2011-01-18T01:59:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295313438.1295315411.32391.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/17 17:17:18
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/extensions/15.5.4.5-6.js | assertion count 3 is more than expected 0 assertions

---

## Comment 122 by philringnalda@gmail.com
*2011-01-18T02:52:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295317034.1295318582.14993.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/17 18:17:14
s: talos-r3-snow-006

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-420399.js | assertion count 3 is more than expected 0 assertions

---

## Comment 123 by philringnalda@gmail.com
*2011-01-18T04:58:18Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295324077.1295326350.18213.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/17 20:14:37
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Global/eval-native-callback-is-indirect.js | assertion count 3 is more than expected 0 assertions

---

## Comment 124 by philringnalda@gmail.com
*2011-01-18T22:41:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295387861.1295389903.20900.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/18 13:57:41
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-462292.js | assertion count 3 is more than expected 0 assertions

---

## Comment 125 by philringnalda@gmail.com
*2011-01-18T23:04:26Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295389636.1295391602.29538.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/18 14:27:16
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/extensions/10.1.3-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 126 by philringnalda@gmail.com
*2011-01-19T01:56:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295399757.1295401811.21476.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/18 17:15:57
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-480147.js | assertion count 3 is more than expected 0 assertions

---

## Comment 127 by philringnalda@gmail.com
*2011-01-19T03:45:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295405906.1295407841.20979.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/18 18:58:26
s: talos-r3-w7-015

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-317533.js | assertion count 3 is more than expected 0 assertions

---

## Comment 128 by philringnalda@gmail.com
*2011-01-19T04:59:40Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295409419.1295411433.7070.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/18 19:56:59
s: talos-r3-w7-014

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/assign-to-callee-name.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-039.js | assertion count 3 is more than expected 0 assertions

---

## Comment 129 by philringnalda@gmail.com
*2011-01-19T05:05:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295411313.1295413294.16075.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/18 20:28:33
s: talos-r3-w7-032

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Expressions/named-accessor-function.js | assertion count 3 is more than expected 0 assertions

---

## Comment 130 by philringnalda@gmail.com
*2011-01-19T06:52:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295417395.1295419416.9708.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/18 22:09:55
s: talos-r3-w7-019

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-465145.js | assertion count 3 is more than expected 0 assertions

---

## Comment 131 by philringnalda@gmail.com
*2011-01-19T08:14:43Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295422492.1295424514.32277.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/18 23:34:52
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_2/Exceptions/exception-004.js | assertion count 3 is more than expected 0 assertions

---

## Comment 132 by philringnalda@gmail.com
*2011-01-19T16:16:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295450800.1295452816.20457.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/19 07:26:40
s: talos-r3-w7-019

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/regress-350793-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-350704.js | assertion count 3 is more than expected 0 assertions

---

## Comment 133 by philringnalda@gmail.com
*2011-01-20T03:35:13Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295492621.1295494023.13241.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/19 19:03:41
s: talos-r3-snow-004

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Exceptions/regress-123002.js | assertion count 3 is more than expected 0 assertions

---

## Comment 134 by philringnalda@gmail.com
*2011-01-20T19:41:59Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295549437.1295551480.12717.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/20 10:50:37
s: talos-r3-w7-037

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-471373.js | assertion count 3 is more than expected 0 assertions

---

## Comment 135 by dholbert@mozilla.com
*2011-01-21T00:03:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295565309.1295567404.28803.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/20 15:15:09
s: talos-r3-w7-043
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_6/extensions/regress-455464-03.js | assertion count 3 is more than expected 0 assertions

---

## Comment 136 by philringnalda@gmail.com
*2011-01-21T02:41:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295574927.1295577170.12659.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/20 17:55:27
s: talos-r3-w7-045

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/RegExp/15.10.4.1-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 137 by philringnalda@gmail.com
*2011-01-21T07:14:51Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295591584.1295593616.25049.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/20 22:33:04
s: talos-r3-w7-015

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Expressions/11.2.2-5-n.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_4/Regress/function-003.js | assertion count 3 is more than expected 0 assertions

---

## Comment 138 by dholbert@mozilla.com
*2011-01-21T07:51:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295593794.1295595791.2853.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/20 23:09:54
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-248444.js | assertion count 3 is more than expected 0 assertions

---

## Comment 139 by jfkthame@gmail.com
*2011-01-21T09:39:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295600318.1295602378.2437.gz
s: talos-r3-w7-039
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-456477-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 140 by dholbert@mozilla.com
*2011-01-21T21:10:08Z*

(updating summary to hopefully make this more tbplbot-starable)

---

## Comment 141 by philringnalda@gmail.com
*2011-01-21T22:34:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295642830.1295644940.26907.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/21 12:47:10
s: talos-r3-w7-031

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/regress-345879-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 142 by philringnalda@gmail.com
*2011-01-21T22:36:05Z*

There's not much you can do to make it more starrable, because it can happen in any jsreftest, and some subset of reftests, and tbpl believes that test filenames are what identifies a bug.

---

## Comment 143 by philringnalda@gmail.com
*2011-01-21T22:53:41Z*

(Well, you could rewrite tbpl's filename recognition, to suggest this for every single jsreftest failure, which would be A Bad Thing.)

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295648093.1295650104.25181.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/21 14:14:53
s: talos-r3-w7-013

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-407323.js | assertion count 3 is more than expected 0 assertions

---

## Comment 144 by philringnalda@gmail.com
*2011-01-22T00:40:28Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295651295.1295653287.9980.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/21 15:08:15
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-398085-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 145 by philringnalda@gmail.com
*2011-01-22T00:42:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295654887.1295656608.29037.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/21 16:08:07
s: talos-r3-snow-041

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-465484.js | assertion count 3 is more than expected 0 assertions

---

## Comment 146 by philringnalda@gmail.com
*2011-01-22T08:33:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295669740.1295671217.13511.gz
Rev3 Fedora 12x64 tracemonkey debug test jsreftest on 2011/01/21 20:15:40
s: talos-r3-fed64-017

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/JSON/cyclic-stringify.js | assertion count 1 is more than expected 0 assertions

---

## Comment 147 by philringnalda@gmail.com
*2011-01-22T16:26:28Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295710100.1295712086.21267.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/22 07:28:20
s: talos-r3-w7-047

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-117.js | assertion count 3 is more than expected 0 assertions

---

## Comment 148 by philringnalda@gmail.com
*2011-01-24T17:55:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295888860.1295890870.6749.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/24 09:07:40
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-385133-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 149 by philringnalda@gmail.com
*2011-01-24T22:34:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295897033.1295899072.18303.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/24 11:23:53
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Object/object-toString-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 150 by philringnalda@gmail.com
*2011-01-24T23:10:06Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295908127.1295910166.13540.gzRev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/24 14:28:47
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Number/15.7.3.6-4.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-422592.js | assertion count 3 is more than expected 0 assertions

---

## Comment 151 by philringnalda@gmail.com
*2011-01-25T00:49:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295914581.1295916179.13642.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/24 16:16:21
s: talos-r3-snow-052

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XML/regress-376773.js | assertion count 3 is more than expected 0 assertions

---

## Comment 152 by philringnalda@gmail.com
*2011-01-25T01:00:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295914810.1295916796.16760.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/24 16:20:10
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_3/Script/delete-001.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-476655.js | assertion count 3 is more than expected 0 assertions

---

## Comment 153 by philringnalda@gmail.com
*2011-01-25T05:54:01Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295932134.1295934197.20441.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/24 21:08:54
s: talos-r3-w7-026

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-419803.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-465567-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 154 by dholbert@mozilla.com
*2011-01-25T17:13:01Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295972102.1295974088.2945.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/25 08:15:02
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/GetSet/regress-375976.js | assertion count 3 is more than expected 0 assertions

---

## Comment 155 by philringnalda@gmail.com
*2011-01-25T20:12:17Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295984470.1295985827.31633.gz
Rev3 Fedora 12x64 mozilla-central debug test jsreftest on 2011/01/25 11:41:10
s: talos-r3-fed64-032

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-243174.js | assertion count 3 is more than expected 0 assertions

---

## Comment 156 by philringnalda@gmail.com
*2011-01-25T21:04:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1295987343.1295988744.15231.gz
Rev3 Fedora 12x64 tracemonkey debug test jsreftest on 2011/01/25 12:29:03
s: talos-r3-fed64-036

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-469625-03.js | assertion count 3 is more than expected 0 assertions

---

## Comment 157 by philringnalda@gmail.com
*2011-01-26T00:35:24Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1295999524.1296001490.19047.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/25 15:52:04
s: talos-r3-w7-042

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Array/array-001.js | assertion count 3 is more than expected 0 assertions

---

## Comment 158 by philringnalda@gmail.com
*2011-01-26T01:27:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296001103.1296003193.27742.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/25 16:18:23
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Statements/switch-001.js | assertion count 3 is more than expected 0 assertions

---

## Comment 159 by philringnalda@gmail.com
*2011-01-26T02:22:43Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296005880.1296007450.19332.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/25 17:38:00
s: talos-r3-snow-040

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/regress-349851.js | assertion count 3 is more than expected 0 assertions

---

## Comment 160 by philringnalda@gmail.com
*2011-01-26T03:34:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296008162.1296010323.2457.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/25 18:16:02
s: talos-r3-w7-038

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-465483.js | assertion count 3 is more than expected 0 assertions

---

## Comment 161 by ehsan.akhgari@gmail.com
*2011-01-26T20:24:07Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296071034.1296073059.22934.gz

---

## Comment 162 by dholbert@mozilla.com
*2011-01-26T22:40:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296078605.1296080259.29024.gz

---

## Comment 163 by dholbert@mozilla.com
*2011-01-27T00:23:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296085211.1296086789.620.gz

---

## Comment 164 by philringnalda@gmail.com
*2011-01-28T00:00:26Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296170579.1296172571.10685.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/27 15:22:59
s: talos-r3-w7-050

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Array/regress-424954.js | assertion count 3 is more than expected 0 assertions

---

## Comment 165 by philringnalda@gmail.com
*2011-01-28T04:52:52Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296024953.1296027051.22344.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/25 22:55:53
s: talos-r3-w7-009

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-352873-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 166 by philringnalda@gmail.com
*2011-01-28T04:54:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296178775.1296180875.28085.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/01/27 17:39:35
s: talos-r3-w7-046

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-310993.js | assertion count 3 is more than expected 0 assertions

---

## Comment 167 by philringnalda@gmail.com
*2011-01-28T15:29:52Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296226269.1296228237.25106.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/28 06:51:09
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-309242.js | assertion count 3 is more than expected 0 assertions

---

## Comment 168 by dholbert@mozilla.com
*2011-01-28T23:06:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296253892.1296255461.17321.gz

---

## Comment 169 by philringnalda@gmail.com
*2011-01-29T03:42:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296270185.1296272177.24877.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/28 19:03:05
s: talos-r3-w7-029

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/String/regress-314890.js | assertion count 3 is more than expected 0 assertions

---

## Comment 170 by philringnalda@gmail.com
*2011-01-30T01:41:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296347210.1296349126.16989.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/29 16:26:50
s: talos-r3-w7-015

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-367501-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 171 by philringnalda@gmail.com
*2011-01-31T07:48:40Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296457954.1296459913.11922.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/01/30 23:12:34
s: talos-r3-w7-034

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Function/regress-292215.js | assertion count 3 is more than expected 0 assertions

---

## Comment 172 by philringnalda@gmail.com
*2011-01-31T18:50:51Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296496512.1296498056.27775.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/01/31 09:55:12
s: talos-r3-snow-016

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-361467.js | assertion count 3 is more than expected 0 assertions

---

## Comment 173 by philringnalda@gmail.com
*2011-01-31T21:55:41Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296508965.1296510626.28011.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/01/31 13:22:45
s: talos-r3-snow-028

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XML/regress-376773.js | assertion count 3 is more than expected 0 assertions

---

## Comment 174 by philringnalda@gmail.com
*2011-02-01T02:59:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296524188.1296526110.10784.gz
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test jsreftest on 2011/01/31 17:36:28
s: talos-r3-leopard-024

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-339685.js | assertion count 3 is more than expected 0 assertions

---

## Comment 175 by philringnalda@gmail.com
*2011-02-01T05:23:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296532508.1296536670.25585.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test reftest on 2011/01/31 19:55:08
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/reftest/tests/layout/reftests/font-matching/weightmapping-7.html | assertion count 3 is more than expected 0 assertions

---

## Comment 176 by philringnalda@gmail.com
*2011-02-01T22:34:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296597568.1296599198.21483.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/01 13:59:28
s: talos-r3-snow-027

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-82306.js | assertion count 3 is more than expected 0 assertions

---

## Comment 177 by philringnalda@gmail.com
*2011-02-02T00:37:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296602806.1296604800.12942.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/01 15:26:46
s: talos-r3-w7-031

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/extensions/regress-437288-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 178 by philringnalda@gmail.com
*2011-02-02T01:57:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296609887.1296611472.8649.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/01 17:24:47
s: talos-r3-snow-045

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/TypeConversion/9.3-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 179 by philringnalda@gmail.com
*2011-02-04T00:29:06Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1296775939.1296777606.1867.gz
Rev3 MacOSX Leopard 10.5.8 tracemonkey debug test jsreftest on 2011/02/03 15:32:19
s: talos-r3-leopard-033

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-338307.js | assertion count 3 is more than expected 0 assertions

---

## Comment 180 by philringnalda@gmail.com
*2011-02-04T16:15:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296833453.1296835444.15418.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/04 07:30:53
s: talos-r3-w7-007

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-341956-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 181 by philringnalda@gmail.com
*2011-02-04T18:27:27Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296841390.1296843368.16293.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/04 09:43:10
s: talos-r3-w7-052

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Array/regress-101964.js | assertion count 3 is more than expected 0 assertions

---

## Comment 182 by philringnalda@gmail.com
*2011-02-05T15:33:43Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296900492.1296902464.32736.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/05 02:08:12
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-108.js | assertion count 3 is more than expected 0 assertions

---

## Comment 183 by philringnalda@gmail.com
*2011-02-05T15:46:33Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296894519.1296895995.2956.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/05 00:28:39
s: talos-r3-snow-054

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/13.5.4.6.js | assertion count 3 is more than expected 0 assertions

---

## Comment 184 by philringnalda@gmail.com
*2011-02-06T23:41:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297032984.1297034900.26497.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/06 14:56:24
s: talos-r3-w7-050

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-363040-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 185 by philringnalda@gmail.com
*2011-02-07T08:11:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1297061602.1297063167.22431.gz
Rev3 MacOSX Snow Leopard 10.6.2 tryserver debug test jsreftest on 2011/02/06 22:53:22
s: talos-r3-snow-031

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/ExecutionContexts/10.1.3-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 186 by philringnalda@gmail.com
*2011-02-07T15:56:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297082729.1297084101.15983.gz
Rev3 Fedora 12x64 mozilla-central debug test jsreftest on 2011/02/07 04:45:29
s: talos-r3-fed64-027

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-349592.js | assertion count 3 is more than expected 0 assertions

---

## Comment 187 by philringnalda@gmail.com
*2011-02-07T23:34:03Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297117911.1297119535.1691.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/07 14:31:51
s: talos-r3-snow-035

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Object/regress-192105.js | assertion count 3 is more than expected 0 assertions

---

## Comment 188 by philringnalda@gmail.com
*2011-02-08T06:20:50Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297143433.1297145397.21466.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/07 21:37:13
s: talos-r3-w7-019

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-191.js | assertion count 3 is more than expected 0 assertions

---

## Comment 189 by philringnalda@gmail.com
*2011-02-08T23:09:13Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297204089.1297206136.4664.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/08 14:28:09
s: talos-r3-w7-022

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-354945-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 190 by philringnalda@gmail.com
*2011-02-09T00:24:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297208210.1297210368.26698.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/08 15:36:50
s: talos-r3-w7-036

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Statements/12.6.3-19.js | assertion count 3 is more than expected 0 assertions

---

## Comment 191 by philringnalda@gmail.com
*2011-02-09T02:49:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297217869.1297219510.4243.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/08 18:17:49
s: talos-r3-snow-046

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Exceptions/regress-58946.js | assertion count 3 is more than expected 0 assertions

---

## Comment 192 by philringnalda@gmail.com
*2011-02-10T03:13:55Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297303403.1297305077.7331.gz
Rev3 MacOSX Leopard 10.5.8 tracemonkey debug test jsreftest on 2011/02/09 18:03:23
s: talos-r3-leopard-020

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-416737-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 193 by philringnalda@gmail.com
*2011-02-10T03:22:41Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297303876.1297305927.11450.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/09 18:11:16
s: talos-r3-w7-019

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-127557.js | assertion count 3 is more than expected 0 assertions

---

## Comment 194 by philringnalda@gmail.com
*2011-02-10T03:33:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297306297.1297308380.21322.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/09 18:51:37
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Expressions/11.9.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 195 by dholbert@mozilla.com
*2011-02-10T07:56:05Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297322745.1297324347.19067.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/09 23:25:45
s: talos-r3-snow-035

---

## Comment 196 by dholbert@mozilla.com
*2011-02-11T17:17:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297441059.1297442991.8703.gz

---

## Comment 197 by dholbert@mozilla.com
*2011-02-11T17:29:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297442890.1297444813.17275.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297443404.1297444939.17784.gz

---

## Comment 198 by dholbert@mozilla.com
*2011-02-11T18:51:36Z*

I filed Bug 633559 on this issue happening during reftest (as opposed to jsreftest).  philor points out that Comment 59 & Comment 175 here were for reftest -- I copied those reports into the new bug.

---

## Comment 199 by jfkthame@gmail.com
*2011-02-11T22:28:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297461048.1297462654.30057.gz
s: talos-r3-snow-042
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/13.5.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 200 by philringnalda@gmail.com
*2011-02-11T23:57:07Z*

http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1297462574.1297463967.3334.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tryserver debug test jsreftest on 2011/02/11 14:16:14
s: talos-r3-snow-033

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/13.5.4.10.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/regress-185485.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-354945-02.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1297463842.1297465586.10774.gz&fulltext=1
Rev3 WINNT 6.1 tryserver debug test jsreftest on 2011/02/11 14:37:22
s: talos-r3-w7-019

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-315990.js | assertion count 3 is more than expected 0 assertions

---

## Comment 201 by philringnalda@gmail.com
*2011-02-12T04:20:51Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297482181.1297483921.29568.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/11 19:43:01
s: talos-r3-w7-039

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-334807-05.js | assertion count 3 is more than expected 0 assertions

---

## Comment 202 by philringnalda@gmail.com
*2011-02-12T23:36:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297550777.1297552699.14244.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/12 14:46:17
s: talos-r3-w7-016

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-351693.js | assertion count 3 is more than expected 0 assertions

---

## Comment 203 by philringnalda@gmail.com
*2011-02-14T05:42:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297659383.1297661054.11906.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/13 20:56:23
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-275378.js | assertion count 3 is more than expected 0 assertions

---

## Comment 204 by philringnalda@gmail.com
*2011-02-14T21:15:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297716311.1297717919.23957.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/14 12:45:11
s: talos-r3-snow-054

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Date/toJSON-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 205 by philringnalda@gmail.com
*2011-02-14T22:37:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297720222.1297722181.14103.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/14 13:50:22
s: talos-r3-w7-033

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Math/15.8.1.6-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 206 by philringnalda@gmail.com
*2011-02-14T22:42:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297721420.1297723045.18711.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/14 14:10:20
s: talos-r3-snow-003

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/13.5.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 207 by philringnalda@gmail.com
*2011-02-15T18:21:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297790089.1297792053.27989.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/15 09:14:49
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/eval/exhaustive-global-strictcaller-direct-normalcode.js | assertion count 3 is more than expected 0 assertions

---

## Comment 208 by ehsan.akhgari@gmail.com
*2011-02-15T19:27:59Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297796052.1297797683.19256.gz

---

## Comment 209 by ehsan.akhgari@gmail.com
*2011-02-15T19:43:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297796612.1297798268.21771.gz&fulltext=1#err0

---

## Comment 210 by philringnalda@gmail.com
*2011-02-15T21:03:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297801784.1297803489.11007.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/15 12:29:44
s: talos-r3-w7-007

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-410571.js | assertion count 3 is more than expected 0 assertions

---

## Comment 211 by philringnalda@gmail.com
*2011-02-16T05:46:40Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297833519.1297834843.8634.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/15 21:18:39
s: talos-r3-snow-029

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-6-of-8.js | assertion count 3 is more than expected 0 assertions

---

## Comment 212 by dholbert@mozilla.com
*2011-02-16T09:13:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297845600.1297846932.20030.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/16 00:40:00
s: talos-r3-snow-024

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_1/regress/function-001.js | assertion count 3 is more than expected 0 assertions

---

## Comment 213 by philringnalda@gmail.com
*2011-02-16T23:40:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297896439.1297897810.6074.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/16 14:47:19
s: talos-r3-snow-013

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-6-of-8.js | assertion count 3 is more than expected 0 assertions

---

## Comment 214 by cjones.bugs@gmail.com
*2011-02-17T00:28:35Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297900395.1297902139.22736.gz#err0

---

## Comment 215 by philringnalda@gmail.com
*2011-02-17T03:30:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297909939.1297911141.24933.gz
Rev3 Fedora 12x64 tracemonkey debug test jsreftest on 2011/02/16 18:32:19
s: talos-r3-fed64-015

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-479430-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 216 by philringnalda@gmail.com
*2011-02-17T03:32:03Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297908682.1297909995.20540.gz
Rev3 MacOSX Leopard 10.5.8 tracemonkey debug test jsreftest on 2011/02/16 18:11:22
s: talos-r3-leopard-029

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/unreachable-yield.js | assertion count 3 is more than expected 0 assertions

---

## Comment 217 by philringnalda@gmail.com
*2011-02-17T05:40:29Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297919237.1297920978.369.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/16 21:07:17
s: talos-r3-w7-029

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/extensions/regress-473040.js | assertion count 3 is more than expected 0 assertions

---

## Comment 218 by philringnalda@gmail.com
*2011-02-17T06:00:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297920153.1297921843.3399.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/16 21:22:33
s: talos-r3-w7-041

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/15.9.5.23-8.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-455605.js | assertion count 3 is more than expected 0 assertions

---

## Comment 219 by mak@mozilla.com
*2011-02-17T15:54:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297955648.1297957463.27901.gz

---

## Comment 220 by philringnalda@gmail.com
*2011-02-17T18:50:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297966960.1297968214.5014.gz&fulltext=1
Rev3 Fedora 12x64 mozilla-central debug test jsreftest on 2011/02/17 10:22:40
s: talos-r3-fed64-051

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-96526-001.js | assertion count 3 is more than expected 0 assertions

---

## Comment 221 by philringnalda@gmail.com
*2011-02-17T20:18:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297968612.1297970357.14014.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/17 10:50:12
s: talos-r3-w7-009

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Exceptions/regress-333728.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-361552.js | assertion count 3 is more than expected 0 assertions

---

## Comment 222 by philringnalda@gmail.com
*2011-02-17T20:23:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297971552.1297973270.25959.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/17 11:39:12
s: talos-r3-w7-009

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-351102-04.js | assertion count 3 is more than expected 0 assertions

---

## Comment 223 by philringnalda@gmail.com
*2011-02-17T21:01:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297974794.1297976089.4901.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/17 12:33:14
s: talos-r3-snow-003

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/FunctionObjects/15.3.4.js | assertion count 3 is more than expected 0 assertions

---

## Comment 224 by philringnalda@gmail.com
*2011-02-17T23:36:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297983330.1297985089.12410.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/17 14:55:30
s: talos-r3-w7-045

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-452703.js | assertion count 3 is more than expected 0 assertions

---

## Comment 225 by dholbert@mozilla.com
*2011-02-18T01:16:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297989248.1297990576.6544.gz

s: talos-r3-snow-033
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/dst-offset-caching-8-of-8.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/ExecutionContexts/10.1.3.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/String/15.5.3.1-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 226 by philringnalda@gmail.com
*2011-02-18T01:24:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1297987100.1297989073.31867.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/17 15:58:20
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-478205.js | assertion count 3 is more than expected 0 assertions

---

## Comment 227 by philringnalda@gmail.com
*2011-02-18T01:26:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297989954.1297991795.13207.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/17 16:45:54
s: talos-r3-w7-051

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-451946.js | assertion count 3 is more than expected 0 assertions

---

## Comment 228 by philringnalda@gmail.com
*2011-02-18T02:20:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1297993811.1297995020.28750.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/17 17:50:11
s: talos-r3-snow-053

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/GC/regress-278725.js | assertion count 3 is more than expected 0 assertions

---

## Comment 229 by philringnalda@gmail.com
*2011-02-18T04:27:33Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298000599.1298002252.26552.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/17 19:43:19
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/LexicalConventions/7.7.3-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 230 by philringnalda@gmail.com
*2011-02-18T06:03:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298007079.1298008739.18477.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/17 21:31:19
s: talos-r3-w7-014

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-372364.js | assertion count 3 is more than expected 0 assertions

---

## Comment 231 by philringnalda@gmail.com
*2011-02-18T07:36:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298011959.1298013589.4030.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/17 22:52:39
s: talos-r3-w7-042

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-079.js | assertion count 3 is more than expected 0 assertions

---

## Comment 232 by jfkthame@gmail.com
*2011-02-18T11:00:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298023580.1298025207.14984.gz
s: talos-r3-w7-025
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-475645-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 233 by philringnalda@gmail.com
*2011-02-18T22:14:52Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298062670.1298063922.14759.gz&fulltext=1
Rev3 Fedora 12x64 tracemonkey debug test jsreftest on 2011/02/18 12:57:50
s: talos-r3-fed64-014

REFTEST TEST-UNEXPECTED-FAIL | file:///home/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-455413.js | assertion count 3 is more than expected 0 assertions

---

## Comment 234 by philringnalda@gmail.com
*2011-02-18T22:16:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298065434.1298067123.27746.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/18 13:43:54
s: talos-r3-w7-028

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Exceptions/regress-95101.js | assertion count 3 is more than expected 0 assertions

---

## Comment 235 by philringnalda@gmail.com
*2011-02-18T22:38:15Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298066710.1298068040.31618.gz
Rev3 MacOSX Leopard 10.5.8 tracemonkey debug test jsreftest on 2011/02/18 14:05:10
s: talos-r3-leopard-051

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-478205.js | assertion count 3 is more than expected 0 assertions

---

## Comment 236 by ehsan.akhgari@gmail.com
*2011-02-19T04:43:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298088299.1298089973.20596.gz&fulltext=1

---

## Comment 237 by dholbert@mozilla.com
*2011-02-19T07:59:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298099565.1298101195.29824.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/18 23:12:45
	
s: talos-r3-w7-007
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/regress-208496-002.js | assertion count 3 is more than expected 0 assertions

---

## Comment 238 by philringnalda@gmail.com
*2011-02-19T08:30:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298100193.1298101387.30690.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/18 23:23:13
s: talos-r3-snow-015

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/extensions/regress-320854.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298095816.1298097471.16803.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/18 22:10:16
s: talos-r3-w7-050

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/regress-349283.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-404734.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298094441.1298095622.10104.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/18 21:47:21
s: talos-r3-snow-045

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/JSON/regress-458959.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298093656.1298095319.9036.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/18 21:34:16
s: talos-r3-w7-053

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/String/regress-56940-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/regress-350730.js | assertion count 3 is more than expected 0 assertions

---

## Comment 239 by m_kato@ga2.so-net.ne.jp
*2011-02-19T10:14:01Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298105919.1298107662.19587.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/19 00:58:39

---

## Comment 240 by mak@mozilla.com
*2011-02-19T13:36:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298120686.1298122356.21515.gz

---

## Comment 241 by philringnalda@gmail.com
*2011-02-20T09:35:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298192453.1298194157.23884.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/20 01:00:53
s: talos-r3-w7-020

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/LexicalConventions/7.4.3-6-n.js | assertion count 3 is more than expected 0 assertions

---

## Comment 242 by philringnalda@gmail.com
*2011-02-21T00:36:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298244946.1298246174.29763.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/20 15:35:46
s: talos-r3-snow-014

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/11.3.2.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298245415.1298247201.1093.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/20 15:43:35
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_5/regress/regress-600137.js | assertion count 3 is more than expected 0 assertions

---

## Comment 243 by philringnalda@gmail.com
*2011-02-21T02:16:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298241814.1298243548.19153.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/20 14:43:34
s: talos-r3-w7-011

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/eval/exhaustive-fun-strictcaller-direct-normalcode.js | assertion count 3 is more than expected 0 assertions

---

## Comment 244 by philringnalda@gmail.com
*2011-02-21T03:14:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298256686.1298257872.5089.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/20 18:51:26
s: talos-r3-snow-021

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Array/15.4.2.2-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 245 by philringnalda@gmail.com
*2011-02-21T03:20:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298256433.1298258162.6201.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/20 18:47:13
s: talos-r3-w7-047

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/15.9.4.2-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 246 by philringnalda@gmail.com
*2011-02-21T04:46:04Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298261972.1298263280.23666.gz&fulltext=1
Rev3 MacOSX Leopard 10.5.8 tracemonkey debug test jsreftest on 2011/02/20 20:19:32
s: talos-r3-leopard-048

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/GlobalObject/15.1.2.6.js | assertion count 3 is more than expected 0 assertions

---

## Comment 247 by philringnalda@gmail.com
*2011-02-21T05:15:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298263389.1298265045.30083.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/20 20:43:09
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/decompilation/regress-353146.js | assertion count 3 is more than expected 0 assertions

---

## Comment 248 by philringnalda@gmail.com
*2011-02-21T07:37:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298270266.1298271975.25132.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/20 22:37:46
s: talos-r3-w7-004

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-474771.js | assertion count 3 is more than expected 0 assertions

---

## Comment 249 by philringnalda@gmail.com
*2011-02-21T17:29:13Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1298306237.1298307464.10948.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 build-system debug test jsreftest on 2011/02/21 08:37:17
s: talos-r3-snow-045

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Date/15.9.1.1-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 250 by ehsan.akhgari@gmail.com
*2011-02-21T19:49:59Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298315417.1298316613.13359.gz&fulltext=1

---

## Comment 251 by joe@drew.ca
*2011-02-21T22:56:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298326428.1298328077.26110.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298325252.1298326493.19257.gz

Two on one push! :(

---

## Comment 252 by jfkthame@gmail.com
*2011-02-22T17:35:19Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298393411.1298395201.24640.gz
Two for the price of one, again:
s: talos-r3-w7-023
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-354541-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-160.js | assertion count 3 is more than expected 0 assertions

---

## Comment 253 by philringnalda@gmail.com
*2011-02-22T19:01:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298399328.1298401018.16898.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/22 10:28:48
s: talos-r3-w7-023

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-225831.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-472528-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/decompilation/regress-351336.js | assertion count 3 is more than expected 0 assertions

---

## Comment 254 by philringnalda@gmail.com
*2011-02-22T20:13:17Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298403658.1298405350.2421.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/22 11:40:58
s: talos-r3-w7-028

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/LexicalConventions/7.3-6.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-367501-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 255 by philringnalda@gmail.com
*2011-02-23T06:10:33Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298439547.1298441197.21351.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/22 21:39:07
s: talos-r3-w7-045

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-452178.js | assertion count 3 is more than expected 0 assertions

---

## Comment 256 by philringnalda@gmail.com
*2011-02-23T06:36:29Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298440096.1298441365.21812.gz&fulltext=1
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test jsreftest on 2011/02/22 21:48:16
s: talos-r3-leopard-023

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-481516.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298440929.1298442641.28543.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/22 22:02:09
s: talos-r3-w7-030

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/order-of-operation.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/decompilation/regress-346642-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 257 by philringnalda@gmail.com
*2011-02-23T08:24:22Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298447508.1298449171.26065.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/22 23:51:48
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_6/Array/filter.js | assertion count 3 is more than expected 0 assertions

---

## Comment 258 by philringnalda@gmail.com
*2011-02-23T09:36:27Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298451181.1298452513.8176.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/23 00:53:01
s: talos-r3-snow-045

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Date/15.9.3.2-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 259 by philringnalda@gmail.com
*2011-02-23T09:43:27Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298451863.1298453712.15085.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/23 01:04:23
s: talos-r3-w7-016

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-470300-02.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-472450-02.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-099-a.js | assertion count 3 is more than expected 0 assertions

---

## Comment 260 by jfkthame@gmail.com
*2011-02-23T10:19:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298454215.1298455865.27972.gz

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298453457.1298454742.21516.gz

---

## Comment 261 by jfkthame@gmail.com
*2011-02-23T11:47:36Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298459117.1298460347.16739.gz
s: talos-r3-snow-027
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/Date/15.9.4.2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 262 by jfkthame@gmail.com
*2011-02-23T11:52:36Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298459816.1298461480.22465.gz
s: talos-r3-w7-029
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_5/regress/regress-569464.js | assertion count 3 is more than expected 0 assertions

---

## Comment 263 by philringnalda@gmail.com
*2011-02-23T17:16:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298457561.1298459222.10575.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/23 02:39:21
s: talos-r3-w7-049

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-483103.js | assertion count 3 is more than expected 0 assertions

---

## Comment 264 by philringnalda@gmail.com
*2011-02-23T17:32:17Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298480715.1298481925.17616.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/23 09:05:15
s: talos-r3-snow-051

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Array/15.4-1.js | assertion count 3 is more than expected 0 assertions

---

## Comment 265 by philringnalda@gmail.com
*2011-02-23T17:59:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298481560.1298483305.23081.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/23 09:19:20
s: talos-r3-w7-034

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-170193.js | assertion count 3 is more than expected 0 assertions

---

## Comment 266 by jfkthame@gmail.com
*2011-02-23T18:32:14Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298483678.1298485331.31998.gz
s: talos-r3-w7-021
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-327608.js | assertion count 3 is more than expected 0 assertions

---

## Comment 267 by dbaron@dbaron.org
*2011-02-23T22:46:33Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298496992.1298498719.29777.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest

s: talos-r3-w7-025
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-156354.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/extensions/regress-452498-224.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_5/regress/regress-598176.js | assertion count 3 is more than expected 0 assertions

---

## Comment 268 by ehsan.akhgari@gmail.com
*2011-02-24T00:51:39Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298506213.1298507861.5533.gz&fulltext=1#err0

---

## Comment 269 by philringnalda@gmail.com
*2011-02-24T04:50:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298517856.1298519508.19969.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/23 19:24:16
s: talos-r3-w7-045

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-465241.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298520879.1298522528.31113.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/23 20:14:39
s: talos-r3-w7-013

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-453747.js | assertion count 3 is more than expected 0 assertions

---

## Comment 270 by philringnalda@gmail.com
*2011-02-24T05:01:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1298518779.1298520429.23518.gz&fulltext=1
Rev3 WINNT 6.1 tryserver debug test jsreftest on 2011/02/23 19:39:39
s: talos-r3-w7-024

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/strict/10.4.3.js | assertion count 3 is more than expected 0 assertions

---

## Comment 271 by philringnalda@gmail.com
*2011-02-24T05:42:52Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298522659.1298524299.5771.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/23 20:44:19
s: talos-r3-w7-005

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/genexps/regress-384991.js | assertion count 3 is more than expected 0 assertions

---

## Comment 272 by philringnalda@gmail.com
*2011-02-24T15:43:59Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298534550.1298536183.16454.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/24 00:02:30
s: talos-r3-w7-035

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/extensions/regress-385729.js | assertion count 3 is more than expected 0 assertions

---

## Comment 273 by philringnalda@gmail.com
*2011-02-24T19:50:17Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298574022.1298575267.31504.gz&fulltext=1
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/24 11:00:22
s: talos-r3-snow-012

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XML/13.4.4.21.js | assertion count 3 is more than expected 0 assertions

---

## Comment 274 by philringnalda@gmail.com
*2011-02-24T21:46:41Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298579892.1298581591.28021.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/24 12:38:12
s: talos-r3-w7-016

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Statements/regress-83532-002.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-464334.js | assertion count 3 is more than expected 0 assertions

---

## Comment 275 by philringnalda@gmail.com
*2011-02-24T23:12:47Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298587038.1298588824.28330.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/24 14:37:18
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/RegExp/regress-225343.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Exceptions/regress-342359.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/jit/regress-462459-07.js | assertion count 3 is more than expected 0 assertions

---

## Comment 276 by philringnalda@gmail.com
*2011-02-24T23:14:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298586672.1298588533.26892.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/24 14:31:12
s: talos-r3-w7-043

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-119.js | assertion count 3 is more than expected 0 assertions

---

## Comment 277 by philringnalda@gmail.com
*2011-02-25T03:49:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298601823.1298603458.23409.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/24 18:43:43
s: talos-r3-w7-027

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-454981.js | assertion count 3 is more than expected 0 assertions

---

## Comment 278 by philringnalda@gmail.com
*2011-02-25T05:36:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298610302.1298611444.23035.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/24 21:05:02
s: talos-r3-snow-028

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=e4x/XMLList/regress-373072.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298609530.1298611281.22469.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/24 20:52:10
s: talos-r3-w7-021

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_5/extensions/typedarray.js | assertion count 3 is more than expected 0 assertions

---

## Comment 279 by philringnalda@gmail.com
*2011-02-25T05:45:13Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298610638.1298612289.26493.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/24 21:10:38
s: talos-r3-w7-006

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_3/Expressions/11.7.2-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 280 by dbaron@dbaron.org
*2011-02-25T20:15:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298662492.1298663709.9781.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/GC/regress-341675.js | assertion count 3 is more than expected 0 assertions

---

## Comment 281 by robert.strong.bugs@gmail.com
*2011-02-25T20:40:55Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298664310.1298666017.19696.gz&fulltext=1
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/25 12:05:10

STATUS: Allow function Error(){} for the love of Pete
REFTEST TEST-PASS | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Error/regress-412324.js | Allow function Error(){} for the love of Pete  item 1
REFTEST INFO | Loading a blank page
++DOMWINDOW == 89 (0E76C1B0) [serial = 3331] [outer = 08324498]
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Error/regress-412324.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-START | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Error/regress-465377.js

---

## Comment 282 by philringnalda@gmail.com
*2011-02-27T20:02:18Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298824333.1298826027.25374.gz

---

## Comment 283 by philringnalda@gmail.com
*2011-02-27T20:03:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298835151.1298836794.971.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/27 11:32:31
s: talos-r3-w7-047

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/regress-349012-04.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-453492.js | assertion count 3 is more than expected 0 assertions

---

## Comment 284 by jfkthame@gmail.com
*2011-02-28T13:57:10Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298896667.1298898342.4527.gz
s: talos-r3-w7-036
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-464096.js | assertion count 3 is more than expected 0 assertions

---

## Comment 285 by philringnalda@gmail.com
*2011-02-28T23:11:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298932324.1298934041.31133.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/28 14:32:04
s: talos-r3-w7-018

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-478205.js | assertion count 3 is more than expected 0 assertions

---

## Comment 286 by philringnalda@gmail.com
*2011-02-28T23:51:08Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298933013.1298934716.2594.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/28 14:43:33
s: talos-r3-w7-033

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Scope/scope-004.js | assertion count 3 is more than expected 0 assertions

---

## Comment 287 by philringnalda@gmail.com
*2011-03-01T00:29:18Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298936559.1298938268.26209.gz
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/02/28 15:42:39
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/regress/regress-355832-02.js | assertion count 3 is more than expected 0 assertions

---

## Comment 288 by philringnalda@gmail.com
*2011-03-01T01:09:49Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298938268.1298939715.3283.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/28 16:11:08
s: talos-r3-snow-019

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-96526-001.js | assertion count 3 is more than expected 0 assertions


http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298937465.1298939214.32324.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/28 15:57:45
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-290656.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-406769.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-469547.js | assertion count 3 is more than expected 0 assertions

---

## Comment 289 by philringnalda@gmail.com
*2011-03-01T01:11:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298939280.1298941468.14125.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/28 16:28:00
s: talos-r3-w7-049

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/block/regress-343765.js | assertion count 3 is more than expected 0 assertions

---

## Comment 290 by philringnalda@gmail.com
*2011-03-01T01:46:09Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298941717.1298943510.26542.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/28 17:08:37
s: talos-r3-w7-016

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_4/Regress/toString-001-n.js | assertion count 3 is more than expected 0 assertions

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1298942441.1298943608.26843.gz
Rev3 MacOSX Snow Leopard 10.6.2 tracemonkey debug test jsreftest on 2011/02/28 17:20:41
s: talos-r3-snow-052

REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Expressions/11.10-2.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-349633.js | assertion count 3 is more than expected 0 assertions

---

## Comment 291 by philringnalda@gmail.com
*2011-03-01T03:25:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298947705.1298949449.28812.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/02/28 18:48:25
s: talos-r3-w7-017

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-467495-06.js | assertion count 3 is more than expected 0 assertions

---

## Comment 292 by m_kato@ga2.so-net.ne.jp
*2011-03-01T06:00:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298957615.1298958768.14916.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/02/28 21:33:35

s: talos-r3-snow-020
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/String/regress-305064.js | assertion count 3 is more than expected 0 assertions

---

## Comment 293 by jfkthame@gmail.com
*2011-03-01T12:54:24Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298963942.1298965693.18738.gz
s: talos-r3-w7-049
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-211590.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_6/extensions/regress-475144.js | assertion count 3 is more than expected 0 assertions

---

## Comment 294 by jfkthame@gmail.com
*2011-03-01T12:56:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1298968690.1298970373.10985.gz
s: talos-r3-w7-025

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_3/Script/in-001.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-356693.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/jit/regress-462459-11.js | assertion count 3 is more than expected 0 assertions

---

## Comment 295 by ehsan.akhgari@gmail.com
*2011-03-02T03:14:40Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299033436.1299035383.24966.gz

---

## Comment 296 by philringnalda@gmail.com
*2011-03-02T04:45:38Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299037565.1299039546.18073.gz

---

## Comment 297 by philringnalda@gmail.com
*2011-03-02T05:42:46Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299042652.1299044314.14361.gz

---

## Comment 298 by philringnalda@gmail.com
*2011-03-02T22:49:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299104055.1299105268.635.gz&fulltext=1

---

## Comment 299 by philringnalda@gmail.com
*2011-03-02T22:58:40Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299103638.1299105997.4326.gz

---

## Comment 300 by ehsan.akhgari@gmail.com
*2011-03-02T23:02:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299104557.1299106332.5812.gz

---

## Comment 301 by ehsan.akhgari@gmail.com
*2011-03-03T01:39:01Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299113907.1299115801.17548.gz

---

## Comment 302 by philringnalda@gmail.com
*2011-03-03T06:06:10Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299085560.1299086856.26180.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299129866.1299131070.19532.gz&fulltext=1

---

## Comment 303 by philringnalda@gmail.com
*2011-03-03T06:15:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299130679.1299132415.25206.gz&fulltext=1

---

## Comment 304 by philringnalda@gmail.com
*2011-03-03T07:00:42Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299133245.1299135014.3555.gz&fulltext=1

---

## Comment 305 by philringnalda@gmail.com
*2011-03-03T07:11:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1299089616.1299091524.22772.gz&fulltext=1

---

## Comment 306 by dbaron@dbaron.org
*2011-03-03T08:29:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299138617.1299139732.22369.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest
s: talos-r3-snow-037
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma/Array/15.4-2.js | assertion count 3 is more than expected 0 assertions

---

## Comment 307 by mak@mozilla.com
*2011-03-03T14:13:21Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299159267.1299160956.27104.gz

s: talos-r3-w7-043
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=ecma_5/eval/exhaustive-fun-normalcaller-indirect-strictcode.js | assertion count 3 is more than expected 0 assertions

---

## Comment 308 by philringnalda@gmail.com
*2011-03-04T03:15:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299190045.1299191273.23302.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299205777.1299207160.28553.gz

---

## Comment 309 by josh@joshmatthews.net
*2011-03-04T17:34:05Z*

I've kicked off a try build with khuey's patch to use the better deadlock detector, and I'm going to keep prodding it until this is reproduced.  Hopefully we'll get better stacks out of it.

http://tbpl.mozilla.org/?tree=MozillaTry&pusher=josh@joshmatthews.net&rev=bd759b8fe90b

---

## Comment 310 by josh@joshmatthews.net
*2011-03-05T00:23:33Z*

Well, we got a failure but it didn't involve anything in netwerk.  I've fired off another try build with a rebased patch from bug 493080 to get more information (I've also enabled stack walking on all platforms; previously we were only getting them on Mac builds).

http://tbpl.mozilla.org/?tree=MozillaTry&pusher=josh@joshmatthews.net&rev=2413d7753378

---

## Comment 311 by josh@joshmatthews.net
*2011-03-05T00:38:14Z*

Just kidding, this is the try push that will hopefully work:

http://tbpl.mozilla.org/?tree=MozillaTry&pusher=josh@joshmatthews.net&rev=cf6ecfbf9926

---

## Comment 312 by philringnalda@gmail.com
*2011-03-05T04:56:24Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Birch/1299271808.1299273523.5401.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Birch/1299220387.1299222105.20400.gz

---

## Comment 313 by philringnalda@gmail.com
*2011-03-05T05:06:50Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1299299962.1299301099.21147.gz

---

## Comment 314 by philringnalda@gmail.com
*2011-03-05T22:45:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1299313092.1299314838.7222.gz

---

## Comment 315 by philringnalda@gmail.com
*2011-03-07T07:24:10Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299375549.1299377216.28815.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299480658.1299482301.21374.gz

---

## Comment 316 by m_kato@ga2.so-net.ne.jp
*2011-03-07T13:31:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1299487996.1299489886.19360.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1299486635.1299487774.10067.gz

---

## Comment 317 by ted@mielczarek.org
*2011-03-07T15:53:33Z*

*** Bug 632297 has been marked as a duplicate of this bug. ***

---

## Comment 318 by ted@mielczarek.org
*2011-03-07T15:58:58Z*

*** Bug 624854 has been marked as a duplicate of this bug. ***

---

## Comment 319 by ted@mielczarek.org
*2011-03-07T15:59:10Z*

*** Bug 624853 has been marked as a duplicate of this bug. ***

---

## Comment 320 by ted@mielczarek.org
*2011-03-07T15:59:32Z*

*** Bug 614735 has been marked as a duplicate of this bug. ***

---

## Comment 321 by ted@mielczarek.org
*2011-03-07T16:00:13Z*

*** Bug 570780 has been marked as a duplicate of this bug. ***

---

## Comment 322 by philringnalda@gmail.com
*2011-03-07T19:39:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Birch/1299523481.1299524713.26911.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Birch/1299520110.1299521395.13928.gz

---

## Comment 323 by philringnalda@gmail.com
*2011-03-08T01:39:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Services-Central/1299542627.1299544284.6294.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Services-Central/1299545037.1299546711.17778.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299546570.1299547792.22856.gz

---

## Comment 324 by philringnalda@gmail.com
*2011-03-08T05:05:06Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299551029.1299552195.11355.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299558361.1299559511.11105.gz&fulltext=1

---

## Comment 325 by m_kato@ga2.so-net.ne.jp
*2011-03-08T05:11:25Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299558711.1299560433.14676.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299551879.1299553645.17708.gz

---

## Comment 326 by philringnalda@gmail.com
*2011-03-08T07:14:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Build-System/1299565997.1299567824.11423.gz&fulltext=1

---

## Comment 327 by philringnalda@gmail.com
*2011-03-08T15:33:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299570658.1299572327.27889.gz

---

## Comment 328 by philringnalda@gmail.com
*2011-03-08T21:32:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299617568.1299619281.21114.gz

---

## Comment 329 by philringnalda@gmail.com
*2011-03-09T00:48:57Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299625065.1299626321.16828.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299628926.1299630667.1467.gz

---

## Comment 330 by philringnalda@gmail.com
*2011-03-09T07:34:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299648912.1299650086.12068.gz
http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299649399.1299651055.16253.gz

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299652256.1299654095.28616.gz&fulltext=1
Rev3 WINNT 6.1 tracemonkey debug test jsreftest on 2011/03/08 22:30:56
s: talos-r3-w7-020

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_3/regress/function-002.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-450833.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/decompilation/regress-352415.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-455982-01.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_1/regress/regress-452498-129.js | assertion count 3 is more than expected 0 assertions

---

## Comment 331 by philringnalda@gmail.com
*2011-03-10T00:47:58Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299716076.1299717800.31686.gz

---

## Comment 332 by philringnalda@gmail.com
*2011-03-10T01:54:14Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299721429.1299719829.8572.gz

---

## Comment 333 by philringnalda@gmail.com
*2011-03-10T06:20:36Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299666934.1299668662.19923.gz
http://tinderbox.mozilla.org/addnote.cgi?log=TraceMonkey/1299722621.1299724334.26840.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299724166.1299725948.32509.gz
http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299728395.1299726667.3408.gz

---

## Comment 334 by philringnalda@gmail.com
*2011-03-11T02:46:40Z*

http://tinderbox.mozilla.org/showlog.cgi?log=TraceMonkey/1299808980.1299810666.32021.gz

---

## Comment 335 by cjones.bugs@gmail.com
*2011-03-11T09:01:53Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299832152.1299833369.15862.gz

---

## Comment 336 by dbaron@dbaron.org
*2011-03-11T21:19:16Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Birch/1299817460.1299818698.27229.gz

---

## Comment 337 by philringnalda@gmail.com
*2011-03-12T04:16:12Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1299901300.1299902949.12035.gz

---

## Comment 338 by philringnalda@gmail.com
*2011-03-14T02:48:58Z*

Oh, and the frequency of this hasn't changed at all, I just got tired of the copy-paste, so I've pretty much stopped. Just assume there's six or eight or ten or twelve or twenty a day, every day.

---

## Comment 339 by ehsan.akhgari@gmail.com
*2011-03-14T16:49:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1300117169.1300118889.3074.gz

---

## Comment 340 by ehsan.akhgari@gmail.com
*2011-03-14T16:54:23Z*

Josh, did you get any results from your attempt in comment 309?

---

## Comment 341 by josh@joshmatthews.net
*2011-03-14T17:20:43Z*

Nope. I ran 30 jsreftest runs with both xpcom and netwerk synchronization rewritten to use the new deadlock detector, and had 30 green runs.  I'm now looking at the stacks that show up in existing failing MacOS test runs to see if I can figure out the deadlock that's being detected.

---

## Comment 342 by ehsan.akhgari@gmail.com
*2011-03-14T19:06:43Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1300127351.1300129010.18177.gz

---

## Comment 343 by ehsan.akhgari@gmail.com
*2011-03-14T20:02:04Z*

I'm suspecting that the deadlock detection code might be at fault here.  Take a look at these backtraces for example: http://pastebin.mozilla.org/1161844

The first lock type is a monitor and the second one is a regular lock, but note how in the assertion message, they're both denoted as regular locks.

Also, the deadlock detection algorithm isn't straightforward to understand.  I'm CCing bent and sdwilsh who probably know this algorithm way better.

---

## Comment 344 by sdwilsh@forerunnerdesigns.com
*2011-03-14T20:06:11Z*

(In reply to comment #343)
> I'm suspecting that the deadlock detection code might be at fault here.  Take a
> look at these backtraces for example: http://pastebin.mozilla.org/1161844
> 
> The first lock type is a monitor and the second one is a regular lock, but note
> how in the assertion message, they're both denoted as regular locks.
> 
> Also, the deadlock detection algorithm isn't straightforward to understand. 
> I'm CCing bent and sdwilsh who probably know this algorithm way better.
cjones is the expert there, although he'll likely say to switch to the newer Mutex stuff which has a much better deadlock detector.

---

## Comment 345 by ehsan.akhgari@gmail.com
*2011-03-15T01:42:56Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1300149379.1300151044.8769.gz

---

## Comment 346 by ehsan.akhgari@gmail.com
*2011-03-15T01:43:29Z*

(In reply to comment #344)
> (In reply to comment #343)
> > I'm suspecting that the deadlock detection code might be at fault here.  Take a
> > look at these backtraces for example: http://pastebin.mozilla.org/1161844
> > 
> > The first lock type is a monitor and the second one is a regular lock, but note
> > how in the assertion message, they're both denoted as regular locks.
> > 
> > Also, the deadlock detection algorithm isn't straightforward to understand. 
> > I'm CCing bent and sdwilsh who probably know this algorithm way better.
> cjones is the expert there, although he'll likely say to switch to the newer
> Mutex stuff which has a much better deadlock detector.

Is that easy to do?  Any pointers on how to get started there?

---

## Comment 347 by sdwilsh@forerunnerdesigns.com
*2011-03-15T02:16:55Z*

(In reply to comment #346)
> Is that easy to do?  Any pointers on how to get started there?
There is pretty much a 1:1 mapping from the old nsAutoLock to the new MutexAutoLock, Mutex maps well to PR_Lock, etc.  Mutex.h is a pretty simple read, FWIW.

---

## Comment 348 by khuey@kylehuey.com
*2011-03-15T02:20:10Z*

Switching to the new deadlock detector is what jdm and I tried without success.  Our latest idea was to instrument nspr to keep track of what locks are held.

---

## Comment 349 by josh@joshmatthews.net
*2011-03-15T03:36:54Z*

Granted, each deadlock detector (the old nsAutoLock one and the new Mutex one) only works with locks of a similar type.  I have only attempted try runs that convert xpcom/ and netwerk/ to the new detector; it's conceivable that if this is a real deadlock being detected, it could involve a lock outside of these directories.

---

## Comment 350 by josh@joshmatthews.net
*2011-03-15T04:38:20Z*

For anyone who wants to keep trying the new deadlock detector, the easiest way is to rebase the patches from the bugs blocking bug 486606 and run jsreftests on try.  I don't know if I have the time to keep doing this right now; school is being mean to me this week.  If anyone else does pick this up, talk to me for properly rebased xpcom patches that don't cause instant crashes on try.

---

## Comment 351 by ehsan.akhgari@gmail.com
*2011-03-15T05:00:35Z*

(In reply to comment #349)
> Granted, each deadlock detector (the old nsAutoLock one and the new Mutex one)
> only works with locks of a similar type.  I have only attempted try runs that
> convert xpcom/ and netwerk/ to the new detector; it's conceivable that if this
> is a real deadlock being detected, it could involve a lock outside of these
> directories.

What was the reason that your and Kyle's experiment failed?  Also, judging from your first sentence, the nsAutoLock way of deadlock detection seems broken as it thinks that all locks are equal (without taking into account that some locks are more equal).

If I were a betting man, I'd bet that this is a bug in our deadlock detection code, since there is no way that we wouldn't hit this deadlock for real in our test suite by now, given the frequency that we detect potential deadlocks...

---

## Comment 352 by josh@joshmatthews.net
*2011-03-15T05:47:37Z*

When I say "locks of a similar type", what I mean is that the old detector can only detect deadlocks that involve the use of nsAutoLock/nsAutoMonitor/what have you.  Similarly, the new detector only detects deadlocks that involve Mutex/Monitor, etc.  The reason the experiment failed (ie. no similar deadlock detected after converting a reasonable subset of suspect locks to the new format) can either be chalked up to
a) no deadlock exists, and the old detector is just triggering a false-positive
b) the potential deadlock detected involves locks outside of netwerk and xpcom, and therefore can't be picked up by the new detector without further rewriting.

As to your comment about some locks being more equal, I don't know what you mean by that.  Furthermore, the deadlock detection code is not necessarily "buggy", per se, it is simply able to report false positives.  The new detector is capable of doing the same, according to cjones.

---

## Comment 353 by ehsan.akhgari@gmail.com
*2011-03-16T20:45:36Z*

(In reply to comment #352)
> When I say "locks of a similar type", what I mean is that the old detector can
> only detect deadlocks that involve the use of nsAutoLock/nsAutoMonitor/what
> have you.  Similarly, the new detector only detects deadlocks that involve
> Mutex/Monitor, etc.  The reason the experiment failed (ie. no similar deadlock
> detected after converting a reasonable subset of suspect locks to the new
> format) can either be chalked up to
> a) no deadlock exists, and the old detector is just triggering a false-positive
> b) the potential deadlock detected involves locks outside of netwerk and xpcom,
> and therefore can't be picked up by the new detector without further rewriting.

I thought that you meant that the old deadlock detector can't detect deadlocks between an nsAutoLock and an nsAutoMonitor, for example (IOW, I thought that you meant that it can only detect deadlocks between two nsAutoLock's, for example).  So my comment about some locks being more equal can be ignored.

> As to your comment about some locks being more equal, I don't know what you
> mean by that.  Furthermore, the deadlock detection code is not necessarily
> "buggy", per se, it is simply able to report false positives.  The new detector
> is capable of doing the same, according to cjones.

Well, so we're dealing with a situation where we might detect a failure scenario, which might be a false-positive, and we're asserting that should not happen (even though that we know that it's bound to happen).  If my understand is correct, using NS_ERROR here <http://mxr.mozilla.org/mozilla-central/source/xpcom/glue/nsAutoLock.cpp#318> is incorrect, and we should just change that to NS_WARNING.  Do you agree?

---

## Comment 354 by ehsan.akhgari@gmail.com
*2011-03-21T20:00:07Z*

Created attachment 520722
Use a warning for potential deadlocks detected

---

## Comment 355 by dbaron@dbaron.org
*2011-03-23T21:01:23Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1300910742.1300912705.9397.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest [testfailed]
s: talos-r3-w7-006
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/extensions/regress-366288.js | assertion count 3 is more than expected 0 assertions

---

## Comment 356 by dbaron@dbaron.org
*2011-03-24T01:08:03Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1300926774.1300928560.16180.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-281606.js | assertion count 3 is more than expected 0 assertions

---

## Comment 357 by dbaron@dbaron.org
*2011-03-24T15:32:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1300978449.1300980254.32391.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-466787.js | assertion count 3 is more than expected 0 assertions

---

## Comment 358 by ehsan.akhgari@gmail.com
*2011-03-25T00:00:08Z*

bent: ping?

---

## Comment 359 by bent.mozilla@gmail.com
*2011-03-25T04:40:18Z*

Comment on attachment 520722
Use a warning for potential deadlocks detected

No, I don't think this is a good idea. Potential deadlocks should definitely cause loud errors.

Do we not have any idea why this is happening?

---

## Comment 360 by dbaron@dbaron.org
*2011-03-25T20:06:03Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301081292.1301083074.13195.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-406769.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/Regress/regress-96128-n.js | assertion count 3 is more than expected 0 assertions

---

## Comment 361 by cjones.bugs@gmail.com
*2011-03-25T20:07:41Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301081292.1301083074.13195.gz

---

## Comment 362 by cjones.bugs@gmail.com
*2011-03-25T21:07:16Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301085033.1301086823.31232.gz

---

## Comment 363 by ehsan.akhgari@gmail.com
*2011-03-25T23:20:43Z*

(In reply to comment #359)
> Comment on attachment 520722
>   --> https://bugzilla.mozilla.org/attachment.cgi?id=520722
> Use a warning for potential deadlocks detected
> 
> No, I don't think this is a good idea. Potential deadlocks should definitely
> cause loud errors.
> 
> Do we not have any idea why this is happening?

No.  Is there any debug information which we can dump out if this happens which could help us in determining the cause?

---

## Comment 364 by dbaron@dbaron.org
*2011-03-25T23:27:20Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301093456.1301095289.4806.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest

REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/extensions/regress-346642-02.js | assertion count 3 is more than expected 0 assertions
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_7/geniter/regress-466206.js | assertion count 3 is more than expected 0 assertions

---

## Comment 365 by dbaron@dbaron.org
*2011-03-25T23:50:16Z*

I just read through a bit of code, and I have a theory -- the problem could be that callers are using PR_NewLock/PR_DestroyLock directly rather than nsAutoLock::NewLock / nsAutoLock::DestroyLock, and then we end up with address replay of lock addresses.

I think we should:
 * ensure NewLock and DestroyLock are inlined at least in non-DEBUG
 * use them much more thoroughly, and in this case most importantly in nsThread::nsThread and nsThread::~nsThread.

I'll give that a try in a sec.

---

## Comment 366 by dbaron@dbaron.org
*2011-03-26T02:01:19Z*

Created attachment 522050
patch 1: inline the lock/monitor creation/destruction methods

---

## Comment 367 by dbaron@dbaron.org
*2011-03-26T02:02:03Z*

Created attachment 522051
patch 2: initialize statics in OnSemaphoreCreated too

Otherwise we miss the first locks created (and assert in patch 4)

---

## Comment 368 by dbaron@dbaron.org
*2011-03-26T02:03:05Z*

Created attachment 522052
patch 3: fix all the callers

boring; should not change anything in non-DEBUG

---

## Comment 369 by dbaron@dbaron.org
*2011-03-26T02:03:33Z*

Created attachment 522053
patch 4: assert that callers follow the contract

---

## Comment 370 by dbaron@dbaron.org
*2011-03-26T02:11:57Z*

This should also have the benefit of reducing the (rather bad) memory bloat in DEBUG builds of the deadlock detection data structures.

That said, I filed bug 645263 on other problems with our deadlock detection.

---

## Comment 371 by dbaron@dbaron.org
*2011-03-26T04:16:56Z*

Created attachment 522066
patch 3: fix all the callers

tryserver pointed out that I missed one

---

## Comment 372 by josh@joshmatthews.net
*2011-03-26T18:23:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301159976.1301163443.529.gz

TEST-UNEXPECTED-FAIL | c:\talos-slave\test\build\xpcshell\tests\services\sync\tests\unit\test_service_sync_checkServerError.js | test failed (with xpcshell return code: -2147483645), see following log:

---

## Comment 373 by dbaron@dbaron.org
*2011-03-26T19:54:34Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301167763.1301168916.21511.gz
Rev3 MacOSX Leopard 10.5.8 mozilla-central debug test jsreftest

s: talos-r3-leopard-049
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8/regress/regress-532491.js | assertion count 3 is more than expected 0 assertions

---

## Comment 374 by dholbert@mozilla.com
*2011-03-28T17:09:06Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301329510.1301331307.4611.gz
Rev3 WINNT 6.1 mozilla-central debug test jsreftest on 2011/03/28 09:25:10
s: talos-r3-w7-036

---

## Comment 375 by dholbert@mozilla.com
*2011-03-28T19:30:44Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1301338297.1301339456.24726.gz
Rev3 MacOSX Snow Leopard 10.6.2 mozilla-central debug test jsreftest on 2011/03/28 11:51:37
s: talos-r3-snow-038
REFTEST TEST-UNEXPECTED-FAIL | file:///Users/cltbld/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_8_5/regress/regress-596103.js | assertion count 3 is more than expected 0 assertions

---

## Comment 376 by cjones.bugs@gmail.com
*2011-03-29T07:30:35Z*

(In reply to comment #370)
> This should also have the benefit of reducing the (rather bad) memory bloat in
> DEBUG builds of the deadlock detection data structures.

FWIW, in bug 456272 we explicitly chose to keep records of individual sync primitives around "forever", which leads to the same kind of bloat as what these patches will temporarily remove.  That decision could be revisited.

---

## Comment 377 by cjones.bugs@gmail.com
*2011-03-29T07:35:12Z*

Comment on attachment 522051
patch 2: initialize statics in OnSemaphoreCreated too

Not sure why this is needed, but OK.

---

## Comment 378 by cjones.bugs@gmail.com
*2011-03-29T07:58:55Z*

Comment on attachment 522066
patch 3: fix all the callers

There were some additional consumers of raw PRLock that I fixed in bug 645263

nsRegion (in dead code)
nsCacheRequest
nsCacheService
nsHostResolver
nsKeygenThread
nsNSSComponent
nsNSSShutDownList
nsNSSActivityState
nsProtectedAuthThread
nsAppShell (android)
nsExceptionService
nsNativeCharsetConverter
xptiInterfaceInfoManager
nsWebShellWindow

Your testing probably didn't catch them because I think some didn't
use nsAutoLock.  Could fix those here too or wait for 645263.  Or
maybe tryserver told you some of those couldn't be fixed :), but in
my local testing they seemed OK.

Patch looks fine.

---

## Comment 379 by dbaron@dbaron.org
*2011-03-29T14:22:06Z*

Yeah, I was specifically fixing only the ones that used nsAutoLock/nsAutoMonitor and leaving the others.

---

## Comment 380 by dbaron@dbaron.org
*2011-03-29T15:47:57Z*

https://hg.mozilla.org/mozilla-central/rev/5e4ff3365ab8
https://hg.mozilla.org/mozilla-central/rev/27b5127dd604
https://hg.mozilla.org/mozilla-central/rev/c8d376cb8a00
https://hg.mozilla.org/mozilla-central/rev/c532215bd558

---

## Comment 381 by dbaron@dbaron.org
*2011-03-29T16:54:05Z*

https://hg.mozilla.org/mozilla-central/rev/b63dd98e03e8

---

## Comment 382 by dholbert@mozilla.com
*2011-04-01T23:50:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox4.0/1301698627.1301700372.7006.gz
Rev3 WINNT 6.1 mozilla-2.0 debug test jsreftest on 2011/04/01 15:57:07
s: talos-r3-w7-023
REFTEST TEST-UNEXPECTED-FAIL | file:///c:/talos-slave/test/build/jsreftest/tests/jsreftest.html?test=js1_5/GC/regress-341877-01.js | assertion count 3 is more than expected 0 assertions

---

## Comment 383 by khuey@kylehuey.com
*2011-04-02T00:58:27Z*

We're not going to backport the mass mozilla:: sync primitives patch.

---
