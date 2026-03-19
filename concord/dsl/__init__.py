"""
ConCord DSL package (v4).

当前主入口使用 v4 DSL：topology + pattern + check。
"""

from .v4_parser import parse_v4_spec_file, parse_v4_spec_text
from .v4_ast import Spec, Topology, Pattern

# legacy / experimental (best-effort, optional)
try:
    from .pattern import PatternBuilder  # noqa: F401
except Exception:
    PatternBuilder = None  # type: ignore

__all__ = [
    "parse_v4_spec_file",
    "parse_v4_spec_text",
    "Spec",
    "Topology",
    "Pattern",
    "PatternBuilder",
]
