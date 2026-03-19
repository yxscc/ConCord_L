from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


# --- Expressions ---

@dataclass
class Expr:
    pass


@dataclass
class NameExpr(Expr):
    name: str


@dataclass
class PlaceholderExpr(Expr):
    name: str


@dataclass
class ArgExpr(Expr):
    index: int


@dataclass
class MemberExpr(Expr):
    base: str
    field: str
    op: str  # "." or "->"


# --- Event Selectors ---

@dataclass
class ArgPattern:
    expr: Optional[Expr] = None  # None means wildcard "_"


@dataclass
class EventSelector:
    pass


@dataclass
class CallSelector(EventSelector):
    name_pattern: str
    args: List[ArgPattern] = field(default_factory=list)


@dataclass
class MemSelector(EventSelector):
    kind: str  # read/write/access
    expr: Expr


@dataclass
class BoundarySelector(EventSelector):
    kind: str  # entry/exit
    expr: Expr


# --- Topology ---

@dataclass
class Primitive:
    kind: str  # Fork/Join/Ordering
    trigger: Optional[EventSelector] = None
    target: Optional[EventSelector] = None
    source: Optional[EventSelector] = None
    pre: Optional[EventSelector] = None
    post: Optional[EventSelector] = None
    data_flow: Optional[Expr] = None


@dataclass
class Topology:
    name: str
    primitives: List[Primitive] = field(default_factory=list)


# --- Pattern ---

@dataclass
class EventDecl:
    name: str
    selectors: List[EventSelector] = field(default_factory=list)


@dataclass
class PredicateCall:
    name: str
    left: str
    right: str
    negated: bool = False
    # 三元谓词的第三个参数（如 bracketed_by(action, lock, unlock) 的 unlock）
    third: Optional[str] = None


@dataclass
class BindingConstraint:
    """约束两个表达式的关系，如 not_equal($lock1, $lock2), same_obj($obj, $alias)"""
    kind: str  # "not_equal", "equal", "same_obj", "not_same_obj" 等
    left: Expr
    right: Expr


@dataclass
class Check:
    predicates: List[PredicateCall] = field(default_factory=list)
    constraints: List[BindingConstraint] = field(default_factory=list)


@dataclass
class GuardDecl:
    name: str
    action_event: str
    guard_event: str
    object_expr: Optional[Expr] = None


@dataclass
class Pattern:
    name: str
    use_topology: str = ""
    events: List[EventDecl] = field(default_factory=list)
    guards: List[GuardDecl] = field(default_factory=list)
    check: Optional[Check] = None


@dataclass
class Spec:
    topologies: List[Topology] = field(default_factory=list)
    patterns: List[Pattern] = field(default_factory=list)
