import os
import yaml
import requests # Use requests library for direct control
from tqdm import tqdm
import time
import json
import sys
import re
from typing import Optional, Dict, Any, List

# --- Configuration ---
# WARNING: Do not commit API keys to version control.
# Provide via env var (preferred):
# - OPENAI_API_KEY / CONCORD_LLM_API_KEY / API_KEY
API_KEY = (
    os.environ.get("OPENAI_API_KEY")
    or os.environ.get("CONCORD_LLM_API_KEY")
    or os.environ.get("API_KEY")
    or ""
)
# The full, final URL for the API endpoint
API_URL = "https://jeniya.cn/v1/chat/completions" 
MODEL_NAME = "gpt-5.2"
FORCE_UPDATE = os.environ.get("FORCE_UPDATE", "0") == "1"
RETRY_FAILED_ONLY = os.environ.get("RETRY_FAILED_ONLY", "0") == "1"  # Full rerun (do not filter by failed_cves.log)
# Optional: limit how many CVEs to process for a quick smoke test.
# Use 0 to mean "no limit". You can override via env var MAX_CVES.
MAX_CVES = int(os.environ.get("MAX_CVES", "0"))
PROGRESS_EVERY = int(os.environ.get("PROGRESS_EVERY", "25"))
LOG_EACH_CVE = os.environ.get("LOG_EACH_CVE", "0") == "1"

# --- File Paths ---
TEMPLATE_PATH = os.environ.get("TEMPLATE_PATH", "/home/ConCord/scripts/config/analysis_template_v6.yml")
REPORTS_DIR = "/home/ConCord/concurrency_cve_reports"
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/home/ConCord/concurrency_cve_formal_analysis_v6")

# --- Scheduling / long runs ---
# Useful for "run overnight": set START_DELAY_SECONDS to sleep before starting.
START_DELAY_SECONDS = int(os.environ.get("START_DELAY_SECONDS", "0"))

# --- Local patch context artifacts (generated offline under each CVE dir) ---
PATCH_CONTEXT_JSON_NAME = os.environ.get("PATCH_CONTEXT_JSON_NAME", "patch_context.json")
PATCH_DIFF_NAME = os.environ.get("PATCH_DIFF_NAME", "patch.diff")
USE_LOCAL_PATCH_CONTEXT = os.environ.get("USE_LOCAL_PATCH_CONTEXT", "1") == "1"
# Fallback: old online patch fetching (disabled by default; slow + can be blocked)
USE_REMOTE_PATCH_CONTENT = os.environ.get("USE_REMOTE_PATCH_CONTENT", "0") == "1"
REQUIRE_PATCH_CONTEXT = os.environ.get("REQUIRE_PATCH_CONTEXT", "1") == "1"
# Token budget: you said we can relax this a bit.
MAX_PATCH_CONTEXT_CHARS = int(os.environ.get("MAX_PATCH_CONTEXT_CHARS", "25000"))
MAX_COMMIT_MESSAGE_CHARS = int(os.environ.get("MAX_COMMIT_MESSAGE_CHARS", "2500"))

# --- Debug / test helpers ---
TARGET_CVE_ID = os.environ.get("TARGET_CVE_ID", "").strip()  # e.g., "CVE-2016-7916"
DEBUG_DUMP_PROMPT = os.environ.get("DEBUG_DUMP_PROMPT", "0") == "1"
DEBUG_PROMPT_DIR = os.environ.get("DEBUG_PROMPT_DIR", "/home/ConCord/analysis_results/llm_prompts")

# Auto-derive unknown_flags from fields set to "Unknown" (recommended for stability)
AUTO_UNKNOWN_FLAGS = os.environ.get("AUTO_UNKNOWN_FLAGS", "1") == "1"

# --- Labeling rules injection (strong tag constraints) ---
LABELING_RULES_PATH = os.environ.get("LABELING_RULES_PATH", "/home/ConCord/template.txt")
INCLUDE_LABELING_RULES = os.environ.get("INCLUDE_LABELING_RULES", "1") == "1"
MAX_LABELING_RULES_CHARS = int(os.environ.get("MAX_LABELING_RULES_CHARS", "20000"))


