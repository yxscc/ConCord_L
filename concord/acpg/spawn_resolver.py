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
from .event_mapper import normalize_bind_value, extract_field_suffix, extract_call_args


_INIT_DEFAULT = (
    "INIT_WORK",
    "INIT_DELAYED_WORK",
    "DECLARE_WORK",
    "DECLARE_DELAYED_WORK",
    "mock_INIT_WORK",
)

# 常见的函数指针字段名白名单
_FPTR_FIELD_NAMES = frozenset({
    # 通用回调
    "callback", "func", "handler", "fn", "function",
    # 完成/通知回调
    "complete", "completion", "notify", "notifier",
    # 生命周期回调
    "release", "destructor", "free", "cleanup", "remove",
    # 操作函数
    "ops", "fops", "f_ops", "operations",
    # 特定子系统
    "ccallback",  # ALSA timer
    "private_free",  # ALSA
    "event_input",  # ALSA seq
    # 常见 I/O / 定时器回调字段
    "timer_function",
    "ack",
    "open",
    "close",
    "ioctl",
    "read",
    "write",
})


@dataclass
class WorkTable:
    """
    两级键：
    - exact: dev->tx_work / priv->tx_work
    - suffix: tx_work
    """

    exact: Dict[str, str] = field(default_factory=dict)   # normalized work expr -> handler name
    suffix: Dict[str, str] = field(default_factory=dict)  # field suffix -> handler name
    exact_kind: Dict[str, str] = field(default_factory=dict)   # normalized work expr -> spawn kind
    suffix_kind: Dict[str, str] = field(default_factory=dict)  # field suffix -> spawn kind

    def add(self, work_expr: str, handler: str, spawn_kind: str = "unknown"):
        if work_expr and handler:
            self.exact.setdefault(work_expr, handler)
            self.exact_kind.setdefault(work_expr, spawn_kind)
            suf = extract_field_suffix(work_expr)
            if suf:
                self.suffix.setdefault(suf, handler)
                self.suffix_kind.setdefault(suf, spawn_kind)

    def resolve_handler(self, work_expr: str) -> Optional[str]:
        if not work_expr:
            return None
        if work_expr in self.exact:
            return self.exact[work_expr]
        suf = extract_field_suffix(work_expr)
        if suf and suf in self.suffix:
            return self.suffix[suf]
        return None

    def resolve_spawn_kind(self, work_expr: str) -> Optional[str]:
        if not work_expr:
            return None
        if work_expr in self.exact_kind:
            return self.exact_kind[work_expr]
        suf = extract_field_suffix(work_expr)
        if suf and suf in self.suffix_kind:
            return self.suffix_kind[suf]
        return None

    def resolve(self, work_expr: str) -> Tuple[Optional[str], Optional[str]]:
        return self.resolve_handler(work_expr), self.resolve_spawn_kind(work_expr)


