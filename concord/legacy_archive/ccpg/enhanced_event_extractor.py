"""
增强的事件提取器

优化的事件提取器，能更准确地识别并发事件
"""
import os
import re
import json
from typing import List, Optional, Dict, Set
from collections import defaultdict
import yaml

from concord.cpg import CPG, Node
from .event import (
    Event, EventType, Location, Context,
    SemaphoreEvent, BarrierEvent, AtomicEvent, RWLockEvent
)


class EventDefinitionLoader:
    """负责加载和管理事件定义"""
    _definitions = None
    _definitions_by_name = None

    @classmethod
    def get_definitions(cls):
        if cls._definitions is None:
            config_path = os.path.join(os.path.dirname(__file__), '..', 'event_definitions.yml')
            try:
                with open(config_path, 'r') as f:
                    config = yaml.safe_load(f)
                    cls._definitions = config.get('definitions', [])
                    cls._definitions_by_name = {d['name']: d for d in cls._definitions}
                    print(f"  ✓ 成功加载 {len(cls._definitions)} 条事件定义 from {config_path}")
            except FileNotFoundError:
                print(f"  ✗ 警告: 事件定义文件未找到: {config_path}")
                cls._definitions = []
                cls._definitions_by_name = {}
            except Exception as e:
                print(f"  ✗ 错误: 解析事件定义文件失败: {e}")
                cls._definitions = []
                cls._definitions_by_name = {}
        return cls._definitions


