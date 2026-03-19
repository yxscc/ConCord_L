# 🚀 ConCord Quick Run Guide (v2.0)

This document provides the latest, simplest end-to-end workflow for running the `ConCord` analyzer.

---

## 1. Environment Setup

Before running the analysis, ensure your environment meets the following requirements:

1.  **Activate the Conda environment**: core dependencies are in `llm4con`.
```bash
    source $(conda info --base)/etc/profile.d/conda.sh
    conda activate llm4con
    ```

> You can also use the wrapper script: `/home/ConCord/scripts/run_llm4con.sh <command...>`

2.  **Install Python dependencies**: ensure the Gremlin Python client is installed.
    ```bash
    pip install gremlinpython
    ```

---

## 2. Run in One Step

The full pipeline is wrapped in `concord/main.py`. You only need to provide a C source file path.

**Command format**:
```bash
python3 /home/ConCord/concord/main.py -t /path/to/your_c_file.c --spec /path/to/your_spec.concord
```

**Example**:
Analyze `test_cases/spawn_simple.c`:

```bash
python3 /home/ConCord/concord/main.py -t /home/ConCord/test_samples/simple_concurrent.c --spec-dir /home/ConCord/specs
```

---

## 3. Expected Output

After running the example, you should see output similar to the following:

```log
# 1. C2Graph is invoked
Running C2Graph on: /home/ConCord/test_cases/spawn_simple.c
Executing C2Graph script...
--- C2Graph stdout ---
...
there are 1 files need to handle.
...
./spawn_simple.c starts to build at ...
./spawn_simple.c buildAst success at ...
...
C2Graph config restored.

# 2. Load CPG from Gremlin Server
[Step 1] Connecting to Gremlin Server at 211.71.15.47:7687...
✓ Connection successful.
[Step 2] Loading CPG from server...
✓ CPG loaded (63 nodes, 83 edges).

# 3. CCPGBuilder starts
[Step 3] Building CCPG from CPG...
...
[Phase 4/6] ACFG边构建
  Building ACFG edges (pthread model)...
    Built 2 function-name to node mappings.
    [ACFG] Spawn-Edge: 12 -> worker_thread
  ACFG edges done. Created 1 Spawn-Edge and 0 Sync-Barrier-Edge.
...
CCPG构建完成！
...

# 4. Data race results
[Step 4] Finding data races...
✓ No data races found.
```

---

## 4. How It Works

When you run `python3 concord/main.py <C_FILE_PATH>`, the following happens:

1. `main.py` temporarily updates `C2Graph/config.json` to point to your target file.
2. It invokes `scripts/run_c2graph.sh`.
3. `run_c2graph.sh` starts the Java-based `C2Graph` with the correct classpath.
4. `C2Graph` parses the C code and uploads the CPG to the remote Gremlin Server.
5. `main.py` loads the CPG via `GremlinWebSocketLoader`.
6. `main.py` initializes `CCPGBuilder` and passes the CPG to it.
7. `CCPGBuilder` runs a multi-stage pipeline to augment the graph (e.g., Spawn-Edges).
8. `main.py` calls `.find_races()` on the CCPG and prints results.
9. `C2Graph/config.json` is restored afterward.

---

## 5. Analyze Your Own Project

1. Place your C project anywhere accessible to `ConCord`.
2. Run the command below with your file path:

```bash
    # Activate environment
    source $(conda info --base)/etc/profile.d/conda.sh
    conda activate llm4con

    # Run analysis (replace with your path)
    python3 /home/ConCord/concord/main.py /path/to/your/project/main.c
    ```

> **Note**: `C2Graph` uses a single-use config. Each run clears the remote database and uploads a fresh graph.

---

## 6. Write Your First TAS Query

`ConCord` is centered around the TAS (Transactional Async Specification) model. You can use `atomic_transaction()` to detect logical atomicity violations.

Below is an example of adding a custom query at the end of `main.py`:

```python
# concord/main.py

# ... (imports) ...
from concord.dsl.query import Query
from concord.dsl.event_query import EventPattern
from concord.ccpg.event import EventType

def main():