class SpawnResolver:
    def __init__(self, cpg: CPG, spec: Optional[object]):
        self.cpg = cpg
        self.spec = spec
        self._func_name_to_def: Dict[str, Node] = {}

    def build_function_def_map(self):
        """
        构建函数名到函数定义节点的映射。
        
        C2Graph 生成的函数定义节点有 functionDefName 属性。
        """
        mp: Dict[str, Node] = {}
        
        # 方法 1：从 function_nodes 集合获取（如果已索引）
        for fn in self.cpg.get_function_nodes():
            name = (fn.properties or {}).get("name") or (fn.properties or {}).get("functionDefName")
            if name:
                mp[str(name)] = fn
        
        # 方法 2：如果 function_nodes 为空，扫描所有节点查找 functionDefName
        if not mp:
            for n in self.cpg.get_all_nodes():
                props = n.properties or {}
                fn_name = props.get("functionDefName")
                if fn_name:
                    mp[str(fn_name)] = n
        
        self._func_name_to_def = mp

    def scan_work_table(self, init_names: Iterable[str] = _INIT_DEFAULT) -> WorkTable:
        init_names = tuple(init_names)
        table = WorkTable()

        # 不仅扫描 CallExpression，也扫描其它带 signature 的节点，
        # 以覆盖 DECLARE_WORK/DECLARE_DELAYED_WORK 等宏声明场景。
        scan_nodes = list(self.cpg.get_all_nodes())

        # 预编译：INIT_WORK( 形式
        init_res = [re.compile(r"\b" + re.escape(n) + r"\s*\(") for n in init_names]
        # 预编译：pthread_create( 形式
        pthread_res = re.compile(r"\bpthread_create\s*\(")
        # 预编译：timer_setup( 形式 (Linux kernel timer)
        timer_setup_re = re.compile(r"\btimer_setup\s*\(")

        for n in scan_nodes:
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

            spawn_kind = "unknown"
            if is_init:
                if len(raw_args) < 2:
                    continue
                work_expr = normalize_bind_value(raw_args[0])
                handler = normalize_bind_value(raw_args[1])
                spawn_kind = "workqueue"
            elif is_pthread:
                # int pthread_create(pthread_t *thread, const pthread_attr_t *attr,
                #                    void *(*start_routine) (void *), void *arg);
                if len(raw_args) < 4:
                    continue
                handler = normalize_bind_value(raw_args[2])
                work_expr = normalize_bind_value(raw_args[3])
                spawn_kind = "pthread"
            elif is_timer_setup:
                # timer_setup(timer, callback, flags)
                # 第一个参数是 timer expression，第二个参数是 callback function
                if len(raw_args) < 2:
                    continue
                work_expr = normalize_bind_value(raw_args[0])
                handler = normalize_bind_value(raw_args[1])
                spawn_kind = "timer"

            if not work_expr or not handler:
                continue

            # handler 可能是 &foo 或强转后的表达式；normalize 已去掉前缀符号，仍可能带调用/字段
            # 这里只接受“像函数名”的 handler
            if not re.match(r"^[A-Za-z_]\w*$", handler):
                continue
            table.add(work_expr, handler, spawn_kind=spawn_kind)

        return table

    def scan_fptr_assignments(self, table: WorkTable) -> int:
        """
        扫描函数指针赋值语句，如 obj->callback = func_name。
        
        条件：
        1. 字段名在 _FPTR_FIELD_NAMES 白名单中
        2. 右值在代码中有对应的函数定义
        
        直接生成 SPAWN 边：从赋值节点到目标函数定义节点。
        同时将匹配加入 WorkTable 以供其他用途。
        
        返回：生成的 SPAWN 边数量
        """
        # 确保函数定义映射已建立
        if not self._func_name_to_def:
            self.build_function_def_map()
        
        # 更简单的模式：先提取 lhs.field 与 rhs 表达式，再解析 rhs 是否为函数名。
        simple_assign_re = re.compile(
            r"(\S+?)"                    # 左值（非贪婪）
            r"(->|\.)"                   # 操作符
            r"([A-Za-z_]\w*)"            # 字段名
            r"\s*=\s*"                   # 赋值
            r"(.+?)\s*;?$"               # 右值表达式
        )
        
        spawn_count = 0
        candidate_count = 0
        
        # 遍历所有节点，查找赋值语句
        for n in self.cpg.get_all_nodes():
            sig = (n.get_signature() or "").strip()
            if not sig or "=" not in sig:
                continue
            
            # 跳过比较操作 (==, !=, <=, >=)
            if "==" in sig or "!=" in sig:
                continue
            
            m = simple_assign_re.search(sig)
            if not m:
                continue
            
            lhs_obj = m.group(1)
            op = m.group(2)
            field_name = m.group(3)
            rhs_expr = m.group(4)
            
            # 条件 1：字段名在白名单中
            if field_name not in _FPTR_FIELD_NAMES:
                continue
            
            candidate_count += 1
            
            rhs_value = self._extract_function_name_from_rhs(rhs_expr)
            if not rhs_value:
                continue

            # 条件 2：右值有对应的函数定义
            target_func = self._func_name_to_def.get(rhs_value)
            if not target_func:
                continue
            
            # 构造 work_expr（用于后续查找）
            work_expr = normalize_bind_value(f"{lhs_obj}{op}{field_name}")
            handler = rhs_value
            
            table.add(work_expr, handler, spawn_kind="fptr")
            
            # 直接生成 SPAWN 边：从赋值节点到目标函数
            self.cpg.add_edge_by_nodes(
                n,
                target_func,
                edge_type=EdgeType.SPAWN,
                properties={"spawn_kind": "fptr"},
            )
            spawn_count += 1
        
        return spawn_count

    def _extract_function_name_from_rhs(self, rhs_expr: str) -> Optional[str]:
        """
        从赋值右值中提取函数名。

        支持：
        - foo
        - &foo
        - (type)foo
        - (complex function pointer cast)&foo
        """
        rhs = rhs_expr.strip().rstrip(";")
        if not rhs:
            return None

        # 直接函数名 / 取地址函数名
        direct = re.match(r"^&?\s*([A-Za-z_]\w*)\s*$", rhs)
        if direct:
            return direct.group(1)

        # 带强制类型转换（贪婪匹配最后一个 ')' 后面的标识符）
        casted = re.match(r"^\(.*\)\s*&?\s*([A-Za-z_]\w*)\s*$", rhs)
        if casted:
            return casted.group(1)

        return None

    # v4: Spawn 边注入由 topology primitive(Fork) 直接驱动，
    # 这里保留 WorkTable 扫描能力供外部调用。

