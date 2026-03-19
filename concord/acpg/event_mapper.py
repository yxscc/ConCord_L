"""
Event mapping utilities (v4).
"""

from __future__ import annotations

import re
from typing import List, Optional



_RE_WS = re.compile(r"\s+")
_RE_CAST_PREFIX = re.compile(r"^\(\s*[A-Za-z_]\w*(?:\s*\*+)?\s*\)\s*")


def _strip_outer_parens(s: str) -> str:
    s = s.strip()
    while s.startswith("(") and s.endswith(")"):
        inner = s[1:-1].strip()
        # 括号配对的保守检查：避免误删 "(a) + (b)" 这种
        depth = 0
        ok = True
        for ch in inner:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth < 0:
                    ok = False
                    break
        if not ok or depth != 0:
            break
        s = inner
    return s


def normalize_bind_value(raw: str) -> str:
    """
    把参数代码字符串规范化为“可比对”的轻量 key。

    目标：把 `&dev->tx_work`、`(struct work_struct*)dev->tx_work` 等形式统一到 `dev->tx_work`。
    """
    s = (raw or "").strip()
    s = s.rstrip(";")
    s = _RE_WS.sub("", s)
    s = _RE_CAST_PREFIX.sub("", s)
    s = _strip_outer_parens(s)
    # 去除最外层取址/解引用（启发式，最多一层）
    if s.startswith("&"):
        s = s[1:]
    if s.startswith("*"):
        s = s[1:]
    s = _strip_outer_parens(s)
    return s


def extract_field_suffix(norm: str) -> Optional[str]:
    """
    从 `dev->tx_work` / `dev.tx_work` 抽取字段名 `tx_work`。
    """
    if "->" in norm:
        return norm.split("->")[-1] or None
    if "." in norm:
        return norm.split(".")[-1] or None
    return None


def extract_call_args(signature: str) -> List[str]:
    """
    从类似 `foo(&a, b->c, func(d))` 的 signature 中提取参数列表。
    轻量、鲁棒：支持嵌套括号。
    """
    sig = signature or ""
    start = sig.find("(")
    if start == -1:
        return []
    # 找到与第一个 '(' 匹配的 ')'
    depth = 0
    end = -1
    for i in range(start, len(sig)):
        ch = sig[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                end = i
                break
    if end == -1:
        return []
    inner = sig[start + 1 : end]
    args: List[str] = []
    cur: List[str] = []
    depth = 0
    for ch in inner:
        if ch == "(":
            depth += 1
            cur.append(ch)
        elif ch == ")":
            depth -= 1
            cur.append(ch)
        elif ch == "," and depth == 0:
            a = "".join(cur).strip()
            if a:
                args.append(a)
            cur = []
        else:
            cur.append(ch)
    last = "".join(cur).strip()
    if last:
        args.append(last)
    return args


