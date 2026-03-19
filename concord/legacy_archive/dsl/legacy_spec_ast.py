"""
Legacy ConCord 文本 DSL（旧版 DSLDesign.md）对应的 AST / IR 定义。

说明：
- 该文件用于保留历史实现（protocol_checker 等仍在使用）
- 新版重构（v0.9 Developer Specification）对应的 AST 在 `spec_ast.py`
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Set, Union


@dataclass(frozen=True)
class SourceSpan:
    """用于错误定位（可选）"""

    start: int = 0
    end: int = 0


@dataclass(frozen=True)
class EventDecl:
    name: str
    params: List[str] = field(default_factory=list)
    match: str = ""
    kind: Optional[str] = None  # dispatch/handler/use/write/retire/drain
    contexts: Set[str] = field(default_factory=set)  # Worker/Cleanup/Interrupt/CallbackTimer/Any
    span: SourceSpan = field(default_factory=SourceSpan)


@dataclass(frozen=True)
class EdgeDecl:
    name: str
    src_event: str
    dst_event: str
    span: SourceSpan = field(default_factory=SourceSpan)


@dataclass(frozen=True)
class EventCall:
    """规则中引用的事件调用（按参数名绑定）"""

    event_name: str
    args: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class GateRule:
    call: EventCall
    predicate: str  # 先保留为字符串；后续再引入表达式 AST


@dataclass(frozen=True)
class RetireRule:
    retire_call: EventCall
    quiesce_via_call: EventCall


@dataclass(frozen=True)
class HbRule:
    before: EventCall
    after: EventCall
    via_edge: Optional[str] = None


@dataclass(frozen=True)
class FileExistsRule:
    """
    file_exists: "relative/or/partial/path"

    语义：要求分析目标（analysis_root）下存在至少一个匹配的文件/目录。
    - 用于“项目级稳定性”检查（例如某个模块/文件必须存在）
    - 不依赖 CPG 是否覆盖该目录（避免只因建图范围裁剪而误判）
    """

    path: str


Rule = Union[GateRule, RetireRule, HbRule, FileExistsRule]


@dataclass(frozen=True)
class ContractDecl:
    name: str
    params: List[str] = field(default_factory=list)
    rules: List[Rule] = field(default_factory=list)
    span: SourceSpan = field(default_factory=SourceSpan)


@dataclass(frozen=True)
class Spec:
    events: Dict[str, EventDecl] = field(default_factory=dict)
    edges: Dict[str, EdgeDecl] = field(default_factory=dict)
    contracts: Dict[str, ContractDecl] = field(default_factory=dict)