def log(msg, level="INFO"):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)

# --- Prompt Design ---
SYSTEM_PROMPT = """
You are an expert cybersecurity researcher specializing in Linux kernel and database concurrency vulnerabilities. 
Your task is to analyze a CVE using its English description PLUS the provided PATCH CONTEXT (derived from patch_context.json and commit message),
and fill out a formal YAML template with precise, structured information for a study.

CRITICAL:
- You MUST adhere strictly to the provided YAML structure.
- Do NOT output any comments (# ...), markdown fences, or extra text; output YAML only.
- For any field you cannot decide, use the explicit option \"Unknown\".
  - IMPORTANT: You may leave `unknown_flags` empty; it will be computed automatically by the pipeline based on which fields are Unknown.
- Use `d2_mechanism.evidence_spans` to justify `d2_mechanism.primary_mechanism` and EVERY item in `d2_mechanism.secondary_tags` with short verbatim quotes.
  - Each secondary tag must have at least one supporting span in either `commit_message` or `changed_lines`.
  - If you cannot find evidence, do NOT include that tag.
- The metadata fields (`system`, `publish_year`, `fix_year`, `severity`) are pre-filled by the pipeline. DO NOT change them unless clearly incorrect in the provided context.
"""

def load_template():
    """Loads the YAML template from the file."""
    try:
        with open(TEMPLATE_PATH, 'r') as f:
            return f.read()
    except FileNotFoundError:
        log(f"Template file not found: {TEMPLATE_PATH}", "ERROR")
        exit(1)

def find_cve_metadata_files(directory):
    """Recursively finds all 'metadata.json' files."""
    metadata_files = []
    for root, _, files in os.walk(directory):
        if "metadata.json" in files:
            metadata_files.append(os.path.join(root, "metadata.json"))
    return metadata_files


def _read_text_file(path: str, max_chars: Optional[int] = None) -> Optional[str]:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            txt = f.read()
        if max_chars is not None and len(txt) > max_chars:
            return txt[:max_chars] + "\n... (truncated)\n"
        return txt
    except FileNotFoundError:
        return None
    except Exception as e:
        log(f"Failed to read file {path}: {e}", "WARN")
        return None


def detect_system_from_path(metadata_path: str) -> str:
    """
    Infer system from reports dir layout: .../linux_kernel/... or .../mysql/... or .../firefox/...
    """
    p = metadata_path.lower()
    if "/linux_kernel/" in p:
        return "Linux"
    if "/mysql/" in p:
        return "MySQL"
    if "/firefox/" in p:
        return "Firefox"
    return "Unknown"


def extract_publish_year(metadata: Dict[str, Any]) -> str:
    """
    Extract year from metadata.cve.published if available.
    """
    try:
        published = metadata.get("cve", {}).get("published", "")
        m = re.match(r"^(\d{4})-", published)
        return m.group(1) if m else "Unknown"
    except Exception:
        return "Unknown"


