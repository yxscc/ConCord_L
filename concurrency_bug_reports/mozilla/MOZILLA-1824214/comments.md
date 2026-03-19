# Comments for MOZILLA-1824214

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-03-23T18:30:51Z*

**Filed by:** abutkovits [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=409952914&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/cyr5zJDgSnerWCzh-RqFEQ/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2023-03-23T17:37:37.999Z] 17:37:37     INFO - TEST-OK | editor/libeditor/tests/test_contenteditable_text_input_handling.html | took 750ms
[task 2023-03-23T17:37:37.999Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/chrome/nsChromeRegistry.cpp:182
[task 2023-03-23T17:37:38.000Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: 'NS_FAILED(rv)', file /builds/worker/checkouts/gecko/chrome/nsChromeProtocolHandler.cpp:73
[task 2023-03-23T17:37:38.000Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: Failed to retarget HTML data delivery to the parser thread.: file /builds/worker/checkouts/gecko/parser/html/nsHtml5StreamParser.cpp:1235
[task 2023-03-23T17:37:38.000Z] 17:37:38     INFO - TEST-UNEXPECTED-FAIL | editor/libeditor/tests/test_contenteditable_text_input_handling.html | assertion count 1 is more than expected 0 assertions
[task 2023-03-23T17:37:38.001Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: early callback, or time went backwards: '!aAllowIdleDispatch', file /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:198
[task 2023-03-23T17:37:38.001Z] 17:37:38     INFO - TEST-START | editor/libeditor/tests/test_cut_copy_delete_command_enabled.xhtml
```

---

## Comment 1 by abutkovits@mozilla.com
*2023-03-23T18:35:59Z*

``` [task 2023-03-23T17:37:14.516Z] 17:37:14     INFO - TEST-START | editor/libeditor/tests/test_contenteditable_text_input_handling.html
[task 2023-03-23T17:37:14.518Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/chrome/nsChromeRegistry.cpp:182
[task 2023-03-23T17:37:14.518Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: 'NS_FAILED(rv)', file /builds/worker/checkouts/gecko/chrome/nsChromeProtocolHandler.cpp:73
[task 2023-03-23T17:37:14.537Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: Failed to retarget HTML data delivery to the parser thread.: file /builds/worker/checkouts/gecko/parser/html/nsHtml5StreamParser.cpp:1235
[task 2023-03-23T17:37:14.663Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: early callback, or time went backwards: '!aAllowIdleDispatch', file /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:198
[task 2023-03-23T17:37:14.825Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: '!editingHost', file /builds/worker/checkouts/gecko/editor/libeditor/HTMLEditor.cpp:995
[task 2023-03-23T17:37:14.826Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: mozInlineSpellCHecker::UpdateCurrentDictionary() failed, but ignored: 'NS_SUCCEEDED(rvIgnored)', file /builds/worker/checkouts/gecko/editor/libeditor/EditorBase.cpp:5607
[task 2023-03-23T17:37:14.873Z] 17:37:14     INFO - GECKO(1782) | ###!!! ERROR: Potential deadlock detected:
[task 2023-03-23T17:37:14.874Z] 17:37:14     INFO - GECKO(1782) | === Cyclical dependency starts at
[task 2023-03-23T17:37:14.874Z] 17:37:14     INFO - GECKO(1782) | --- RecursiveMutex : gfxPlatformFontList lock (currently acquired)
[task 2023-03-23T17:37:14.875Z] 17:37:14     INFO - GECKO(1782) |  calling context
[task 2023-03-23T17:37:14.875Z] 17:37:14     INFO - GECKO(1782) |   [stack trace unavailable]
[task 2023-03-23T17:37:14.875Z] 17:37:14     INFO - GECKO(1782) | --- Next dependency:
[task 2023-03-23T17:37:14.876Z] 17:37:14     INFO - GECKO(1782) | --- Mutex : gfxFontFamily lock (currently acquired)
[task 2023-03-23T17:37:14.876Z] 17:37:14     INFO - GECKO(1782) |  calling context
[task 2023-03-23T17:37:14.876Z] 17:37:14     INFO - GECKO(1782) |   [stack trace unavailable]
[task 2023-03-23T17:37:14.877Z] 17:37:14     INFO - GECKO(1782) | === Cycle completed at
[task 2023-03-23T17:37:14.877Z] 17:37:14     INFO - GECKO(1782) | --- RecursiveMutex : gfxPlatformFontList lock (currently acquired)
[task 2023-03-23T17:37:14.878Z] 17:37:14     INFO - GECKO(1782) |  calling context
[task 2023-03-23T17:37:14.878Z] 17:37:14     INFO - GECKO(1782) |   [stack trace unavailable]
[task 2023-03-23T17:37:14.878Z] 17:37:14     INFO - GECKO(1782) | ###!!! Deadlock may happen NOW!
[task 2023-03-23T17:37:14.879Z] 17:37:14     INFO - GECKO(1782) | [Parent 1782, Main Thread] ###!!! ASSERTION: Potential deadlock detected:
[task 2023-03-23T17:37:14.879Z] 17:37:14     INFO - GECKO(1782) | Cyclical dependency starts at
[task 2023-03-23T17:37:14.879Z] 17:37:14     INFO - GECKO(1782) | RecursiveMutex : gfxPlatformFontList lock (currently acquired)
[task 2023-03-23T17:37:14.880Z] 17:37:14     INFO - GECKO(1782) | Next dependency:
[task 2023-03-23T17:37:14.880Z] 17:37:14     INFO - GECKO(1782) | Mutex : gfxFontFamily lock (currently acquired)
[task 2023-03-23T17:37:14.881Z] 17:37:14     INFO - GECKO(1782) | Cycle completed at
[task 2023-03-23T17:37:14.881Z] 17:37:14     INFO - GECKO(1782) | RecursiveMutex : gfxPlatformFontList lock (currently acquired)
[task 2023-03-23T17:37:14.881Z] 17:37:14     INFO - GECKO(1782) | ###!!! Deadlock may happen NOW!
[task 2023-03-23T17:37:14.882Z] 17:37:14     INFO - GECKO(1782) | : 'Error', file /builds/worker/checkouts/gecko/xpcom/threads/BlockingResourceBase.cpp:245
[task 2023-03-23T17:37:14.882Z] 17:37:14     INFO -  Initializing stack-fixing for the first stack frame, this may take a while...
[task 2023-03-23T17:37:37.835Z] 17:37:37     INFO - GECKO(1782) | #01: NS_DebugBreak [xpcom/base/nsDebugImpl.cpp:0]
[task 2023-03-23T17:37:37.836Z] 17:37:37     INFO - GECKO(1782) | #02: mozilla::BlockingResourceBase::CheckAcquire() [xpcom/threads/BlockingResourceBase.cpp:0]
[task 2023-03-23T17:37:37.836Z] 17:37:37     INFO - GECKO(1782) | #03: mozilla::RecursiveMutex::Lock() [xpcom/threads/BlockingResourceBase.cpp:490]
[task 2023-03-23T17:37:37.837Z] 17:37:37     INFO - GECKO(1782) | #04: gfxPlatformFontList::FindCharMap(gfxCharacterMap*) [gfx/thebes/gfxPlatformFontList.cpp:1891]
[task 2023-03-23T17:37:37.837Z] 17:37:37     INFO - GECKO(1782) | #05: MacOSFontEntry::ReadCMAP(FontInfoData*) [gfx/thebes/gfxMacPlatformFontList.mm:423]
[task 2023-03-23T17:37:37.837Z] 17:37:37     INFO - GECKO(1782) | #06: gfxFontFamily::ReadAllCMAPs(FontInfoData*) [gfx/thebes/gfxFontEntry.cpp:2188]
[task 2023-03-23T17:37:37.838Z] 17:37:37     INFO - GECKO(1782) | #07: gfxFontFamily::SearchAllFontsForChar(GlobalFontMatch*) [gfx/thebes/gfxFontEntry.cpp:1867]
[task 2023-03-23T17:37:37.838Z] 17:37:37     INFO - GECKO(1782) | #08: gfxFontGroup::FindFallbackFaceForChar(gfxFontGroup::FamilyFace const&, unsigned int, unsigned int, eFontPresentation) [gfx/thebes/gfxTextRun.cpp:2978]
[task 2023-03-23T17:37:37.839Z] 17:37:37     INFO - GECKO(1782) | #09: gfxFontGroup::FindFontForChar(unsigned int, unsigned int, unsigned int, mozilla::intl::Script, gfxFont*, FontMatchType*) [gfx/thebes/gfxTextRun.cpp:0]
[task 2023-03-23T17:37:37.839Z] 17:37:37     INFO - GECKO(1782) | #10: gfxFontGroup::ComputeRanges<char16_t>(nsTArray<gfxFontGroup::TextRange>&, char16_t const*, unsigned int, mozilla::intl::Script, mozilla::gfx::ShapedTextFlags) [gfx/thebes/gfxTextRun.cpp:3491]
[task 2023-03-23T17:37:37.840Z] 17:37:37     INFO - GECKO(1782) | #11: gfxFontGroup::InitScriptRun<char16_t>(mozilla::gfx::DrawTarget*, gfxTextRun*, char16_t const*, unsigned int, unsigned int, mozilla::intl::Script, gfxMissingFontRecorder*) [gfx/thebes/gfxTextRun.cpp:2722]
[task 2023-03-23T17:37:37.840Z] 17:37:37     INFO - GECKO(1782) | #12: gfxFontGroup::InitTextRun<char16_t>(mozilla::gfx::DrawTarget*, gfxTextRun*, char16_t const*, unsigned int, gfxMissingFontRecorder*) [gfx/thebes/gfxTextRun.cpp:2645]
[task 2023-03-23T17:37:37.841Z] 17:37:37     INFO - GECKO(1782) | #13: gfxFontGroup::MakeTextRun<char16_t>(char16_t const*, unsigned int, gfxTextRunFactory::Parameters const*, mozilla::gfx::ShapedTextFlags, nsTextFrameUtils::Flags, gfxMissingFontRecorder*) [gfx/thebes/gfxTextRun.cpp:2513]
[task 2023-03-23T17:37:37.841Z] 17:37:37     INFO - GECKO(1782) | #14: BuildTextRunsScanner::BuildTextRunForFrames(void*) [layout/generic/nsTextFrame.cpp:0]
[task 2023-03-23T17:37:37.841Z] 17:37:37     INFO - GECKO(1782) | #15: BuildTextRunsScanner::FlushFrames(bool, bool) [layout/generic/nsTextFrame.cpp:1644]
[task 2023-03-23T17:37:37.841Z] 17:37:37     INFO - GECKO(1782) | #16: nsTextFrame::EnsureTextRun(nsTextFrame::TextRunType, mozilla::gfx::DrawTarget*, nsIFrame*, nsLineList_iterator const*, unsigned int*) [layout/generic/nsTextFrame.cpp:2984]
[task 2023-03-23T17:37:37.842Z] 17:37:37     INFO - GECKO(1782) | #17: nsTextFrame::ReflowText(nsLineLayout&, int, mozilla::gfx::DrawTarget*, mozilla::ReflowOutput&, nsReflowStatus&) [layout/generic/nsTextFrame.cpp:9069]
[task 2023-03-23T17:37:37.842Z] 17:37:37     INFO - GECKO(1782) | #18: nsLineLayout::ReflowFrame(nsIFrame*, nsReflowStatus&, mozilla::ReflowOutput*, bool&) [layout/generic/nsLineLayout.cpp:879]
[task 2023-03-23T17:37:37.843Z] 17:37:37     INFO - GECKO(1782) | #19: nsBlockFrame::ReflowInlineFrame(mozilla::BlockReflowState&, nsLineLayout&, nsLineList_iterator, nsIFrame*, LineReflowStatus*) [layout/generic/nsBlockFrame.cpp:4751]
[task 2023-03-23T17:37:37.843Z] 17:37:37     INFO - GECKO(1782) | #20: nsBlockFrame::DoReflowInlineFrames(mozilla::BlockReflowState&, nsLineLayout&, nsLineList_iterator, nsFlowAreaRect&, int&, nsFloatManager::SavedState*, bool*, LineReflowStatus*, bool) [layout/generic/nsBlockFrame.cpp:4552]
[task 2023-03-23T17:37:37.844Z] 17:37:37     INFO - GECKO(1782) | #21: nsBlockFrame::ReflowInlineFrames(mozilla::BlockReflowState&, nsLineList_iterator, bool*) [layout/generic/nsBlockFrame.cpp:4425]
[task 2023-03-23T17:37:37.844Z] 17:37:37     INFO - GECKO(1782) | #22: nsBlockFrame::ReflowLine(mozilla::BlockReflowState&, nsLineList_iterator, bool*) [layout/generic/nsBlockFrame.cpp:3412]
[task 2023-03-23T17:37:37.844Z] 17:37:37     INFO - GECKO(1782) | #23: nsBlockFrame::ReflowDirtyLines(mozilla::BlockReflowState&) [layout/generic/nsBlockFrame.cpp:2926]
[task 2023-03-23T17:37:37.845Z] 17:37:37     INFO - GECKO(1782) | #24: nsBlockFrame::Reflow(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&) [layout/generic/nsBlockFrame.cpp:1495]
[task 2023-03-23T17:37:37.845Z] 17:37:37     INFO - GECKO(1782) | #25: nsContainerFrame::ReflowChild(nsIFrame*, nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, mozilla::WritingMode const&, mozilla::LogicalPoint const&, nsSize const&, nsIFrame::ReflowChildFlags, nsReflowStatus&, nsOverflowContinuationTracker*) [layout/generic/nsContainerFrame.cpp:0]
[task 2023-03-23T17:37:37.846Z] 17:37:37     INFO - GECKO(1782) | #26: nsHTMLScrollFrame::ReflowScrolledFrame(mozilla::ScrollReflowInput&, bool, bool, mozilla::ReflowOutput*) [layout/generic/nsGfxScrollFrame.cpp:977]
[task 2023-03-23T17:37:37.846Z] 17:37:37     INFO - GECKO(1782) | #27: nsHTMLScrollFrame::ReflowContents(mozilla::ScrollReflowInput&, mozilla::ReflowOutput const&) [layout/generic/nsGfxScrollFrame.cpp:1132]
[task 2023-03-23T17:37:37.847Z] 17:37:37     INFO - GECKO(1782) | #28: nsHTMLScrollFrame::Reflow(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&) [layout/generic/nsGfxScrollFrame.cpp:1542]
[task 2023-03-23T17:37:37.847Z] 17:37:37     INFO - GECKO(1782) | #29: mozilla::PresShell::DoReflow(nsIFrame*, bool, mozilla::OverflowChangedTracker*) [layout/base/PresShell.cpp:9631]
[task 2023-03-23T17:37:37.848Z] 17:37:37     INFO - GECKO(1782) | #30: mozilla::PresShell::ProcessReflowCommands(bool) [layout/base/PresShell.cpp:9803]
[task 2023-03-23T17:37:37.848Z] 17:37:37     INFO - GECKO(1782) | #31: mozilla::PresShell::DoFlushPendingNotifications(mozilla::ChangesToFlush) [layout/base/PresShell.cpp:4351]
[task 2023-03-23T17:37:37.848Z] 17:37:37     INFO - GECKO(1782) | #32: mozilla::dom::Document::FlushPendingNotifications(mozilla::ChangesToFlush) [dom/base/Document.cpp:10767]
[task 2023-03-23T17:37:37.849Z] 17:37:37     INFO - GECKO(1782) | #33: mozilla::ContentEventHandler::InitCommon(mozilla::EventMessage, mozilla::SelectionType, bool) [dom/events/ContentEventHandler.cpp:332]
[task 2023-03-23T17:37:37.849Z] 17:37:37     INFO - GECKO(1782) | #34: mozilla::ContentEventHandler::Init(mozilla::WidgetQueryContentEvent*) [dom/events/ContentEventHandler.cpp:402]
[task 2023-03-23T17:37:37.850Z] 17:37:37     INFO - GECKO(1782) | #35: mozilla::ContentEventHandler::OnQuerySelectedText(mozilla::WidgetQueryContentEvent*) [dom/events/ContentEventHandler.cpp:1340]
[task 2023-03-23T17:37:37.850Z] 17:37:37     INFO - GECKO(1782) | #36: mozilla::ContentEventHandler::HandleQueryContentEvent(mozilla::WidgetQueryContentEvent*) [dom/events/ContentEventHandler.cpp:0]
[task 2023-03-23T17:37:37.851Z] 17:37:37     INFO - GECKO(1782) | #37: mozilla::IMEContentObserver::HandleQueryContentEvent(mozilla::WidgetQueryContentEvent*) [dom/events/IMEContentObserver.cpp:660]
[task 2023-03-23T17:37:37.851Z] 17:37:37     INFO - GECKO(1782) | #38: mozilla::TextComposition::GetSelectionStartOffset() [dom/events/TextComposition.cpp:0]
[task 2023-03-23T17:37:37.852Z] 17:37:37     INFO - GECKO(1782) | #39: mozilla::TextComposition::OnCompositionEventDispatched(mozilla::WidgetCompositionEvent const*) [dom/events/TextComposition.cpp:600]
[task 2023-03-23T17:37:37.852Z] 17:37:37     INFO - GECKO(1782) | #40: mozilla::TextComposition::DispatchEvent(mozilla::WidgetCompositionEvent*, nsEventStatus*, mozilla::EventDispatchingCallback*, mozilla::WidgetCompositionEvent const*) [dom/events/TextComposition.cpp:236]
[task 2023-03-23T17:37:37.853Z] 17:37:37     INFO - GECKO(1782) | #41: mozilla::TextComposition::DispatchCompositionEvent(mozilla::WidgetCompositionEvent*, nsEventStatus*, mozilla::EventDispatchingCallback*, bool) [dom/events/TextComposition.cpp:479]
[task 2023-03-23T17:37:37.853Z] 17:37:37     INFO - GECKO(1782) | #42: mozilla::IMEStateManager::DispatchCompositionEvent(nsINode*, nsPresContext*, mozilla::dom::BrowserParent*, mozilla::WidgetCompositionEvent*, nsEventStatus*, mozilla::EventDispatchingCallback*, bool) [dom/events/IMEStateManager.cpp:1771]
[task 2023-03-23T17:37:37.853Z] 17:37:37     INFO - GECKO(1782) | #43: mozilla::PresShell::EventHandler::DispatchEventToDOM(mozilla::WidgetEvent*, nsEventStatus*, nsPresShellEventCB*) [layout/base/PresShell.cpp:8683]
[task 2023-03-23T17:37:37.854Z] 17:37:37     INFO - GECKO(1782) | #44: mozilla::PresShell::EventHandler::DispatchEvent(mozilla::EventStateManager*, mozilla::WidgetEvent*, bool, nsEventStatus*, nsIContent*) [layout/base/PresShell.cpp:8258]
[task 2023-03-23T17:37:37.854Z] 17:37:37     INFO - GECKO(1782) | #45: mozilla::PresShell::EventHandler::HandleEventWithCurrentEventInfo(mozilla::WidgetEvent*, nsEventStatus*, bool, nsIContent*) [layout/base/PresShell.cpp:8191]
[task 2023-03-23T17:37:37.855Z] 17:37:37     INFO - GECKO(1782) | #46: mozilla::PresShell::EventHandler::HandleEventAtFocusedContent(mozilla::WidgetGUIEvent*, nsEventStatus*) [layout/base/PresShell.cpp:0]
[task 2023-03-23T17:37:37.855Z] 17:37:37     INFO - GECKO(1782) | #47: mozilla::PresShell::EventHandler::HandleEvent(nsIFrame*, mozilla::WidgetGUIEvent*, bool, nsEventStatus*) [layout/base/PresShell.cpp:0]
[task 2023-03-23T17:37:37.856Z] 17:37:37     INFO - GECKO(1782) | #48: mozilla::PresShell::HandleEvent(nsIFrame*, mozilla::WidgetGUIEvent*, bool, nsEventStatus*) [layout/base/PresShell.cpp:6878]
[task 2023-03-23T17:37:37.856Z] 17:37:37     INFO - GECKO(1782) | #49: mozilla::PresShell::EventHandler::MaybeHandleEventWithAnotherPresShell(nsIFrame*, mozilla::WidgetGUIEvent*, nsEventStatus*, nsresult*) [layout/base/PresShell.cpp:7617]
[task 2023-03-23T17:37:37.856Z] 17:37:37     INFO - GECKO(1782) | #50: mozilla::PresShell::EventHandler::HandleEvent(nsIFrame*, mozilla::WidgetGUIEvent*, bool, nsEventStatus*) [layout/base/PresShell.cpp:0]
[task 2023-03-23T17:37:37.857Z] 17:37:37     INFO - GECKO(1782) | #51: mozilla::PresShell::HandleEvent(nsIFrame*, mozilla::WidgetGUIEvent*, bool, nsEventStatus*) [layout/base/PresShell.cpp:6878]
[task 2023-03-23T17:37:37.857Z] 17:37:37     INFO - GECKO(1782) | #52: nsViewManager::DispatchEvent(mozilla::WidgetGUIEvent*, nsView*, nsEventStatus*) [view/nsViewManager.cpp:677]
[task 2023-03-23T17:37:37.858Z] 17:37:37     INFO - GECKO(1782) | #53: nsView::HandleEvent(mozilla::WidgetGUIEvent*, bool) [view/nsView.cpp:1149]
[task 2023-03-23T17:37:37.858Z] 17:37:37     INFO - GECKO(1782) | #54: nsChildView::DispatchEvent(mozilla::WidgetGUIEvent*, nsEventStatus&) [widget/cocoa/nsChildView.mm:1273]
[task 2023-03-23T17:37:37.858Z] 17:37:37     INFO - GECKO(1782) | #55: mozilla::widget::TextEventDispatcher::DispatchEvent(nsIWidget*, mozilla::WidgetGUIEvent&, nsEventStatus&) [widget/TextEventDispatcher.cpp:273]
[task 2023-03-23T17:37:37.859Z] 17:37:37     INFO - GECKO(1782) | #56: mozilla::widget::TextEventDispatcher::PendingComposition::Flush(mozilla::widget::TextEventDispatcher*, nsEventStatus&, mozilla::WidgetEventTime const*) [widget/TextEventDispatcher.cpp:981]
[task 2023-03-23T17:37:37.859Z] 17:37:37     INFO - GECKO(1782) | #57: mozilla::TextInputProcessor::FlushPendingComposition(mozilla::dom::Event*, unsigned int, unsigned char, bool*) [dom/base/TextInputProcessor.cpp:715]
[task 2023-03-23T17:37:37.860Z] 17:37:37     INFO - GECKO(1782) | #58: NS_InvokeByIndex [/opt/worker/tasks/task_167959258689481/build/application/Firefox NightlyDebug.app/Contents/MacOS/XUL + 0x3380ce]
[task 2023-03-23T17:37:37.860Z] 17:37:37     INFO - GECKO(1782) | #59: CallMethodHelper::Call() [js/xpconnect/src/XPCWrappedNative.cpp:1179]
[task 2023-03-23T17:37:37.861Z] 17:37:37     INFO - GECKO(1782) | #60: XPCWrappedNative::CallMethod(XPCCallContext&, XPCWrappedNative::CallMode) [js/xpconnect/src/XPCWrappedNative.cpp:1125]
[task 2023-03-23T17:37:37.861Z] 17:37:37     INFO - GECKO(1782) | #61: XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) [js/xpconnect/src/XPCWrappedNativeJSOps.cpp:965]
[task 2023-03-23T17:37:37.861Z] 17:37:37     INFO - GECKO(1782) | #62: CallJSNative(JSContext*, bool (*)(JSContext*, unsigned int, JS::Value*), js::CallReason, JS::CallArgs const&) [js/src/vm/Interpreter.cpp:459]
[task 2023-03-23T17:37:37.862Z] 17:37:37     INFO - GECKO(1782) | #63: js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) [js/src/vm/Interpreter.cpp:553]
[task 2023-03-23T17:37:37.862Z] 17:37:37     INFO - GECKO(1782) | #64: Interpret(JSContext*, js::RunState&) [js/src/vm/Interpreter.cpp:3368]
[task 2023-03-23T17:37:37.863Z] 17:37:37     INFO - GECKO(1782) | #65: js::RunScript(JSContext*, js::RunState&) [js/src/vm/Interpreter.cpp:431]
[task 2023-03-23T17:37:37.863Z] 17:37:37     INFO - GECKO(1782) | #66: js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) [js/src/vm/Interpreter.cpp:0]
[task 2023-03-23T17:37:37.863Z] 17:37:37     INFO - GECKO(1782) | #67: js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) [js/src/vm/Interpreter.cpp:652]
[task 2023-03-23T17:37:37.864Z] 17:37:37     INFO - GECKO(1782) | #68: js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) [js/src/vm/Interpreter.h:117]
[task 2023-03-23T17:37:37.864Z] 17:37:37     INFO - GECKO(1782) | #69: PromiseReactionJob(JSContext*, unsigned int, JS::Value*) [js/src/builtin/Promise.cpp:0]
[task 2023-03-23T17:37:37.865Z] 17:37:37     INFO - GECKO(1782) | #70: CallJSNative(JSContext*, bool (*)(JSContext*, unsigned int, JS::Value*), js::CallReason, JS::CallArgs const&) [js/src/vm/Interpreter.cpp:459]
[task 2023-03-23T17:37:37.865Z] 17:37:37     INFO - GECKO(1782) | #71: js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) [js/src/vm/Interpreter.cpp:553]
[task 2023-03-23T17:37:37.865Z] 17:37:37     INFO - GECKO(1782) | #72: js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) [js/src/vm/Interpreter.cpp:652]
[task 2023-03-23T17:37:37.866Z] 17:37:37     INFO - GECKO(1782) | #73: JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) [js/src/vm/CallAndConstruct.cpp:117]
[task 2023-03-23T17:37:37.866Z] 17:37:37     INFO - GECKO(1782) | #74: mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) [s3:gecko-generated-sources:a7e9c1365ab41c06024f10c1ab5a3a9da003606c65f9c26244467d506470081e549066f06377c90ffb9245104c5279651af4be46d500a5336d84d0ec15ac0893/dom/bindings/PromiseBinding.cpp::83]
[task 2023-03-23T17:37:37.867Z] 17:37:37     INFO - GECKO(1782) | #75: mozilla::dom::PromiseJobCallback::Call(mozilla::ErrorResult&, char const*, mozilla::dom::CallbackObject::ExceptionHandling, JS::Realm*) [s3:gecko-generated-sources:b6921f20a799b031b01d26cf79dae11ea8763b2e3e5151d9231edf520e5f6da6ba1d8fd738016713998c6e46fce744cc42613d1f3b970c36342b1b3c5ada2d31/dist/include/mozilla/dom/PromiseBinding.h::0]
[task 2023-03-23T17:37:37.868Z] 17:37:37     INFO - GECKO(1782) | #76: mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) [xpcom/base/CycleCollectedJSContext.cpp:213]
[task 2023-03-23T17:37:37.868Z] 17:37:37     INFO - GECKO(1782) | #77: mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) [xpcom/base/CycleCollectedJSContext.cpp:677]
[task 2023-03-23T17:37:37.868Z] 17:37:37     INFO - GECKO(1782) | #78: mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) [xpcom/base/CycleCollectedJSContext.cpp:466]
[task 2023-03-23T17:37:37.869Z] 17:37:37     INFO - GECKO(1782) | #79: XPCJSContext::AfterProcessTask(unsigned int) [js/xpconnect/src/XPCJSContext.cpp:1485]
[task 2023-03-23T17:37:37.869Z] 17:37:37     INFO - GECKO(1782) | #80: nsThread::ProcessNextEvent(bool, bool*) [xpcom/threads/nsThread.cpp:1278]
[task 2023-03-23T17:37:37.869Z] 17:37:37     INFO - GECKO(1782) | #81: NS_ProcessPendingEvents(nsIThread*, unsigned int) [xpcom/threads/nsThreadUtils.cpp:442]
[task 2023-03-23T17:37:37.870Z] 17:37:37     INFO - GECKO(1782) | #82: nsBaseAppShell::NativeEventCallback() [widget/nsBaseAppShell.cpp:88]
[task 2023-03-23T17:37:37.870Z] 17:37:37     INFO - GECKO(1782) | #83: nsAppShell::ProcessGeckoEvents(void*) [widget/cocoa/nsAppShell.mm:512]
[task 2023-03-23T17:37:37.890Z] 17:37:37     INFO - GECKO(1782) | #84: __CFRUNLOOP_IS_CALLING_OUT_TO_A_SOURCE0_PERFORM_FUNCTION__ [/System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation + 0x847e2]
[task 2023-03-23T17:37:37.891Z] 17:37:37     INFO - GECKO(1782) | #85: __CFRunLoopDoSource0 [/System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation + 0x84781]
[task 2023-03-23T17:37:37.891Z] 17:37:37     INFO - GECKO(1782) | #86: __CFRunLoopDoSources0 [/System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation + 0x8459b]
[task 2023-03-23T17:37:37.891Z] 17:37:37     INFO - GECKO(1782) | #87: __CFRunLoopRun [/System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation + 0x832ca]
[task 2023-03-23T17:37:37.892Z] 17:37:37     INFO - GECKO(1782) | #88: CFRunLoopRunSpecific [/System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation + 0x828ce]
[task 2023-03-23T17:37:37.905Z] 17:37:37     INFO - GECKO(1782) | #89: RunCurrentEventLoopInMode [/System/Library/Frameworks/Carbon.framework/Versions/A/Frameworks/HIToolbox.framework/Versions/A/HIToolbox + 0x2fabd]
[task 2023-03-23T17:37:37.905Z] 17:37:37     INFO - GECKO(1782) | #90: ReceiveNextEventCommon [/System/Library/Frameworks/Carbon.framework/Versions/A/Frameworks/HIToolbox.framework/Versions/A/HIToolbox + 0x2f7d5]
[task 2023-03-23T17:37:37.906Z] 17:37:37     INFO - GECKO(1782) | #91: _BlockUntilNextEventMatchingListInModeWithFilter [/System/Library/Frameworks/Carbon.framework/Versions/A/Frameworks/HIToolbox.framework/Versions/A/HIToolbox + 0x2f579]
[task 2023-03-23T17:37:37.981Z] 17:37:37     INFO - GECKO(1782) | #92: _DPSNextEvent [/System/Library/Frameworks/AppKit.framework/Versions/C/AppKit + 0x41739]
[task 2023-03-23T17:37:37.982Z] 17:37:37     INFO - GECKO(1782) | #93: -[NSApplication(NSEvent) _nextEventMatchingEventMask:untilDate:inMode:dequeue:] [/System/Library/Frameworks/AppKit.framework/Versions/C/AppKit + 0x3ff80]
[task 2023-03-23T17:37:37.982Z] 17:37:37     INFO - GECKO(1782) | #94: -[GeckoNSApplication nextEventMatchingMask:untilDate:inMode:dequeue:] [widget/cocoa/nsAppShell.mm:175]
[task 2023-03-23T17:37:37.982Z] 17:37:37     INFO - GECKO(1782) | #95: -[NSApplication run] [/System/Library/Frameworks/AppKit.framework/Versions/C/AppKit + 0x31c8e]
[task 2023-03-23T17:37:37.983Z] 17:37:37     INFO - GECKO(1782) | #96: nsAppShell::Run() [widget/cocoa/nsAppShell.mm:0]
[task 2023-03-23T17:37:37.983Z] 17:37:37     INFO - GECKO(1782) | #97: nsAppStartup::Run() [toolkit/components/startup/nsAppStartup.cpp:296]
[task 2023-03-23T17:37:37.983Z] 17:37:37     INFO - GECKO(1782) | #98: XREMain::XRE_mainRun() [toolkit/xre/nsAppRunner.cpp:5643]
[task 2023-03-23T17:37:37.984Z] 17:37:37     INFO - GECKO(1782) | #99: XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) [toolkit/xre/nsAppRunner.cpp:5843]
[task 2023-03-23T17:37:37.984Z] 17:37:37     INFO - GECKO(1782) | #100: XRE_main(int, char**, mozilla::BootstrapConfig const&) [toolkit/xre/nsAppRunner.cpp:5899]
[task 2023-03-23T17:37:37.984Z] 17:37:37     INFO - GECKO(1782) | #101: main [browser/app/nsBrowserApp.cpp:423]
[task 2023-03-23T17:37:37.985Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: '!editingHost', file /builds/worker/checkouts/gecko/editor/libeditor/HTMLEditor.cpp:995
[task 2023-03-23T17:37:37.985Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: mozInlineSpellCHecker::UpdateCurrentDictionary() failed, but ignored: 'NS_SUCCEEDED(rvIgnored)', file /builds/worker/checkouts/gecko/editor/libeditor/EditorBase.cpp:5607
[task 2023-03-23T17:37:37.990Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: '!compositionStartPoint.IsSet()', file /builds/worker/checkouts/gecko/editor/libeditor/HTMLEditSubActionHandler.cpp:1217
[task 2023-03-23T17:37:37.991Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: mozInlineSpellCHecker::UpdateCurrentDictionary() failed, but ignored: 'NS_SUCCEEDED(rvIgnored)', file /builds/worker/checkouts/gecko/editor/libeditor/EditorBase.cpp:5607
[task 2023-03-23T17:37:37.994Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: mozInlineSpellCHecker::UpdateCurrentDictionary() failed, but ignored: 'NS_SUCCEEDED(rvIgnored)', file /builds/worker/checkouts/gecko/editor/libeditor/EditorBase.cpp:5607
[task 2023-03-23T17:37:37.998Z] 17:37:37     INFO - GECKO(1782) | MEMORY STAT | vsize 16111MB | residentFast 412MB | heapAllocated 174MB
[task 2023-03-23T17:37:37.998Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: early callback, or time went backwards: '!aAllowIdleDispatch', file /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:198
[task 2023-03-23T17:37:37.999Z] 17:37:37     INFO - TEST-OK | editor/libeditor/tests/test_contenteditable_text_input_handling.html | took 750ms
[task 2023-03-23T17:37:37.999Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/chrome/nsChromeRegistry.cpp:182
[task 2023-03-23T17:37:38.000Z] 17:37:37     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: 'NS_FAILED(rv)', file /builds/worker/checkouts/gecko/chrome/nsChromeProtocolHandler.cpp:73
[task 2023-03-23T17:37:38.000Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: Failed to retarget HTML data delivery to the parser thread.: file /builds/worker/checkouts/gecko/parser/html/nsHtml5StreamParser.cpp:1235
[task 2023-03-23T17:37:38.000Z] 17:37:38     INFO - TEST-UNEXPECTED-FAIL | editor/libeditor/tests/test_contenteditable_text_input_handling.html | assertion count 1 is more than expected 0 assertions
[task 2023-03-23T17:37:38.001Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: early callback, or time went backwards: '!aAllowIdleDispatch', file /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:198
[task 2023-03-23T17:37:38.001Z] 17:37:38     INFO - TEST-START | editor/libeditor/tests/test_cut_copy_delete_command_enabled.xhtml
[task 2023-03-23T17:37:38.002Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/chrome/nsChromeRegistry.cpp:182
[task 2023-03-23T17:37:38.002Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: 'NS_FAILED(rv)', file /builds/worker/checkouts/gecko/chrome/nsChromeProtocolHandler.cpp:73
[task 2023-03-23T17:37:38.003Z] 17:37:38     INFO - GECKO(1782) | MEMORY STAT | vsize 16105MB | residentFast 402MB | heapAllocated 159MB
[task 2023-03-23T17:37:38.003Z] 17:37:38     INFO - TEST-OK | editor/libeditor/tests/test_cut_copy_delete_command_enabled.xhtml | took 596ms
[task 2023-03-23T17:37:38.003Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/chrome/nsChromeRegistry.cpp:182
[task 2023-03-23T17:37:38.004Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: 'NS_FAILED(rv)', file /builds/worker/checkouts/gecko/chrome/nsChromeProtocolHandler.cpp:73
[task 2023-03-23T17:37:38.004Z] 17:37:38     INFO - GECKO(1782) | [Parent 1782, Main Thread] WARNING: Failed to retarget HTML data delivery to the parser thread.: file /builds/worker/checkouts/gecko/parser/html/nsHtml5StreamParser.cpp:1235
[task 2023-03-23T17:37:38.005Z] 17:37:38     INFO - TEST-START | editor/libeditor/tests/test_htmleditor_keyevent_handling.html```

---

## Comment 2 by orangefactor@bots.tld
*2023-03-27T06:48:54Z*

1 failures in 4161 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* macosx1015-64-qr: 1
  * debug: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-03-20&endday=2023-03-26&tree=all

---

## Comment 3 by orangefactor@bots.tld
*2023-04-03T06:11:08Z*

8 failures in 3863 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* mozilla-central: 2
* try: 2

Platform and build breakdown:
* macosx1015-64-qr: 8
  * debug: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-03-27&endday=2023-04-02&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2023-04-10T06:01:37Z*

2 failures in 3386 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-04-03&endday=2023-04-09&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2023-04-17T06:15:26Z*

7 failures in 3206 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 7
  * debug: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-04-10&endday=2023-04-16&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2023-04-24T06:01:11Z*

6 failures in 4004 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 4

Platform and build breakdown:
* macosx1015-64-qr: 6
  * debug: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-04-17&endday=2023-04-23&tree=all

---

## Comment 7 by orangefactor@bots.tld
*2023-05-01T06:12:06Z*

10 failures in 3177 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2
* autoland: 5
* mozilla-beta: 2
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 10
  * debug: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-04-24&endday=2023-04-30&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2023-05-08T06:32:32Z*

2 failures in 3411 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* autoland: 1

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-05-01&endday=2023-05-07&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2023-05-15T07:05:38Z*

3 failures in 4077 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* mozilla-central: 1
* autoland: 1

Platform and build breakdown:
* macosx1015-64-qr: 3
  * debug: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-05-08&endday=2023-05-14&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2023-05-22T06:09:59Z*

4 failures in 3578 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2
* autoland: 2

Platform and build breakdown:
* macosx1015-64-qr: 4
  * debug: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-05-15&endday=2023-05-21&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2023-05-29T06:03:58Z*

4 failures in 3946 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 2

Platform and build breakdown:
* macosx1015-64-qr: 4
  * debug: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-05-22&endday=2023-05-28&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2023-06-05T06:39:21Z*

2 failures in 3471 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-05-29&endday=2023-06-04&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2023-06-12T06:17:42Z*

5 failures in 3885 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1
* try: 1
* mozilla-beta: 2
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-06-05&endday=2023-06-11&tree=all

---

## Comment 14 by orangefactor@bots.tld
*2023-06-19T06:34:23Z*

6 failures in 4079 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2
* mozilla-beta: 2
* autoland: 2

Platform and build breakdown:
* macosx1015-64-qr: 6
  * debug: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-06-12&endday=2023-06-18&tree=all

---

## Comment 15 by orangefactor@bots.tld
*2023-06-26T06:54:02Z*

2 failures in 3880 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-06-19&endday=2023-06-25&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2023-07-03T06:26:18Z*

3 failures in 3594 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3

Platform and build breakdown:
* macosx1015-64-qr: 3
  * debug: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-06-26&endday=2023-07-02&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2023-07-10T06:04:30Z*

5 failures in 2956 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 4

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-07-03&endday=2023-07-09&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2023-07-17T06:00:48Z*

3 failures in 3309 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 3
  * debug: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-07-10&endday=2023-07-16&tree=all

---

## Comment 19 by orangefactor@bots.tld
*2023-07-24T06:38:18Z*

7 failures in 3520 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-beta: 1
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 7
  * debug: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-07-17&endday=2023-07-23&tree=all

---

## Comment 20 by orangefactor@bots.tld
*2023-07-31T06:00:51Z*

7 failures in 3403 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 2
* try: 3

Platform and build breakdown:
* macosx1015-64-qr: 7
  * debug: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-07-24&endday=2023-07-30&tree=all

---

## Comment 21 by orangefactor@bots.tld
*2023-08-07T06:35:06Z*

7 failures in 3276 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 3
* mozilla-esr115: 1

Platform and build breakdown:
* macosx1015-64-qr: 7
  * debug: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-07-31&endday=2023-08-06&tree=all

---

## Comment 22 by orangefactor@bots.tld
*2023-08-14T06:24:33Z*

5 failures in 3341 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-08-07&endday=2023-08-13&tree=all

---

## Comment 23 by orangefactor@bots.tld
*2023-08-21T06:21:37Z*

9 failures in 3076 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 4
* try: 1
* autoland: 3
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 9
  * debug: 9

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-08-14&endday=2023-08-20&tree=all

---

## Comment 24 by orangefactor@bots.tld
*2023-08-28T06:39:36Z*

3 failures in 2218 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 3
  * debug: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-08-21&endday=2023-08-27&tree=all

---

## Comment 25 by orangefactor@bots.tld
*2023-09-04T06:04:05Z*

6 failures in 3019 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* try: 1
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 6
  * debug: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-08-28&endday=2023-09-03&tree=all

---

## Comment 26 by orangefactor@bots.tld
*2023-09-11T06:51:39Z*

5 failures in 3267 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* mozilla-beta: 2
* mozilla-central: 1
* autoland: 1

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-09-04&endday=2023-09-10&tree=all

---

## Comment 27 by orangefactor@bots.tld
*2023-09-18T07:02:30Z*

3 failures in 3337 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-esr115: 1

Platform and build breakdown:
* macosx1015-64-qr: 3
  * debug: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-09-11&endday=2023-09-17&tree=all

---

## Comment 28 by orangefactor@bots.tld
*2023-09-25T06:15:11Z*

2 failures in 3850 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-09-18&endday=2023-09-24&tree=all

---

## Comment 29 by orangefactor@bots.tld
*2023-10-02T06:55:38Z*

2 failures in 3726 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-09-25&endday=2023-10-01&tree=all

---

## Comment 30 by orangefactor@bots.tld
*2023-10-09T06:32:59Z*

7 failures in 4018 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* autoland: 6

Platform and build breakdown:
* macosx1015-64-qr: 7
  * debug: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-10-02&endday=2023-10-08&tree=all

---

## Comment 31 by orangefactor@bots.tld
*2023-10-16T06:03:03Z*

10 failures in 3764 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 2

Platform and build breakdown:
* macosx1015-64-qr: 10
  * debug: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-10-09&endday=2023-10-15&tree=all

---

## Comment 32 by orangefactor@bots.tld
*2023-10-23T06:11:21Z*

14 failures in 3484 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 7
* mozilla-beta: 1
* mozilla-esr115: 1
* mozilla-central: 4
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 14
  * debug: 14

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-10-16&endday=2023-10-22&tree=all

---

## Comment 33 by orangefactor@bots.tld
*2023-10-30T06:10:32Z*

14 failures in 3657 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 5
* mozilla-beta: 3

Platform and build breakdown:
* macosx1015-64-qr: 14
  * debug: 14

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-10-23&endday=2023-10-29&tree=all

---

## Comment 34 by orangefactor@bots.tld
*2023-11-06T06:31:53Z*

14 failures in 3356 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 4
* mozilla-beta: 2

Platform and build breakdown:
* macosx1015-64-qr: 14
  * debug: 14

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-10-30&endday=2023-11-05&tree=all

---

## Comment 35 by orangefactor@bots.tld
*2023-11-13T06:11:50Z*

13 failures in 3288 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2
* mozilla-esr115: 1
* autoland: 7
* mozilla-beta: 3

Platform and build breakdown:
* macosx1015-64-qr: 13
  * debug: 13

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-11-06&endday=2023-11-12&tree=all

---

## Comment 36 by orangefactor@bots.tld
*2023-11-20T06:03:48Z*

15 failures in 3495 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 6
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 15
  * debug: 15

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-11-13&endday=2023-11-19&tree=all

---

## Comment 37 by orangefactor@bots.tld
*2023-11-27T06:17:12Z*

10 failures in 3623 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-beta: 3
* mozilla-esr115: 1
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 10
  * debug: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-11-20&endday=2023-11-26&tree=all

---

## Comment 38 by orangefactor@bots.tld
*2023-12-04T06:29:28Z*

18 failures in 4108 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 11
* mozilla-central: 3
* mozilla-beta: 4

Platform and build breakdown:
* macosx1015-64-qr: 18
  * debug: 18

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-11-27&endday=2023-12-03&tree=all

---

## Comment 39 by orangefactor@bots.tld
*2023-12-11T06:04:59Z*

13 failures in 3671 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2
* mozilla-beta: 3
* autoland: 3
* try: 3
* mozilla-esr115: 2

Platform and build breakdown:
* macosx1015-64-qr: 13
  * debug: 13

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-12-04&endday=2023-12-10&tree=all

---

## Comment 40 by orangefactor@bots.tld
*2023-12-18T06:01:05Z*

17 failures in 4224 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 9
* mozilla-central: 3
* mozilla-beta: 1
* try: 2
* pine: 1
* mozilla-esr115: 1

Platform and build breakdown:
* macosx1015-64-qr: 17
  * debug: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-12-11&endday=2023-12-17&tree=all

---

## Comment 41 by orangefactor@bots.tld
*2023-12-25T06:08:25Z*

18 failures in 3349 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2
* autoland: 12
* mozilla-beta: 2
* try: 2

Platform and build breakdown:
* macosx1015-64-qr: 18
  * debug: 18

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-12-18&endday=2023-12-24&tree=all

---

## Comment 42 by orangefactor@bots.tld
*2024-01-01T06:07:05Z*

11 failures in 1162 pushes (0.009 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* try: 2
* pine: 1

Platform and build breakdown:
* macosx1015-64-qr: 11
  * debug: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2023-12-25&endday=2023-12-31&tree=all

---

## Comment 43 by orangefactor@bots.tld
*2024-01-08T06:05:10Z*

11 failures in 2274 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 4
* autoland: 6
* try: 1

Platform and build breakdown:
* macosx1015-64-qr: 11
  * debug: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-01-01&endday=2024-01-07&tree=all

---

## Comment 44 by orangefactor@bots.tld
*2024-01-15T06:13:54Z*

10 failures in 3217 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-central: 1
* mozilla-beta: 4

Platform and build breakdown:
* macosx1015-64-qr: 10
  * debug: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-01-08&endday=2024-01-14&tree=all

---

## Comment 45 by orangefactor@bots.tld
*2024-01-22T06:38:26Z*

5 failures in 3599 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* pine: 1

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-01-15&endday=2024-01-21&tree=all

---

## Comment 46 by orangefactor@bots.tld
*2024-01-29T06:29:20Z*

14 failures in 4034 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 9
* mozilla-central: 2
* mozilla-beta: 3

Platform and build breakdown:
* macosx1015-64-qr: 14
  * debug: 14

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-01-22&endday=2024-01-28&tree=all

---

## Comment 47 by orangefactor@bots.tld
*2024-02-05T06:01:07Z*

10 failures in 3952 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 2
* mozilla-beta: 3
* try: 2

Platform and build breakdown:
* macosx1015-64-qr: 10
  * debug: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-01-29&endday=2024-02-04&tree=all

---

## Comment 48 by orangefactor@bots.tld
*2024-02-12T06:09:51Z*

13 failures in 4009 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 3
* mozilla-esr115: 2
* mozilla-beta: 1
* autoland: 5
* try: 2

Platform and build breakdown:
* macosx1015-64-qr: 13
  * debug: 13

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-02-05&endday=2024-02-11&tree=all

---

## Comment 49 by orangefactor@bots.tld
*2024-02-19T06:22:31Z*

2 failures in 3125 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr115: 1
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 2
  * debug: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-02-12&endday=2024-02-18&tree=all

---

## Comment 50 by orangefactor@bots.tld
*2024-02-26T06:29:10Z*

5 failures in 3382 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1
* mozilla-esr115: 1

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-02-19&endday=2024-02-25&tree=all

---

## Comment 51 by orangefactor@bots.tld
*2024-03-04T06:38:16Z*

4 failures in 4052 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 3
* autoland: 1

Platform and build breakdown:
* macosx1015-64-qr: 4
  * debug: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-02-26&endday=2024-03-03&tree=all

---

## Comment 52 by orangefactor@bots.tld
*2024-03-11T06:39:43Z*

5 failures in 4198 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* mozilla-beta: 3
* autoland: 1

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-03-04&endday=2024-03-10&tree=all

---

## Comment 53 by orangefactor@bots.tld
*2024-03-18T06:56:12Z*

3 failures in 3849 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 2

Platform and build breakdown:
* macosx1015-64-qr: 3
  * debug: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-03-11&endday=2024-03-17&tree=all

---

## Comment 54 by orangefactor@bots.tld
*2024-03-25T06:01:11Z*

5 failures in 3791 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1
* mozilla-beta: 1
* mozilla-central: 3

Platform and build breakdown:
* macosx1015-64-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-03-18&endday=2024-03-24&tree=all

---

## Comment 55 by orangefactor@bots.tld
*2024-04-01T06:41:24Z*

1 failures in 3590 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* macosx1015-64-qr: 1
  * debug: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-03-25&endday=2024-03-31&tree=all

---

## Comment 56 by orangefactor@bots.tld
*2024-04-08T06:13:47Z*

1 failures in 3805 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform and build breakdown:
* macosx1015-64-qr: 1
  * debug: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-04-01&endday=2024-04-07&tree=all

---

## Comment 57 by jfkthame@gmail.com
*2024-04-15T16:04:23Z*

*** Bug 1882854 has been marked as a duplicate of this bug. ***

---

## Comment 58 by jfkthame@gmail.com
*2024-04-15T17:21:14Z*

It looks like we should be able to avoid the potential-deadlock warning here if we don't hold on to the font-family lock during the calls to ReadCMAP for the individual faces. If we take a local copy of the face array (with its own strong references) we can release the family lock before iterating over them.

---

## Comment 59 by jfkthame@gmail.com
*2024-04-15T17:22:47Z*

Created attachment 9396711
Bug 1824214 - Don't hold the font-family lock while reading individual faces' character maps. r=#gfx-reviewers

---

## Comment 60 by pulsebot@bmo.tld
*2024-04-15T20:19:42Z*

Pushed by jkew@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/40ab46dff151
Don't hold the font-family lock while reading individual faces' character maps. r=gfx-reviewers,lsalzman

---

## Comment 61 by csabou@mozilla.com
*2024-04-16T03:50:10Z*

https://hg.mozilla.org/mozilla-central/rev/40ab46dff151

---

## Comment 62 by orangefactor@bots.tld
*2024-04-22T06:34:47Z*

1 failures in 4252 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr115: 1

Platform and build breakdown:
* macosx1015-64-qr: 1
  * debug: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2024-04-15&endday=2024-04-21&tree=all

---

## Comment 63 by jfkthame@gmail.com
*2024-06-10T21:15:56Z*

*** Bug 1779167 has been marked as a duplicate of this bug. ***

---

## Comment 64 by orangefactor@bots.tld
*2025-11-24T06:41:39Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-esr115: 1

## Table
| |**1proc**|
|---|:-:|
|**macosx1015-x86_64/debug**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1824214&startday=2025-11-17&endday=2025-11-23&tree=all

---