class EnhancedEventExtractor:
    """增强的事件提取器
    
    优化点：
    1.  可配置的API事件定义 (event_definitions.yml)
    2.  更准确的参数提取
    3.  上下文感知的事件提取
    """
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.event_id_counter = 0
        self.extracted_events: List[Event] = []
        self._candidate_api_nodes: List[Node] = []
        # 加载事件定义
        self.api_definitions = EventDefinitionLoader.get_definitions()
    
    def extract_all_events(
        self,
        include_memory_access: bool = True,
        include_arg_reads: bool = True,
        include_plain_reads: bool = True,
    ) -> List[Event]:
        """
        提取所有事件（增强版）。

        参数用于控制“内存事件”开销：
        - include_memory_access: 是否提取 MEMORY_WRITE / MEMORY_READ（表达式级启发式）
        - include_arg_reads: 是否提取“函数调用参数中的读”（启发式）
        - include_plain_reads: 是否提取“已知写变量的通用读取”（覆盖面大，开销也最大）
        """
        print("开始提取事件（增强版）...")
        
        # 阶段1: 识别候选节点
        candidate_nodes = self._identify_candidate_nodes()
        print(f"  识别了 {len(candidate_nodes)} 个候选节点")
        
        # 阶段2: 提取API调用事件
        api_events = self._extract_api_events_from_candidates(candidate_nodes)
        print(f"  提取了 {len(api_events)} 个API调用事件")

        memory_write_events: List[Event] = []
        memory_read_events: List[Event] = []
        extra_plain_reads: List[Event] = []

        if include_memory_access:
            # 阶段3: 提取内存写/读访问事件
            memory_write_events = self._extract_memory_access_events_enhanced()
            print(f"  提取了 {len(memory_write_events)} 个内存访问事件")

            # 阶段4: 提取函数调用参数中的读事件（启发式）
            if include_arg_reads:
                memory_read_events = self._extract_read_events_from_call_args(candidate_nodes)
                if memory_read_events:
                    print(f"  提取了 {len(memory_read_events)} 个内存读取事件(函数参数)")

            # 阶段5: 对已知写变量进行通用读取提取（覆盖广，开销大）
            if include_plain_reads:
                known_vars = {e.target for e in memory_write_events if e.target}
                if known_vars:
                    extra_plain_reads = self._extract_plain_reads_for_known_vars(candidate_nodes, known_vars)
                    if extra_plain_reads:
                        print(f"  提取了 {len(extra_plain_reads)} 个内存读取事件(通用读取)")
        else:
            print("  跳过内存读写事件提取（spec 不需要 read/write 匹配）")

        all_events = api_events + memory_write_events + memory_read_events + extra_plain_reads
        self.extracted_events = all_events
        
        # 显示事件类型统计
        type_count = defaultdict(int)
        for event in all_events:
            type_count[event.type] += 1
        
        print("\n事件类型分布:")
        for event_type, count in sorted(type_count.items(), key=lambda x: -x[1]):
            print(f"  {event_type.value:30s}: {count:4d}")
        
        print(f"\n总共提取了 {len(all_events)} 个事件")
        return all_events
    
    def _identify_candidate_nodes(self) -> List[Node]:
        """识别候选节点（可能是API调用或重要语句）"""
        candidates = []
        
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            if not signature:
                continue
            sig = signature.strip()
            # 关键字或操作符触发
            trig = any(keyword in sig for keyword in [
                'pthread_', 'sem_', 'mutex_', 'barrier_', 'malloc', 'free', 'new', 'delete', '=', '++', '--', 'celix_'
            ])
            # 通用函数调用触发（扩大覆盖：形如 foo(...); 且避免函数定义）
            call_like = ('(' in sig and ')' in sig and not sig.startswith(('if', 'while', 'for', 'switch')))
            if trig or call_like:
                candidates.append(node)
        
        return candidates
    
    def _extract_api_events_from_candidates(self, candidates: List[Node]) -> List[Event]:
        """从候选节点中提取API事件（基于YAML配置）"""
        events = []
        debug = os.environ.get("CONCORD_DEBUG_EVENT_EXTRACTOR", "").strip().lower() in {"1", "true", "yes", "on"}
        
        for node in candidates:
            signature = node.get_signature()
            if not signature:
                continue

            # --- 重要：避免把函数定义/声明误识别为“函数调用事件” ---
            # C2Graph 会在节点 properties 里放一个 JSON 字符串（key: json），其中 _type 可区分 Call / FunctionDef / FunExit 等。
            # 对于 API 事件（mutex_lock/pthread_create/xxx_open 等），我们只应在 “Call” 节点上匹配。
            node_json = node.properties.get("json")
            if isinstance(node_json, str) and node_json.strip():
                try:
                    jt = json.loads(node_json)
                    jtype = jt.get("_type")
                    if debug and "celix_serviceTracker_createWithOptions" in signature:
                        print(f"  [DEBUG] createWithOptions node _type={jtype!r} sig={signature}")

                    # 更鲁棒：不同 C2Graph 版本可能把“调用节点”标成 Call/CallExpression/CallExpr 等。
                    # 我们只跳过明显不是调用的类型（例如 FunctionDef/FunExit），其余类型交给后续正则匹配过滤。
                    if jtype is not None:
                        jtype_s = str(jtype)
                        if jtype_s in {"FunctionDef", "FunExit", "FunctionDecl", "MethodDecl"}:
                            continue
                except Exception:
                    # JSON 解析失败则不做强假设，保持兼容
                    pass

            # 遍历所有已加载的事件定义
            for definition in self.api_definitions:
                func_name = definition['name']
                # 动态构建正则表达式，确保匹配整个函数名
                pattern = r'\b' + re.escape(func_name) + r'\s*\('
                
                match = re.search(pattern, signature)
                if match:
                    event_type_str = definition.get('type')
                    if not event_type_str:
                        continue
                    
                    try:
                        event_type = EventType[event_type_str]
                    except KeyError:
                        print(f"  警告: 在EventType枚举中未找到类型 '{event_type_str}'")
                        continue

                    event = self._create_event_with_context(node, event_type, signature, definition)
                    if event:
                        if debug and definition.get("name") == "celix_serviceTracker_createWithOptions":
                            try:
                                print(f"  [DEBUG] CREATED event for createWithOptions @ {event.location} sig={signature}")
                            except Exception:
                                print("  [DEBUG] CREATED event for createWithOptions (location unavailable)")
                        events.append(event)
                    break  # 每个节点只匹配第一个定义
        
        return events
    
    def _create_event_with_context(self, node: Node, event_type: EventType, 
                                  signature: str, definition: Dict) -> Optional[Event]:
        """创建事件对象（带上下文信息）"""
        event_id = f"event_{self.event_id_counter}"
        self.event_id_counter += 1
        
        location = self._extract_location_enhanced(node)
        
        # 从定义中获取目标参数索引
        target_arg_index = definition.get('target_arg')
        
        # 使用新的、更健壮的参数提取逻辑
        args = self._extract_args(signature)
        target = None
        if target_arg_index is not None and target_arg_index < len(args):
            target = args[target_arg_index]
        
        # 如果是旧的硬编码逻辑，也尝试用新方法获取
        if not target:
            old_target = self._extract_target_fallback(signature, event_type)
            if old_target:
                target = old_target

        is_read, is_write = self._classify_access_from_signature(signature, event_type)
        
        # 创建事件（根据需要选择特化类）
        # 注意：这里的特化类创建逻辑也需要未来进行配置化改造
        if event_type in [EventType.SEM_WAIT, EventType.SEM_POST]:
            event = SemaphoreEvent(
                id=event_id, type=event_type, node=node, location=location,
                target=target, is_read=is_read, is_write=is_write,
                initial_value=self._extract_semaphore_init_value(node, signature)
            )
        elif event_type == EventType.BARRIER_WAIT:
            event = BarrierEvent(
                id=event_id, type=event_type, node=node, location=location,
                target=target, participant_count=self._extract_barrier_count(node, signature)
            )
        elif event_type in [EventType.RWLOCK_RDLOCK, EventType.RWLOCK_WRLOCK]:
            lock_mode = "read" if event_type == EventType.RWLOCK_RDLOCK else "write"
            event = RWLockEvent(
                id=event_id, type=event_type, node=node, location=location,
                target=target, lock_mode=lock_mode
            )
        else:
            event = Event(
                id=event_id, type=event_type, node=node, location=location,
                target=target, is_read=is_read, is_write=is_write
            )
        
        # 将解析结果/语义信息附加到事件上（供 DSL/协议验证使用）
        event.func_name = definition.get('name')
        event.args = args
        event.contexts = set(definition.get('in', []) or [])  # 兼容未来 DSL/YAML 统一字段

        # kind：如果定义里显式给出则优先，否则从 category 做一个保守映射
        kind = definition.get('kind')
        if not kind:
            category = (definition.get('category') or "").upper()
            if category in {"SPAWN", "SPAWN_DEF"}:
                kind = "dispatch"
            elif category in {"BARRIER", "SYNC"}:
                kind = "drain"
            elif category in {"LOCK"}:
                kind = "write"  # 锁本身是同步写语义，这里先给一个保守标签
        event.kind = kind

        # 将定义中的元数据附加到事件上
        event.metadata.update(definition)
        
        return event
    
    def _extract_location_enhanced(self, node: Node) -> Location:
        """增强的位置提取（处理多种属性名）"""
        props = node.properties
        
        # 尝试多个可能的属性名
        file = (props.get('belongFile') or props.get('file') or 
                props.get('fileName') or 'unknown')
        
        line = (props.get('lineno') or props.get('line') or 
                props.get('lineNumber') or 0)
        
        # 提取函数名
        function = self._extract_function_name_enhanced(node)
        
        column = props.get('column') or props.get('columnNumber')
        
        return Location(file=file, line=line, function=function, column=column)
    
    def _extract_function_name_enhanced(self, node: Node) -> str:
        """增强的函数名提取"""
        # 方法1: 从属性中获取
        func_name = node.properties.get('functionName') or node.properties.get('function')
        if func_name:
            return func_name
        
        # 方法2: 从签名中推断（如果包含函数定义的标记）
        signature = node.get_signature()
        if 'main' in signature.lower():
            return 'main'
        
        # 方法3: 通过CFG回溯找到函数入口（如果有）
        # TODO: 实现更精确的函数识别
        
        return 'unknown_function'
    
    def _extract_target_fallback(self, signature: str, event_type: EventType) -> Optional[str]:
        """[DEPRECATED] 旧的、基于正则和split的目标提取，仅用于兼容"""
        # 对于锁操作，提取第一个参数
        if event_type in [EventType.MUTEX_LOCK, EventType.MUTEX_UNLOCK,
                         EventType.MUTEX_TRYLOCK, EventType.MUTEX_INIT, EventType.MUTEX_DESTROY]:
            return self._extract_first_arg(signature)
        
        # 对于pthread_create，提取第三个参数（线程函数）
        if event_type == EventType.THREAD_CREATE:
            return self._extract_thread_func_name(signature)

        # 对于pthread_join，提取第一个参数（线程标识符）
        if event_type == EventType.THREAD_JOIN:
            return self._extract_first_arg(signature)
        
        # 对于信号量
        if event_type in [EventType.SEM_WAIT, EventType.SEM_POST, EventType.SEM_INIT]:
            return self._extract_first_arg(signature)
        
        # 对于内存操作
        if event_type in [EventType.MEMORY_FREE, EventType.MEMORY_ALLOC]:
            return self._extract_first_arg(signature)

        # 对于Workqueue API
        if event_type == EventType.WORK_INIT:
            return self._extract_first_arg(signature)
        if event_type == EventType.WORK_QUEUE:
            return self._extract_second_arg(signature)
        
        # 对于 get_work_pwq
        if event_type == EventType.MEMORY_READ and "get_work_pwq" in signature:
            return self._extract_first_arg(signature)

        return None

    def _extract_args(self, signature: str) -> List[str]:
        """
        从函数签名中稳健地提取参数列表。
        能够处理嵌套括号、指针、成员访问等复杂情况。
        例如: "foo(&a, b->c, func(d))" -> ["&a", "b->c", "func(d)"]
        """
        try:
            # 提取括号内的内容
            start = signature.find('(')
            if start == -1: return []
            
            # 寻找与之匹配的右括号
            balance = 1
            end = start + 1
            while end < len(signature) and balance > 0:
                if signature[end] == '(': balance += 1
                elif signature[end] == ')': balance -= 1
                end += 1
            
            if balance != 0: return [] # 括号不匹配
            
            arg_str = signature[start+1 : end-1].strip()
            if not arg_str: return []

            # 按逗号分割参数，但要忽略嵌套括号内的逗号
            args = []
            current_arg = ""
            balance = 0
            for char in arg_str:
                if char == ',' and balance == 0:
                    args.append(current_arg.strip())
                    current_arg = ""
                else:
                    if char == '(': balance += 1
                    elif char == ')': balance -= 1
                    current_arg += char
            args.append(current_arg.strip())
            return args
        except Exception:
            return []

    def _extract_target_enhanced(self, signature: str, event_type: EventType, target_arg_index: Optional[int]) -> Optional[str]:
        """增强的目标提取（基于配置）"""
        if target_arg_index is None:
            return self._extract_target_fallback(signature, event_type)

        args = self._extract_args(signature)
        if target_arg_index < len(args):
            return args[target_arg_index]
        return None

    def _extract_nth_arg(self, signature: str, n: int) -> Optional[str]:
        """提取函数调用的第n个参数 (0-indexed)"""
        args = self._extract_args(signature)
        if n < len(args):
            return args[n]
        return None

    def _extract_first_arg(self, signature: str) -> Optional[str]:
        return self._extract_nth_arg(signature, 0)
    
    def _extract_second_arg(self, signature: str) -> Optional[str]:
        return self._extract_nth_arg(signature, 1)

    def _extract_thread_func_name(self, signature: str) -> Optional[str]:
        """从pthread_create中提取线程函数名 (现在由 _extract_nth_arg 替代)"""
        return self._extract_nth_arg(signature, 2)
    
    def _classify_access_from_signature(self, signature: str, event_type: EventType) -> tuple:
        """从签名分类访问类型"""
        is_read = False
        is_write = False
        
        # 基于事件类型
        if event_type in [EventType.MEMORY_READ, EventType.ATOMIC_LOAD]:
            is_read = True
        elif event_type in [EventType.MEMORY_WRITE, EventType.MEMORY_FREE, EventType.ATOMIC_STORE]:
            is_write = True
        elif event_type == EventType.ATOMIC_RMW:
            is_read = True
            is_write = True
        
        # 基于签名内容（如果没确定）
        if not (is_read or is_write):
            # 检查赋值运算符
            if '=' in signature and not any(op in signature for op in ['==', '!=', '<=', '>=']):
                is_write = True
            elif '++' in signature or '--' in signature:
                is_write = True
            # 检查是否只是读取（包含变量名但无赋值）
            else:
                is_read = True
        
        return is_read, is_write
    
    def _extract_semaphore_init_value(self, node: Node, signature: str) -> int:
        """提取信号量初始值"""
        if 'sem_init' not in signature.lower():
            return 1
        
        # sem_init(&sem, 0, initial_value)
        match = re.search(r'sem_init\s*\([^,]+, [^,]+, (\d+)', signature)
        if match:
            return int(match.group(1))
        return 1
    
    def _extract_barrier_count(self, node: Node, signature: str) -> int:
        """提取屏障参与线程数"""
        if 'barrier_init' not in signature.lower():
            return 0
        
        # pthread_barrier_init(&barrier, NULL, count)
        match = re.search(r'barrier_init\s*\([^,]+, [^,]+, (\d+)', signature)
        if match:
            return int(match.group(1))
        return 0
    
    def _extract_memory_access_events_enhanced(self) -> List[Event]:
        """增强的内存访问事件提取"""
        memory_events = []
        seen_reads = set()  # (node_id, target)
        
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            if not signature:
                continue
            
            # 识别赋值与复合赋值、自增自减为写
            is_assign = ('=' in signature and not any(op in signature for op in ['==', '!=', '<=', '>=']))
            is_incdec = ('++' in signature or '--' in signature)
            
            if is_assign or is_incdec:
                # 提取左值（被赋值的变量）
                left_value = self._extract_lvalue(signature)
                if left_value:
                    event_id = f"event_{self.event_id_counter}"
                    self.event_id_counter += 1
                    
                    location = self._extract_location_enhanced(node)
                    
                    event = Event(
                        id=event_id,
                        type=EventType.MEMORY_WRITE,
                        node=node,
                        location=location,
                        target=left_value,
                        is_write=True
                    )
                    event.kind = "write"
                    memory_events.append(event)
            
            # 新增逻辑：从条件表达式中识别读事件
            is_conditional = re.match(r'^\s*(if|while)\s*\((.*)\)', signature)
            if is_conditional:
                condition_body = is_conditional.group(2)
                # 提取条件表达式中的变量读取
                read_targets = self._extract_reads_from_expr(condition_body)
                for target in read_targets:
                    key = (node.id, target)
                    if key in seen_reads:
                        continue
                    seen_reads.add(key)
                    event_id = f"event_{self.event_id_counter}"
                    self.event_id_counter += 1
                    location = self._extract_location_enhanced(node)
                    e = Event(
                        id=event_id,
                        type=EventType.MEMORY_READ,
                        node=node,
                        location=location,
                        target=target,
                        is_read=True
                    )
                    e.kind = "use"
                    memory_events.append(e)

            # 通用读取：对非赋值语句中的成员访问也提取 read（用于 match: read("obj->field") 这类用例）
            if not (is_assign or is_incdec):
                for target in self._extract_reads_from_expr(signature):
                    key = (node.id, target)
                    if key in seen_reads:
                        continue
                    seen_reads.add(key)
                    event_id = f"event_{self.event_id_counter}"
                    self.event_id_counter += 1
                    location = self._extract_location_enhanced(node)
                    e = Event(
                        id=event_id,
                        type=EventType.MEMORY_READ,
                        node=node,
                        location=location,
                        target=target,
                        is_read=True,
                    )
                    e.kind = "use"
                    memory_events.append(e)

        return memory_events

    def _extract_reads_from_expr(self, expr: str) -> List[str]:
        """从表达式中提取所有被读取的变量（包括成员访问）"""
        # 正则表达式匹配 a->b, a.b (不包括简单变量，简单变量由另一逻辑处理或此处需扩展)
        # 使用非捕获组 (?:...) 避免 findall 返回元组
        pattern = r'\b([a-zA-Z_][a-zA-Z0-9_]*(?:\->|\.)[a-zA-Z_][a-zA-Z0-9_]*)\b'
        return re.findall(pattern, expr)
    
    def _extract_lvalue(self, signature: str) -> Optional[str]:
        """从赋值/复合赋值/自增自减中提取左值变量名（通用、保守）"""
        sig = signature.strip()
        
        # 优先级1: 匹配结构体/指针成员访问， e.g., "obj->field = ...", "s.field++"
        # 这个正则表达式寻找 "标识符" 后跟 "->" 或 "."，再跟另一个 "标识符"
        m = re.match(r'^\s*([a-zA-Z_][a-zA-Z0-9_]*\s*->\s*[a-zA-Z_][a-zA-Z0-9_]*)', sig)
        if not m:
            m = re.match(r'^\s*([a-zA-Z_][a-zA-Z0-9_]*\s*\.\s*[a-zA-Z_][a-zA-Z0-9_]*)', sig)
        if m:
            # 清理空格并返回，e.g., "g_inode -> i_pipe" -> "g_inode->i_pipe"
            return "".join(m.group(1).split())

        # 优先级2: 简单变量赋值
        # 复合赋值: var += ..., var -= ...,以及简单赋值 var = ...
        m = re.match(r'^\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*([+\-*/%|&^]?=)', sig)
        if m:
            return m.group(1)
        # 数组或指针赋值（简化到变量名部分）: *ptr = ... 或 var[idx] = ...
        m = re.match(r'^\s*\*?\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*(\[.*?\])?\s*=', sig)
        if m:
            return m.group(1)
        # 前缀自增/自减: ++var / --var
        m = re.match(r'^\s*(\+\+|\-\-)\s*([a-zA-Z_][a-zA-Z0-9_]*)', sig)
        if m:
            return m.group(2)
        # 后缀自增/自减: var++ / var--
        m = re.match(r'^\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*(\+\+|\-\-)', sig)
        if m:
            return m.group(1)
        return None

    def _extract_read_events_from_call_args(self, candidates: List[Node]) -> List[Event]:
        """从函数调用参数中提取读事件（启发式）
        
        现在支持结构体成员访问，例如 func(a->b)
        """
        events: List[Event] = []
        # 匹配 "var" 或 "var->field" 或 "var.field"
        var_name_pattern = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*(\s*(->|\.)\s*[a-zA-Z_][a-zA-Z0-9_]*)?$")

        for node in candidates:
            signature = node.get_signature()
            if not signature:
                continue
            sig = signature.strip()
            # 提取函数调用参数
            args = re.findall(r'\(([^)]+)\)', sig)
            if not args:
                continue
            
            # 为每个参数做独立标识符匹配
            for arg in args:
                # 过滤复杂形式 (只允许 a, a->b, a.b)
                if any(sym in arg for sym in ['&', '*', '[', ']']):
                    continue
                # 纯变量名或成员访问
                if var_name_pattern.match(arg):
                    event_id = f"event_{self.event_id_counter}"
                    self.event_id_counter += 1
                    location = self._extract_location_enhanced(node)
                    e = Event(
                        id=event_id,
                        type=EventType.MEMORY_READ,
                        node=node,
                        location=location,
                        target="".join(arg.split()), # 清理空格
                        is_read=True
                    )
                    e.kind = "use"
                    events.append(e)

        return events
    
    def _extract_plain_reads_for_known_vars(self, candidates: List[Node], known_vars: Set[str]) -> List[Event]:
        """从一般语句中为已知写变量提取读取事件（通用、保守）
        
        现在也支持结构体成员访问
        """
        events: List[Event] = []
        seen = set()  # (node_id, var)
        for node in candidates:
            signature = node.get_signature()
            if not signature:
                continue
            sig = signature.strip()
            # 为每个已知变量做独立标识符匹配
            for var in known_vars:
                # 匹配 "var" 或 "var->field" 等
                pattern = r'\b' + re.escape(var) + r'\b'
                if re.search(pattern, sig):
                    # 修正：var 本身就是完整路径，无需再拼接
                    target_var = var
                    key = (node.id, target_var)
                    if key in seen:
                        continue
                    seen.add(key)
                    event_id = f"event_{self.event_id_counter}"
                    self.event_id_counter += 1
                    location = self._extract_location_enhanced(node)
                    e = Event(
                        id=event_id,
                        type=EventType.MEMORY_READ,
                        node=node,
                        location=location,
                        target=target_var,
                        is_read=True
                    )
                    e.kind = "use"
                    events.append(e)
        return events


# 保留旧的EventExtractor以兼容
EventExtractor = EnhancedEventExtractor

