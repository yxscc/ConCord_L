# Dynamic Kernel Concurrency Tool Artifact Audit

This note records local artifact checks for dynamic kernel concurrency tools mentioned by reviewers. These tools are not direct static warning baselines for ConGQL; the audit focuses on artifact availability, local build feasibility, and why their metrics are complementary.

## CARDSHARK

- Repository: `https://github.com/keymaker-arch/CARDSHARK`
- Local path: `experiments/baselines/dynamic_tools/CARDSHARK`
- Checked commit: `bdfef91`
- Tool type: concurrency bug triggering/stabilization for known bugs with per-bug reproducers.
- README status: only contains the project title.

### Local Build Smoke

Command:

```bash
cd experiments/baselines/dynamic_tools/CARDSHARK/src
make clean && make
make -k
```

Result:

- Source targets: 12 per-bug libraries.
- Built executable binaries: 10.
- Failed or partial targets: 2.

Executable targets:

- `cve-2017-15265`
- `cve-2017-2636`
- `cve-2017-7533`
- `cve-2022-1729`
- `cve-2023-31083`
- `f2fs_remount`
- `gms_mx`
- `kvm_create_vcpu`
- `snd_seq_timer`
- `trace_syn`

Failed or partial targets:

- `cve-2021-32606`: fails because the host lacks `linux/can/isotp.h`.
- `cve-2021-26708`: fails because the host kernel headers do not define `VMADDR_CID_LOCAL`.

Inert argument smoke:

```bash
for f in bin/*; do
  if test -x "$f"; then
    "$f" noop
  fi
done
```

All executable binaries started and returned `[-] wrong argument`. We did not run `cardshark`, `blindshark`, or `unalign` modes because they invoke bug-specific kernel reproducers and may require a vulnerable kernel or crash the host.

### Rebuttal Interpretation

CARDSHARK has a public artifact that can be partially built locally, but the artifact is organized as per-bug trigger programs. It is not a source-level detector and does not produce warnings over a patch-grounded benchmark. Its appropriate comparison point is triggering/stabilization of already-known concurrency bugs, not static recall or precision.

## Snowboard

- Repository: `https://github.com/rssys/snowboard`
- Local path: `experiments/baselines/dynamic_tools/snowboard`
- Checked commit: `3295f82`
- Tool type: dynamic kernel concurrency testing through systematic inter-thread communication analysis.
- README status: complete artifact workflow; official small workload is 100 sequential inputs and is documented as requiring roughly 16GB memory and 50GB disk.

### Local Build And Run Smoke

Host context:

- OS: Ubuntu 20.04.6, while the artifact recommends Ubuntu 18.04.
- Available storage before the run was sufficient for the small artifact data, but `/dev/shm` was only 64MB.
- Artifact data downloaded successfully: testsuite, Linux 5.12-rc3 support files, and PMC data.

Build fixes needed on this host:

- The host was missing `/bin/echo`; apt hooks expected it, so a compatibility symlink to `/usr/bin/echo` was added.
- The artifact's GCC 5.4 build failed under the inherited `LIBRARY_PATH` and modern C++ defaults. A minimal GCC 5.4 build succeeded with a clean compiler environment, `CXX="g++ -std=gnu++98"`, `--disable-bootstrap`, and unnecessary runtime libraries disabled.
- The VMM/QEMU link failed on modern glibc because `major`, `minor`, and `makedev` require `<sys/sysmacros.h>`. A one-line compatibility include was added to `vmm/src/hw/9pfs/virtio-9p.c`.
- Bundled Redis 6.2.4 initially failed against jemalloc headers; rebuilding with `MALLOC=libc` succeeded.

Sequential-analysis smoke:

```bash
cd experiments/baselines/dynamic_tools/snowboard
source scripts/common.sh
export SNOWBOARD_STORAGE=/home/ConCord/experiments/baselines/results/snowboard_storage
export SKI_TMP=/home/ConCord/experiments/baselines/results/snowboard_tmp
source tools/gcc/env.sh
source vmm/env.sh
source tools/redis/env.sh
cd scripts/test
./run-all.sh 100 100
```

Result:

- The first attempt failed before VM execution because the script copies the 5.1GB VM snapshot to `/dev/shm/ski` by default.
- Re-running with `SKI_TMP` on `/home` succeeded for one sequential input.
- Output directory: `experiments/baselines/results/snowboard_storage/sequential-analysis-2026-05-26-20-13-07`.
- The run produced CPU0/CPU1 traces, shared-access data, a memory dictionary, and PMC analysis files.
- The generated PMC files contained 26,812 lines total; `uncommon-ins-pair.txt` contained 861 candidate instruction pairs.

Concurrent-testing smoke:

```bash
cd experiments/baselines/dynamic_tools/snowboard
source scripts/common.sh
export SNOWBOARD_STORAGE=/home/ConCord/experiments/baselines/results/snowboard_storage
export SKI_TMP=/home/ConCord/experiments/baselines/results/snowboard_tmp
source tools/redis/env.sh
cd scripts/test
printf "5\n" | python3 ./generator.py /home/ConCord/experiments/baselines/results/snowboard_storage/sequential-analysis-2026-05-26-20-13-07
rq worker --burst --url "$REDIS_URL" ins-pair
```

Result:

- Strategy 5 (`M-INS-PAIR`) generated 2 Redis jobs from the one-input sequential analysis.
- The worker entered SKI/QEMU execution and produced concurrent-test artifacts.
- Output directory: `experiments/baselines/results/snowboard_storage/concurrent-test-2026-05-26-20-17-34`.
- The partial worker run was stopped after it exceeded the intended smoke scope.
- The run produced `20260526_201741_forkall_race_detector.txt` with 187,450 lines and `20260526_201741_forkall_parameters.txt` with 10,916 lines.
- No kernel panic, KASAN, or `BUG:` output was observed in the smoke logs. The output is Snowboard's dynamic race-candidate format, not a source-level warning list.

### Rebuttal Interpretation

Snowboard has a public artifact and can be made to run locally with compatibility fixes. However, even the official small workload is a dynamic testing campaign over bundled Syzkaller-style inputs and a Linux 5.12-rc3 VM snapshot, not an analysis over ConGQL's patch-grounded benchmark modules. Its output consists of runtime traces, PMC/race-detector records, and possible crash evidence. This supports an applicability comparison, but not a direct recall/precision baseline against ConGQL warnings.

Raw Snowboard logs should not be pasted into paper artifacts without redaction because the original scripts print the full shell environment.
