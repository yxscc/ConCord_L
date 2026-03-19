# Comments for MOZILLA-1995471

## Comment 0 by mh+mozilla@glandium.org
*2025-10-21T05:07:15Z*

Building with rustc 1.89 on CI fails with:
```
[task 2025-10-21T04:40:53.178+00:00] 04:40:53    ERROR -  error: struct `TracesData` is never constructed
[task 2025-10-21T04:40:53.178+00:00] 04:40:53     INFO -    --> /builds/worker/checkouts/gecko/third_party/opentelemetry-cpp/third_party/opentelemetry-proto/opentelemetry.proto.trace.v1.rs:14:12
[task 2025-10-21T04:40:53.179+00:00] 04:40:53     INFO -     |
[task 2025-10-21T04:40:53.179+00:00] 04:40:53     INFO -  14 | pub struct TracesData {
[task 2025-10-21T04:40:53.179+00:00] 04:40:53     INFO -     |            ^^^^^^^^^^
[task 2025-10-21T04:40:53.179+00:00] 04:40:53     INFO -     |
[task 2025-10-21T04:40:53.179+00:00] 04:40:53     INFO -     = note: `-D dead-code` implied by `-D warnings`
[task 2025-10-21T04:40:53.179+00:00] 04:40:53     INFO -     = help: to override `-D warnings` add `#[allow(dead_code)]`
[task 2025-10-21T04:40:53.180+00:00] 04:40:53    ERROR -  error: struct `ExportTraceServiceResponse` is never constructed
[task 2025-10-21T04:40:53.180+00:00] 04:40:53     INFO -    --> /builds/worker/checkouts/gecko/third_party/opentelemetry-cpp/third_party/opentelemetry-proto/opentelemetry.proto.collector.trace.v1.rs:17:12
[task 2025-10-21T04:40:53.180+00:00] 04:40:53     INFO -     |
[task 2025-10-21T04:40:53.180+00:00] 04:40:53     INFO -  17 | pub struct ExportTraceServiceResponse {
[task 2025-10-21T04:40:53.181+00:00] 04:40:53     INFO -     |            ^^^^^^^^^^^^^^^^^^^^^^^^^^
[task 2025-10-21T04:40:53.181+00:00] 04:40:53    ERROR -  error: struct `ExportTracePartialSuccess` is never constructed
[task 2025-10-21T04:40:53.181+00:00] 04:40:53     INFO -    --> /builds/worker/checkouts/gecko/third_party/opentelemetry-cpp/third_party/opentelemetry-proto/opentelemetry.proto.collector.trace.v1.rs:38:12
[task 2025-10-21T04:40:53.181+00:00] 04:40:53     INFO -     |
[task 2025-10-21T04:40:53.181+00:00] 04:40:53     INFO -  38 | pub struct ExportTracePartialSuccess {
[task 2025-10-21T04:40:53.181+00:00] 04:40:53     INFO -     |            ^^^^^^^^^^^^^^^^^^^^^^^^^
[task 2025-10-21T04:40:53.181+00:00] 04:40:53    ERROR -  error: could not compile `gecko-trace` (lib) due to 3 previous errors
```

---

## Comment 1 by mh+mozilla@glandium.org
*2025-10-21T05:20:40Z*

Created attachment 9521273
Bug 1995471 - Ignore third-party code warnings from opentelemetry.

---

## Comment 2 by pulsebot@bmo.tld
*2025-10-21T07:38:55Z*

Pushed by mh@glandium.org:
https://github.com/mozilla-firefox/firefox/commit/a0615e8f30d3
https://hg.mozilla.org/integration/autoland/rev/31fcbb7dc3fb
Ignore third-party code warnings from opentelemetry. r=jari

---

## Comment 3 by smolnar@mozilla.com
*2025-10-21T20:30:47Z*

https://hg.mozilla.org/mozilla-central/rev/31fcbb7dc3fb

---
