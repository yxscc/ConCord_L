"""
SpawnResolver (INIT_WORK / WorkTable heuristic).

目标：
- 预扫描 INIT_WORK(work, handler) 类初始化
- 建立 WorkTable：work_key/field_suffix -> handler_func_name
- 对 relation Spawn: dispatch(w) -> handler(w) 的 dispatch 实例，注入 CPG SPAWN 边

注意：这是启发式实现，遵循 fail-silent（找不到就不连边）。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Iterable, Set, Tuple

from concord.cpg.cpg import CPG
from concord.cpg.node import Node
from concord.cpg.edge import EdgeType
from typing import Optional

from .event_mapper import normalize_bind_value, extract_field_suffix, extract_call_args


_INIT_DEFAULT = ("INIT_WORK", "mock_INIT_WORK")


@dataclass
class WorkTable:
    """
    两级键：
    - exact: dev->tx_work / priv->tx_work
    - suffix: tx_work
    """

    exact: Dict[str, str] = field(default_factory=dict)   # normalized work expr -> handler name
    suffix: Dict[str, str] = field(default_factory=dict)  # field suffix -> handler name

    def add(self, work_expr: str, handler: str):
        if work_expr and handler:
            self.exact.setdefault(work_expr, handler)
            suf = extract_field_suffix(work_expr)
            if suf:
                self.suffix.setdefault(suf, handler)

    def resolve_handler(self, work_expr: str) -> Optional[str]:
        if not work_expr:
            return None
        if work_expr in self.exact:
            return self.exact[work_expr]
        suf = extract_field_suffix(work_expr)
        if suf and suf in self.suffix:
            return self.suffix[suf]
        return None


class SpawnResolver:
    def __init__(self, cpg: CPG, spec: Optional[object]):
        self.cpg = cpg
        self.spec = spec
        self._func_name_to_def: Dict[str, Node] = {}

    def build_function_def_map(self):
        mp: Dict[str, Node] = {}
        for fn in self.cpg.get_function_nodes():
            name = (fn.properties or {}).get("name")
            if name:
                mp[str(name)] = fn
        self._func_name_to_def = mp

    def scan_work_table(self, init_names: Iterable[str] = _INIT_DEFAULT) -> WorkTable:
        init_names = tuple(init_names)
        table = WorkTable()

        call_nodes = list(self.cpg.get_nodes_by_type("CallExpression"))
        if not call_nodes:
            call_nodes = list(self.cpg.get_all_nodes())

        # 预编译：INIT_WORK( 形式
        init_res = [re.compile(r"\b" + re.escape(n) + r"\s*\(") for n in init_names]
        # 预编译：pthread_create( 形式
        pthread_res = re.compile(r"\bpthread_create\s*\(")
        # 预编译：timer_setup( 形式 (Linux kernel timer)
        timer_setup_re = re.compile(r"\btimer_setup\s*\(")

        for n in call_nodes:
            sig = (n.get_signature() or "").strip()
            if not sig:
                continue
            
            is_init = any(r.search(sig) for r in init_res)
            is_pthread = pthread_res.search(sig)
            is_timer_setup = timer_setup_re.search(sig)
            
            if not (is_init or is_pthread or is_timer_setup):
                continue

            args = n.properties.get("arguments")
            if isinstance(args, list) and args:
                raw_args = [str(a) for a in args]
            else:
                raw_args = extract_call_args(sig)
            
            work_expr = None
            handler = None

            if is_init:
                if len(raw_args) < 2:
                    continue
                work_expr = normalize_bind_value(raw_args[0])
                handler = normalize_bind_value(raw_args[1])
            elif is_pthread:
                # int pthread_create(pthread_t *thread, const pthread_attr_t *attr,
                #                    void *(*start_routine) (void *), void *arg);
                if len(raw_args) < 4:
                    continue
                handler = normalize_bind_value(raw_args[2])
                work_expr = normalize_bind_value(raw_args[3])
            elif is_timer_setup:
                # timer_setup(timer, callback, flags)
                # 第一个参数是 timer expression，第二个参数是 callback function
                if len(raw_args) < 2:
                    continue
                work_expr = normalize_bind_value(raw_args[0])
                handler = normalize_bind_value(raw_args[1])

            if not work_expr or not handler:
                continue

            # handler 可能是 &foo 或强转后的表达式；normalize 已去掉前缀符号，仍可能带调用/字段
            # 这里只接受“像函数名”的 handler
            if not re.match(r"^[A-Za-z_]\w*$", handler):
                continue
            table.add(work_expr, handler)

        return table

    # v4: Spawn 边注入由 topology primitive(Fork) 直接驱动，
    # 这里保留 WorkTable 扫描能力供外部调用。