def extract_cvss(metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract CVSS v3.1 base score and severity if present (NVD format).
    """
    score = "Unknown"
    sev = "Unknown"
    try:
        metrics = metadata.get("cve", {}).get("metrics", {})
        v31 = metrics.get("cvssMetricV31", []) or []
        # Prefer Primary
        best = None
        for item in v31:
            if item.get("type") == "Primary":
                best = item
                break
        if not best and v31:
            best = v31[0]
        if best:
            cvss = best.get("cvssData", {}) or {}
            score_val = cvss.get("baseScore", None)
            sev_val = cvss.get("baseSeverity", None)
            if score_val is not None:
                score = score_val
            if sev_val:
                sev = sev_val
    except Exception:
        pass
    return {"cvss_base_score": score, "cvss_severity": sev}


def extract_fix_year_from_patch_diff(cve_dir: str) -> str:
    """
    Best-effort: parse 'Date:' headers from patch.diff and choose the earliest year among patches.
    If unavailable, return Unknown.
    """
    patch_path = os.path.join(cve_dir, PATCH_DIFF_NAME)
    text = _read_text_file(patch_path, max_chars=200000)
    if not text:
        return "Unknown"
    years = []
    for ln in text.splitlines():
        if ln.startswith("Date:"):
            # common format: "Date: Thu, 12 Jan 2023 12:54:40 +0200"
            m = re.search(r"\b(19\d{2}|20\d{2})\b", ln)
            if m:
                years.append(int(m.group(1)))
    if not years:
        return "Unknown"
    return str(min(years))


def load_local_patch_context(cve_dir: str) -> Optional[Dict[str, Any]]:
    """
    Loads patch_context.json generated by our offline data collection pipeline.
    """
    path = os.path.join(cve_dir, PATCH_CONTEXT_JSON_NAME)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except Exception as e:
        log(f"Failed to load {path}: {e}", "WARN")
        return None


def _extract_email_commit_message(patch_content: str) -> str:
    """
    Parse email-style patch: return Subject + body until first 'diff --git'.
    """
    if not patch_content:
        return ""
    lines = patch_content.splitlines()
    subject_idx = None
    for i, ln in enumerate(lines[:250]):
        if ln.startswith("Subject:"):
            subject_idx = i
            break
    if subject_idx is None:
        return ""

    end_idx = None
    for j in range(subject_idx + 1, len(lines)):
        if lines[j].startswith("diff --git "):
            end_idx = j
            break
    if end_idx is None:
        end_idx = min(len(lines), subject_idx + 250)
    return "\n".join(lines[subject_idx:end_idx]).strip()


def compute_unknown_flags(doc: Any, base_path: str = "") -> List[str]:
    """
    Recursively compute unknown_flags by collecting field paths where value is:
    - the string "Unknown"
    - or a list containing "Unknown"
    We do NOT treat empty lists as unknown.
    """
    out: List[str] = []

    def join_path(p: str, k: str) -> str:
        return f"{p}.{k}" if p else k

    if isinstance(doc, dict):
        for k, v in doc.items():
            # unknown_flags itself is derived
            if k == "unknown_flags":
                continue
            out.extend(compute_unknown_flags(v, join_path(base_path, str(k))))
        return out

    if isinstance(doc, list):
        if any(isinstance(x, str) and x == "Unknown" for x in doc):
            if base_path:
                out.append(base_path)
        # We don't add nested indices; keep paths coarse for study flags.
        return out

    if isinstance(doc, str) and doc == "Unknown":
        if base_path:
            out.append(base_path)
        return out

    return out


def load_labeling_rules_text() -> str:
    """
    Load labeling rules from LABELING_RULES_PATH and extract the section starting at
    'LABELING RULES' if present. This is appended to the USER_PROMPT to strongly
    constrain labels/tags using evidence-triggered definitions.
    """
    if not INCLUDE_LABELING_RULES:
        return ""
    txt = _read_text_file(LABELING_RULES_PATH, max_chars=MAX_LABELING_RULES_CHARS)
    if not txt:
        return ""
    idx = txt.find("LABELING RULES")
    if idx >= 0:
        txt = txt[idx:]

    # Trim trailing "helper" paragraphs that are not part of strict rules.
    stop_prefixes = (
        "你把上面这段",
        "如果你希望我进一步",
        "--- END LABELING RULES ---",
    )
    lines = txt.splitlines()
    trimmed: List[str] = []
    for ln in lines:
        if any(ln.strip().startswith(p) for p in stop_prefixes):
            break
        trimmed.append(ln)
    txt = "\n".join(trimmed).strip()

    # Keep it bounded (still allow override via env)
    if len(txt) > MAX_LABELING_RULES_CHARS:
        txt = txt[:MAX_LABELING_RULES_CHARS] + "\n... (truncated)\n"
    return txt.strip()


def extract_commit_messages_from_patch_diff(cve_dir: str) -> List[Dict[str, str]]:
    """
    Extract commit message blocks from patch.diff (email-style patch content).
    Returns list of {source_url, message}.
    """
    patch_path = os.path.join(cve_dir, PATCH_DIFF_NAME)
    text = _read_text_file(patch_path, max_chars=250000)
    if not text:
        return []

    # Split by our marker line: '# --- Patch fetched from: <url> ---'
    parts = re.split(r"\n# --- Patch fetched from:\s*(.*?)\s*---\n", text)
    if len(parts) <= 1:
        msg = _extract_email_commit_message(text)
        if not msg:
            return []
        if len(msg) > MAX_COMMIT_MESSAGE_CHARS:
            msg = msg[:MAX_COMMIT_MESSAGE_CHARS] + "\n... (truncated)\n"
        return [{"source_url": "", "message": msg}]

    out: List[Dict[str, str]] = []
    for i in range(1, len(parts), 2):
        url = parts[i].strip()
        content = parts[i + 1] if (i + 1) < len(parts) else ""
        msg = _extract_email_commit_message(content)
        if not msg:
            continue
        if len(msg) > MAX_COMMIT_MESSAGE_CHARS:
            msg = msg[:MAX_COMMIT_MESSAGE_CHARS] + "\n... (truncated)\n"
        out.append({"source_url": url, "message": msg})
    return out


def build_patch_context_brief(patch_ctx: Dict[str, Any], commit_msgs: List[Dict[str, str]]) -> str:
    """
    Build a token-conscious context derived primarily from patch_context.json,
    plus commit messages extracted from patch.diff.
    """
    if not patch_ctx:
        return ""

    msg_map = {m.get("source_url", ""): m.get("message", "") for m in (commit_msgs or [])}
    keyword_blacklist = {"if", "switch", "for", "while", "do"}

    chunks: List[str] = []
    chunks.append("PATCH_CONTEXT (condensed from patch_context.json + commit messages)\n")

    for si, sec in enumerate(patch_ctx.get("sections", []) or [], 1):
        source_url = sec.get("source_url", "") or ""
        gh = sec.get("github", {}) or {}
        sha = gh.get("sha", "") or ""
        parent_sha = gh.get("parent_sha", "") or ""

        chunks.append(f"\n[Section {si}]\n")
        if source_url:
            chunks.append(f"- source_url: {source_url}\n")
        if sha:
            chunks.append(f"- sha: {sha}\n")
        if parent_sha:
            chunks.append(f"- parent_sha: {parent_sha}\n")

        msg = msg_map.get(source_url, "")
        if msg:
            chunks.append("\nCommit message:\n")
            chunks.append(msg.strip() + "\n")

        for f in (sec.get("files", []) or []):
            path = f.get("path", "")
            if not path:
                continue
            chunks.append(f"\nFile: {path}\n")

            changed = f.get("changed_lines", []) or []
            if changed:
                chunks.append("Changed lines (trimmed):\n")
                for ln in changed[:40]:
                    chunks.append(ln + "\n")
                if len(changed) > 40:
                    chunks.append("... (truncated)\n")

            # Prefer first non-keyword function; otherwise skip function body to reduce noise.
            def _pick_primary(funcs: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
                for fn in funcs:
                    name = (fn.get("name") or "").strip()
                    if not name:
                        continue
                    if name in keyword_blacklist:
                        continue
                    return fn
                return None

            after_funcs = ((f.get("after") or {}).get("functions") or [])
            before_funcs = ((f.get("before") or {}).get("functions") or [])

            af = _pick_primary(after_funcs)
            bf = _pick_primary(before_funcs)

            if af:
                chunks.append(f"\nAfter function: {af.get('name','')} (L{af.get('start_line','?')}-L{af.get('end_line','?')})\n")
                code = (af.get("code") or "").strip()
                if code:
                    if len(code) > 3000:
                        code = code[:3000] + "\n/* ... truncated ... */"
                    chunks.append(code + "\n")

            if bf:
                chunks.append(f"\nBefore function: {bf.get('name','')} (L{bf.get('start_line','?')}-L{bf.get('end_line','?')})\n")
                code = (bf.get("code") or "").strip()
                if code:
                    if len(code) > 3000:
                        code = code[:3000] + "\n/* ... truncated ... */"
                    chunks.append(code + "\n")

            # Symbols: names only (definitions in JSON are too long)
            after_syms = ((f.get("after") or {}).get("symbols") or [])
            if after_syms:
                chunks.append("\nKey symbols (after) [names only]:\n")
                for sym in after_syms[:8]:
                    chunks.append(f"- {sym.get('kind','')} {sym.get('name','')} @ {sym.get('file','')}\n")

    text = "".join(chunks)
    if len(text) > MAX_PATCH_CONTEXT_CHARS:
        return text[:MAX_PATCH_CONTEXT_CHARS] + "\n... (truncated)\n"
    return text


def get_patch_content(metadata):
    """
    Attempts to fetch patch content from references in the metadata.
    Prioritizes git.kernel.org and github.com links.
    Returns truncated patch content or None.
    """
    references = metadata.get("cve", {}).get("references", [])
    patch_content = ""
    
    # Sort references to prioritize 'Patch' tagged ones or known domains
    # But simple iteration is usually enough.
    
    for ref in references:
        url = ref.get("url", "")
        if not url:
            continue
            
        # Strategy for GitHub
        if "github.com" in url and "/commit/" in url:
            if not url.endswith(".patch") and not url.endswith(".diff"):
                patch_url = url + ".patch"
            else:
                patch_url = url
            
            try:
                log(f"Fetching patch from GitHub: {patch_url}")
                resp = requests.get(patch_url, timeout=10)
                if resp.status_code == 200:
                    patch_content += f"\n--- Patch from {url} ---\n"
                    patch_content += resp.text[:10000] # Limit per patch
                    if len(resp.text) > 10000: patch_content += "\n... (truncated)"
                    break # Found a patch, maybe stop or continue? Let's stop after one good patch to save tokens.
            except Exception as e:
                log(f"Failed to fetch GitHub patch: {e}", "WARN")

        # Strategy for git.kernel.org
        elif "git.kernel.org" in url and ("/c/" in url or "commit/?id=" in url):
            # Resolve redirect first to get full URL if it's a short link
            try:
                # We need to handle the redirect to convert /c/hash to commit/?id=hash
                # But we can also just try to guess the hash.
                
                # Regex to extract hash
                hash_match = re.search(r"(?:/c/|id=)([0-9a-f]{40})", url)
                if hash_match:
                    commit_hash = hash_match.group(1)
                    # Construct generic patch URL for kernel.org (this is a bit heuristic but works for many repos)
                    # However, the repo path varies. 
                    # Best bet: Follow redirect of the original URL, then modify the resulting URL.
                    
                    log(f"Resolving kernel.org URL: {url}")
                    head_resp = requests.head(url, allow_redirects=True, timeout=10)
                    final_url = head_resp.url
                    
                    if "commit/?id=" in final_url:
                        patch_url = final_url.replace("commit/?id=", "patch/?id=")
                        log(f"Fetching patch from kernel.org: {patch_url}")
                        resp = requests.get(patch_url, timeout=10)
                        if resp.status_code == 200:
                            patch_content += f"\n--- Patch from {url} ---\n"
                            patch_content += resp.text[:10000]
                            if len(resp.text) > 10000: patch_content += "\n... (truncated)"
                            break
            except Exception as e:
                log(f"Failed to fetch kernel.org patch: {e}", "WARN")
    
    return patch_content if patch_content else None

def analyze_cve_with_llm(cve_id, cve_description, template_yaml, patch_context_text=None, retries=3, delay=5):
    """
    Analyzes a single CVE description using the requests library to mimic curl.
    """
    labeling_rules = load_labeling_rules_text()
    labeling_rules_block = ""
    if labeling_rules:
        labeling_rules_block = (
            "\n--- LABELING RULES (STRICT; evidence-triggered) ---\n"
            + labeling_rules
            + "\n--- END LABELING RULES ---\n"
        )

    user_prompt = f"""
    Here is the YAML document skeleton you MUST fill. The `cve_id` for this analysis is `{cve_id}`.
    You must keep the structure and only fill values.

    **CRITICAL INSTRUCTION: Controlled vocabularies**
    You must choose values from these vocabularies (or \"Unknown\" if insufficient evidence):

    1. `d2_mechanism.primary_mechanism`:
       [Deadlock, MemoryOrderFailure, LifecycleCoordinationFailure, StateGateFailure, MutualExclusionFailure, Unknown]

    2. `d2_mechanism.secondary_tags` (0..k):
       Use ONLY from:
       [cross_thread_ordering, async_dispatch_semantics, interrupt_context, teardown_cliff, refcount_protocol,
        registration_protocol, drain_barrier, wrong_scope_locking, wrong_lock_variant, lock_ordering_issue,
        readiness_gate, state_machine_transition, check_then_act_window]
       If you cannot justify a tag with evidence_spans, do not include it.

    3. `violation_form`:
       [AtomicityViolation, OrderViolation, DataRace, Deadlock, Unknown]

    4. `vulnerability_type`:
       [Use-After-Free, Deadlock, Data-Race, Null-Pointer-Dereference, Double-Free, Resource-Leak,
        Logical-Deadlock, Incorrect-Synchronization, Other, Unknown]

    5. `trigger.actor_role_pair`:
       [Worker-Worker, Worker-Cleanup, Worker-Interrupt, Worker-CallbackTimer, Worker-ErrorHandling, Other, Unknown]

    6. `trigger.async_boundary_present` and `trigger.cleanup_phase_involved`:
       [true, false, Unknown]

    7. `primitive_visibility`:
       [Tier3_Explicit, Tier2_ImplicitAPI, Tier1_AdHoc, Unknown]

    8. `protocol_level`:
       [Level-0, Level-1, Level-2, Unknown]
       (Site-count based: Single-site, Two-site, or Multi-site)

    9. `synchronization_scope`:
       [Intra-procedural, Inter-procedural, Inter-file, Unknown]
       (Analysis boundary: Single function, Cross-function/Same-file, or Cross-file)
       Hard rules:
       - If proving the SAME core pointer/object (e.g., UAF use/free) requires crossing function/file, it is NOT Intra.
       - If key sync events do not close within a single function body, it is at least Inter-procedural (Inter-file if across files).

    10. `fix_strategy.superclass`:
       [Mutex, Wait/Drain, Gating, Ordering, Refactor, Unknown]
       (See Labeling Rules for strict definitions. If 'Refactor', fill `refactor_desc`)

    {labeling_rules_block}

    --- YAML SKELETON (fill this) ---
    ```yaml
    {template_yaml}
    ```
    --- END YAML SKELETON ---

    Now, analyze the following CVE description and patch context:

    --- CVE DESCRIPTION ---
    {cve_description}
    --- END CVE DESCRIPTION ---
    """

    if patch_context_text:
        user_prompt += f"""
    --- PATCH CONTEXT (Condensed) ---
    {patch_context_text}
    --- END PATCH CONTEXT ---
    """

    user_prompt += """
    Based on your analysis, provide ONLY the completed YAML document.
    """

    if DEBUG_DUMP_PROMPT:
        try:
            os.makedirs(DEBUG_PROMPT_DIR, exist_ok=True)
            ts = time.strftime("%Y%m%d-%H%M%S")
            out_path = os.path.join(DEBUG_PROMPT_DIR, f"{cve_id}_{ts}.prompt.txt")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write("=== SYSTEM_PROMPT ===\n")
                f.write(SYSTEM_PROMPT.strip() + "\n\n")
                f.write("=== USER_PROMPT ===\n")
                f.write(user_prompt.strip() + "\n")
            log(f"{cve_id} dumped prompts to: {out_path}")
        except Exception as e:
            log(f"{cve_id} failed to dump prompts: {e}", "WARN")

    log(f"Preparing request payload: {cve_id}")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.1,
        "max_tokens": 6144, # Allow a bit more room for stricter rules + evidence spans
    }

    for attempt in range(retries):
        try:
            log(f"{cve_id} attempt {attempt + 1}/{retries}: POST {API_URL}")
            start_time = time.time()
            response = requests.post(API_URL, headers=headers, json=payload, timeout=300.0)
            elapsed = time.time() - start_time
            log(f"{cve_id} response: {response.status_code} in {elapsed:.2f}s")
            
            response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)

            # Extract content from the JSON response
            # Keep logs minimal; only log parse step on failures.
            response_json = response.json()
            content = response_json["choices"][0]["message"]["content"].strip()
            
            # Remove <think> tags if present
            content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL).strip()

            # Robustly extract YAML block using regex
            yaml_match = re.search(r"```(?:yaml)?\s*(.*?)\s*```", content, re.DOTALL)
            if yaml_match:
                content = yaml_match.group(1).strip()
            
            # Validate that the content is parseable YAML
            try:
                yaml.safe_load(content)
                return content
            except yaml.YAMLError as e:
                log(f"{cve_id} invalid YAML on attempt {attempt + 1}: {e}", "WARN")
                log(f"{cve_id} raw snippet (first 500 chars): {content[:500]}...", "WARN")
                continue

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                log(f"{cve_id} rate limited (429). Backing off.", "WARN")
                # Exponential backoff for rate limiting: 60s, 120s, 240s
                long_delay = 60 * (2 ** attempt) 
                log(f"{cve_id} retrying in {long_delay}s", "WARN")
                time.sleep(long_delay)
            else:
                log(f"{cve_id} HTTP error on attempt {attempt + 1}: {e}", "WARN")
                log(f"{cve_id} retrying in {delay}s", "WARN")
                time.sleep(delay)

        except requests.exceptions.RequestException as e:
            log(f"{cve_id} network error on attempt {attempt + 1}: {e}", "WARN")
            log(f"{cve_id} retrying in {delay}s", "WARN")
            time.sleep(delay)
        except (KeyError, IndexError) as e:
            log(f"{cve_id} unexpected JSON response structure: {e}", "ERROR")
            log(f"{cve_id} full response: {response.text[:1000]}...", "ERROR")
            break
        except Exception as e:
            log(f"{cve_id} unexpected error on attempt {attempt + 1}: {e}", "ERROR")
            break

    log(f"{cve_id} failed after {retries} attempts", "ERROR")
    return None


def main():
    """
    Main function to orchestrate the CVE analysis workflow.
    """
    # Ensure stdout is line-buffered (helps when redirected to file).
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except Exception:
        pass

    if START_DELAY_SECONDS > 0:
        log(f"Delaying start for START_DELAY_SECONDS={START_DELAY_SECONDS} seconds (run overnight scheduling).")
        time.sleep(START_DELAY_SECONDS)

    if not API_KEY:
        log(
            "Missing API key. Set env var OPENAI_API_KEY (or CONCORD_LLM_API_KEY / API_KEY) before running.",
            "ERROR",
        )
        return

    log("Starting V5 analysis workflow (Single-threaded)...")
    
    template_content = load_template()
    log(f"Loaded analysis template: {TEMPLATE_PATH}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    log(f"Output directory: {OUTPUT_DIR}")

    all_metadata_files = find_cve_metadata_files(REPORTS_DIR)
    if not all_metadata_files:
        log(f"No 'metadata.json' files found in '{REPORTS_DIR}'.", "ERROR")
        return
    
    # Filter for failed CVEs if requested
    if RETRY_FAILED_ONLY:
        failed_log_path = os.path.join(OUTPUT_DIR, "failed_cves.log")
        if os.path.exists(failed_log_path):
            print(f"Loading failed CVEs from {failed_log_path}...")
            with open(failed_log_path, 'r') as f:
                failed_cve_ids = set(line.strip() for line in f if line.strip())
            
            original_count = len(all_metadata_files)
            all_metadata_files = [
                path for path in all_metadata_files 
                if os.path.basename(os.path.dirname(path)) in failed_cve_ids
            ]
            print(f"Filtered from {original_count} to {len(all_metadata_files)} CVEs based on failed log.")
        else:
            print(f"Warning: RETRY_FAILED_ONLY is True but '{failed_log_path}' not found. Processing all.")

    if MAX_CVES > 0:
        all_metadata_files = all_metadata_files[:MAX_CVES]

    log(f"Found {len(all_metadata_files)} CVEs to analyze.")

    failed_cves = []
    skipped_no_patch_context = 0
    analyzed_with_patch_context = 0
    
    log("Processing CVEs...")
    processed_count = 0
    for metadata_path in tqdm(all_metadata_files, desc="Analyzing CVEs"):
        processed_count += 1
        cve_id = os.path.basename(os.path.dirname(metadata_path))
        
        if TARGET_CVE_ID and cve_id != TARGET_CVE_ID:
            continue
        if LOG_EACH_CVE or processed_count == 1 or (processed_count % PROGRESS_EVERY == 0):
            log(f"Progress {processed_count}/{len(all_metadata_files)}: {cve_id}")

        output_filename = f"{cve_id}.yml"
        output_path = os.path.join(OUTPUT_DIR, output_filename)

        if os.path.exists(output_path) and not FORCE_UPDATE:
            if os.path.getsize(output_path) > 0:
                continue

        try:
            with open(metadata_path, 'r', encoding='utf-8') as f:
                metadata = json.load(f)
            
            description = ""
            for desc in metadata.get("cve", {}).get("descriptions", []):
                if desc.get("lang") == "en":
                    description = desc.get("value", "")
                    break
            
            if not description:
                log(f"{cve_id} skipping: no English description", "WARN")
                continue

            base_template = yaml.safe_load(load_template())
            cve_dir = os.path.dirname(metadata_path)
            base_template["cve_id"] = cve_id
            base_template["system"] = detect_system_from_path(metadata_path)
            base_template["publish_year"] = extract_publish_year(metadata)
            base_template["fix_year"] = extract_fix_year_from_patch_diff(cve_dir)
            base_template["severity"] = extract_cvss(metadata)
            template_yaml = yaml.safe_dump(base_template, sort_keys=False, allow_unicode=True)

            patch_context_text = None
            if USE_LOCAL_PATCH_CONTEXT:
                patch_ctx = load_local_patch_context(cve_dir)
                if patch_ctx:
                    commit_msgs = extract_commit_messages_from_patch_diff(cve_dir)
                    patch_context_text = build_patch_context_brief(patch_ctx, commit_msgs)
                    if patch_context_text:
                        analyzed_with_patch_context += 1

            if REQUIRE_PATCH_CONTEXT and not patch_context_text:
                skipped_no_patch_context += 1
                continue

        except Exception as e:
            log(f"{cve_id} metadata error: {e}", "ERROR")
            continue

        formal_analysis_yaml = analyze_cve_with_llm(cve_id, description, template_yaml, patch_context_text=patch_context_text)

        if formal_analysis_yaml:
            try:
                if AUTO_UNKNOWN_FLAGS:
                    doc = yaml.safe_load(formal_analysis_yaml)
                    if isinstance(doc, dict):
                        flags = sorted(set(compute_unknown_flags(doc)))
                        doc["unknown_flags"] = flags
                        formal_analysis_yaml = yaml.safe_dump(doc, sort_keys=False, allow_unicode=True)
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(formal_analysis_yaml)
            except Exception as e:
                log(f"{cve_id} write error: {e}", "ERROR")
        else:
            failed_cves.append(cve_id)

    log("CVE analysis workflow completed.")
    log(f"Summary: analyzed={analyzed_with_patch_context}, skipped={skipped_no_patch_context}, failed={len(failed_cves)}")
    if failed_cves:
        failed_log_path = os.path.join(OUTPUT_DIR, "failed_cves.log")
        with open(failed_log_path, 'w') as f:
            for cve in sorted(failed_cves):
                f.write(f"{cve}\n")
        log(f"Recorded {len(failed_cves)} failed CVEs to {failed_log_path}")


if __name__ == "__main__":
    main()
