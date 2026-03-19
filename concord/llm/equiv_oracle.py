"""
LLM-backed resource equivalence oracle.

Goal:
  Provide a narrowly-scoped, cacheable predicate:
    maybe_same(a_expr, b_expr, context) -> True/False/None(unknown)

Design constraints:
- Call LLM only when static heuristics are insufficient.
- Strong caching + call budget to keep runs stable/cost-controlled.
- Never require LLM: if API key missing or request fails, return None (fail-silent).

This intentionally mirrors the request style used in scripts/analysis/cve_llm_analyzer.py.
"""

from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass
from typing import Dict, Optional, Tuple

import requests


def _env_bool(name: str, default: str = "0") -> bool:
    return os.environ.get(name, default).strip() in ("1", "true", "True", "yes", "YES", "on", "ON")


def _get_api_key() -> str:
    return (
        os.environ.get("OPENAI_API_KEY")
        or os.environ.get("CONCORD_LLM_API_KEY")
        or os.environ.get("API_KEY")
        or ""
    ).strip()


@dataclass(frozen=True)
class EquivContext:
    protocol: str
    token: str
    # Source context (where token is produced)
    src_loc: str
    src_sig: str
    # Sink context (where we are trying to match KILL/CHECK_EMPTY)
    cur_loc: str
    cur_sig: str


class LlmEquivOracle:
    """
    Very small wrapper around chat/completions endpoint.
    """

    def __init__(
        self,
        *,
        api_url: str = "",
        model: str = "",
        max_calls: int = 6,
        timeout_s: float = 300.0,
        retries: int = 2,
        temperature: float = 0.0,
        enabled: Optional[bool] = None,
    ):
        self.api_key = _get_api_key()
        self.api_url = (api_url or os.environ.get("CONCORD_LLM_API_URL") or "https://jeniya.cn/v1/chat/completions").strip()
        self.model = (model or os.environ.get("CONCORD_LLM_MODEL") or "gpt-5.2").strip()
        self.max_calls = int(os.environ.get("CONCORD_LLM_MAX_CALLS", str(max_calls)))
        self.timeout_s = float(os.environ.get("CONCORD_LLM_TIMEOUT_S", str(timeout_s)))
        self.retries = int(os.environ.get("CONCORD_LLM_RETRIES", str(retries)))
        self.temperature = float(os.environ.get("CONCORD_LLM_TEMPERATURE", str(temperature)))
        self.enabled = bool(enabled) if enabled is not None else _env_bool("CONCORD_LLM_ENABLE", "1")

        self._calls = 0
        self._cache: Dict[str, Optional[bool]] = {}

    @property
    def calls(self) -> int:
        return self._calls

    def _cache_key(self, a: str, b: str, ctx: EquivContext) -> str:
        # Canonicalize order so (a,b)==(b,a)
        x, y = (a or "").strip(), (b or "").strip()
        if x > y:
            x, y = y, x
        # Keep key stable but not too huge
        return json.dumps(
            {
                "p": ctx.protocol,
                "t": ctx.token,
                "a": x[:256],
                "b": y[:256],
                "src": ctx.src_loc,
                "cur": ctx.cur_loc,
            },
            sort_keys=True,
        )

    def maybe_same(self, a_expr: str, b_expr: str, ctx: EquivContext) -> Optional[bool]:
        """
        Return:
          True  -> likely same resource
          False -> likely different
          None  -> unknown / cannot decide / oracle disabled
        """
        if not self.enabled:
            return None
        if not self.api_key:
            return None
        a = (a_expr or "").strip()
        b = (b_expr or "").strip()
        if not a or not b:
            return None
        if a == b:
            return True

        key = self._cache_key(a, b, ctx)
        if key in self._cache:
            return self._cache[key]

        if self._calls >= self.max_calls:
            self._cache[key] = None
            return None

        sys_prompt = (
            "You are helping a static analyzer decide pointer/object identity in C code.\n"
            "Answer ONLY a single-line JSON object with fields:\n"
            '  {"same": "yes"|"no"|"unknown", "confidence": <0..1>, "reason": "<short>"}\n'
            "Do not output markdown, code fences, or extra text."
        )

        user_prompt = (
            "Decide whether the following two C expressions likely refer to the SAME heap object instance "
            "(same pointer value / same underlying object) in the given program context.\n\n"
            f"Protocol: {ctx.protocol}\n"
            f"Token: {ctx.token}\n"
            f"Source location: {ctx.src_loc}\n"
            f"Source signature: {ctx.src_sig}\n"
            f"Current location: {ctx.cur_loc}\n"
            f"Current signature: {ctx.cur_sig}\n\n"
            f"Expr A: {a}\n"
            f"Expr B: {b}\n\n"
            "Constraints:\n"
            "- If there is not enough information, output same=unknown.\n"
            "- Be conservative: say yes only if reasonably confident.\n"
        )

        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": self.temperature,
            "max_tokens": 256,
        }

        out: Optional[bool] = None
        for attempt in range(max(1, self.retries + 1)):
            try:
                self._calls += 1
                resp = requests.post(self.api_url, headers=headers, json=payload, timeout=self.timeout_s)
                resp.raise_for_status()
                content = resp.json()["choices"][0]["message"]["content"].strip()
                # strip possible <think>...</think> or accidental fences
                content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL).strip()
                m = re.search(r"\{.*\}", content, flags=re.DOTALL)
                if m:
                    content = m.group(0).strip()
                data = json.loads(content)
                same = str(data.get("same", "")).strip().lower()
                if same == "yes":
                    out = True
                elif same == "no":
                    out = False
                else:
                    out = None
                break
            except Exception:
                # Backoff a bit and retry
                if attempt < self.retries:
                    time.sleep(0.5 * (2 ** attempt))
                continue

        self._cache[key] = out
        return out

