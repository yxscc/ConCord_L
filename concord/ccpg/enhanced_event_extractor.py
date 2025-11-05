"""
增强的事件提取器

优化的事件提取器，能更准确地识别并发事件
"""

import re
from typing import List, Optional, Dict, Set
from collections import defaultdict

from concord.cpg import CPG, Node
from .event import (
    Event, EventType, Location, Context,
    SemaphoreEvent, BarrierEvent, AtomicEvent, RWLockEvent
)


class EnhancedEventExtractor:
    """增强的事件提取器
    
    优化点：
    1. 更精确的API调用识别
    2. 更准确的参数提取
    3. 支持更多边界情况
    4. 上下文感知的事件提取
    """
    
    # API模式定义（按优先级排序）
    API_PATTERNS = [
        # Thread APIs - 最具体
        (r'pthread_create\s*\(', EventType.THREAD_CREATE),
        (r'std::thread\s*\(', EventType.THREAD_CREATE),
        (r'pthread_join\s*\(', EventType.THREAD_JOIN),
        (r'pthread_detach\s*\(', EventType.THREAD_DETACH),
        (r'pthread_exit\s*\(', EventType.THREAD_EXIT),
        
        # Mutex APIs
        (r'pthread_mutex_lock\s*\(', EventType.MUTEX_LOCK),
        (r'pthread_mutex_unlock\s*\(', EventType.MUTEX_UNLOCK),
        (r'pthread_mutex_trylock\s*\(', EventType.MUTEX_TRYLOCK),
        (r'pthread_mutex_init\s*\(', EventType.MUTEX_INIT),
        (r'pthread_mutex_destroy\s*\(', EventType.MUTEX_DESTROY),
        (r'std::mutex::lock\s*\(', EventType.MUTEX_LOCK),
        (r'std::mutex::unlock\s*\(', EventType.MUTEX_UNLOCK),
        (r'std::mutex::try_lock\s*\(', EventType.MUTEX_TRYLOCK),
        (r'\bmutex_lock\s*\(', EventType.MUTEX_LOCK),
        (r'\bmutex_unlock\s*\(', EventType.MUTEX_UNLOCK),
        
        # Semaphore APIs
        (r'sem_wait\s*\(', EventType.SEM_WAIT),
        (r'sem_post\s*\(', EventType.SEM_POST),
        (r'sem_trywait\s*\(', EventType.SEM_TRYWAIT),
        (r'sem_init\s*\(', EventType.SEM_INIT),
        (r'sem_destroy\s*\(', EventType.SEM_DESTROY),
        
        # Condition Variable APIs
        (r'pthread_cond_wait\s*\(', EventType.COND_WAIT),
        (r'pthread_cond_signal\s*\(', EventType.COND_SIGNAL),
        (r'pthread_cond_broadcast\s*\(', EventType.COND_BROADCAST),
        (r'pthread_cond_timedwait\s*\(', EventType.COND_TIMEDWAIT),
        
        # Barrier APIs
        (r'pthread_barrier_init\s*\(', EventType.BARRIER_INIT),
        (r'pthread_barrier_wait\s*\(', EventType.BARRIER_WAIT),
        (r'pthread_barrier_destroy\s*\(', EventType.BARRIER_DESTROY),
        
        # Read-Write Lock APIs
        (r'pthread_rwlock_rdlock\s*\(', EventType.RWLOCK_RDLOCK),
        (r'pthread_rwlock_wrlock\s*\(', EventType.RWLOCK_WRLOCK),
        (r'pthread_rwlock_unlock\s*\(', EventType.RWLOCK_UNLOCK),
        
        # Atomic Operations
        (r'atomic_load\s*\(', EventType.ATOMIC_LOAD),
        (r'atomic_store\s*\(', EventType.ATOMIC_STORE),
        (r'atomic_fetch_add\s*\(', EventType.ATOMIC_RMW),
        (r'__sync_fetch_and_add\s*\(', EventType.ATOMIC_RMW),
        
        # Memory APIs
        (r'\bmalloc\s*\(', EventType.MEMORY_ALLOC),
        (r'\bfree\s*\(', EventType.MEMORY_FREE),
        (r'\bnew\s+', EventType.MEMORY_ALLOC),
        (r'\bdelete\s+', EventType.MEMORY_FREE),
    ]
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.event_id_counter = 0
        self.extracted_events: List[Event] = []
        self._candidate_api_nodes: List[Node] = []
    
    def extract_all_events(self) -> List[Event]:
        """提取所有事件（优化版）"""
        print("开始提取事件（增强版）...")
        
        # 阶段1: 识别候选节点
        candidate_nodes = self._identify_candidate_nodes()
        print(f"  识别了 {len(candidate_nodes)} 个候选节点")
        
        # 阶段2: 提取API调用事件
        api_events = self._extract_api_events_from_candidates(candidate_nodes)
        print(f"  提取了 {len(api_events)} 个API调用事件")
        
        # 阶段3: 提取内存写访问事件
        memory_write_events = self._extract_memory_access_events_enhanced()
        print(f"  提取了 {len(memory_write_events)} 个内存访问事件")

        # 阶段4: 提取函数调用参数中的读事件（启发式）
        memory_read_events = self._extract_read_events_from_call_args(candidate_nodes)
        if memory_read_events:
            print(f"  提取了 {len(memory_read_events)} 个内存读取事件(函数参数)")

        # 阶段5: 对已知写变量进行通用读取提取（通用，不依赖特定项目）
        known_vars = {e.target for e in memory_write_events if e.target}
        extra_plain_reads = []
        if known_vars:
            extra_plain_reads = self._extract_plain_reads_for_known_vars(candidate_nodes, known_vars)
            if extra_plain_reads:
                print(f"  提取了 {len(extra_plain_reads)} 个内存读取事件(通用读取)")
        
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
                'pthread_', 'sem_', 'mutex_', 'barrier_', 'malloc', 'free', 'new', 'delete', '=', '++', '--'
            ])
            # 通用函数调用触发（扩大覆盖：形如 foo(...); 且避免函数定义）
            call_like = ('(' in sig and ')' in sig and not sig.startswith(('if', 'while', 'for', 'switch')))
            if trig or call_like:
                candidates.append(node)
        
        return candidates
    
    def _extract_api_events_from_candidates(self, candidates: List[Node]) -> List[Event]:
        """从候选节点中提取API事件"""
        events = []
        
        for node in candidates:
            signature = node.get_signature()
            
            # 尝试匹配所有模式（按优先级）
            for pattern, event_type in self.API_PATTERNS:
                match = re.search(pattern, signature, re.IGNORECASE)
                if match:
                    event = self._create_event_with_context(node, event_type, signature)
                    if event:
                        events.append(event)
                    break  # 只匹配第一个
        
        return events
    
    def _create_event_with_context(self, node: Node, event_type: EventType, 
                                  signature: str) -> Optional[Event]:
        """创建事件对象（带上下文信息）"""
        event_id = f"event_{self.event_id_counter}"
        self.event_id_counter += 1
        
        # 提取位置信息（改进版）
        location = self._extract_location_enhanced(node)
        
        # 提取操作目标（改进版）
        target = self._extract_target_enhanced(signature, event_type)
        
        # 判断读/写
        is_read, is_write = self._classify_access_from_signature(signature, event_type)
        
        # 创建事件（根据需要选择特化类）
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
            # 普通事件
            event = Event(
                id=event_id, type=event_type, node=node, location=location,
                target=target, is_read=is_read, is_write=is_write
            )
        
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
    
    def _extract_target_enhanced(self, signature: str, event_type: EventType) -> Optional[str]:
        """增强的目标提取"""
        # 对于锁操作，提取第一个参数
        if event_type in [EventType.MUTEX_LOCK, EventType.MUTEX_UNLOCK,
                         EventType.MUTEX_TRYLOCK, EventType.MUTEX_INIT, EventType.MUTEX_DESTROY]:
            return self._extract_first_arg(signature)
        
        # 对于pthread_create，提取第三个参数（线程函数）
        if event_type == EventType.THREAD_CREATE:
            return self._extract_thread_func_name(signature)
        
        # 对于信号量
        if event_type in [EventType.SEM_WAIT, EventType.SEM_POST, EventType.SEM_INIT]:
            return self._extract_first_arg(signature)
        
        # 对于内存操作
        if event_type in [EventType.MEMORY_FREE, EventType.MEMORY_ALLOC]:
            return self._extract_first_arg(signature)
        
        return None
    
    def _extract_first_arg(self, signature: str) -> Optional[str]:
        """提取函数调用的第一个参数"""
        # 使用正则表达式提取括号内的第一个参数
        match = re.search(r'\(([^,)]+)', signature)
        if match:
            arg = match.group(1).strip()
            # 去除&符号和指针符号
            arg = arg.lstrip('&').lstrip('*').strip()
            return arg
        return None
    
    def _extract_thread_func_name(self, signature: str) -> Optional[str]:
        """从pthread_create中提取线程函数名"""
        # pthread_create(&tid, NULL, thread_func, arg)
        # 提取第三个参数
        match = re.search(r'pthread_create\s*\([^,]+, [^,]+, ([^,\)]+)', signature)
        if match:
            return match.group(1).strip()
        return None
    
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
        
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            if not signature:
                continue
            
            # 识别赋值与复合赋值、自增自减为写
            is_assign = ('=' in signature and not any(op in signature for op in ['==', '!=', '<=', '>=']))
            is_incdec = ('++' in signature or '--' in signature)
            if is_assign or is_incdec:
                # 提取左值（被赋值的变量，含复合赋值、自增自减）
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
                    memory_events.append(event)
        
        return memory_events
    
    def _extract_read_events_from_call_args(self, candidates: List[Node]) -> List[Event]:
        """从函数调用参数中提取读事件（启发式）
        
        规则（简化）：
        - 对形如 func(arg1, arg2, ...) 的语句，若参数为简单变量名，则视为对该变量的读
        - 跳过字面量、成员访问 (x->y / x.y)、取地址(&x)、解引用(*x) 等复杂形式
        - 主要目标：捕捉诸如 updateProgressBar(bwritten, ...) 这类读取
        """
        events: List[Event] = []
        var_name_pattern = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")

        for node in candidates:
            signature = node.get_signature()
            if not signature:
                continue
            # 必须是调用且不包含赋值（避免与写混淆）
            if '(' not in signature or ')' not in signature:
                continue
            if '=' in signature and not any(op in signature for op in ['==', '!=', '<=', '>=']):
                continue

            # 提取括号中的参数列表，简单逗号分割
            m = re.search(r'\((.*)\)', signature)
            if not m:
                continue
            args_str = m.group(1)
            # 防御性截断（避免超长）
            if len(args_str) > 512:
                args_str = args_str[:512]
            args = [a.strip() for a in args_str.split(',') if a.strip()]

            for arg in args:
                # 过滤复杂形式
                if any(sym in arg for sym in ['->', '.', '&', '*']):
                    continue
                # 纯变量名
                if var_name_pattern.match(arg):
                    event_id = f"event_{self.event_id_counter}"
                    self.event_id_counter += 1
                    location = self._extract_location_enhanced(node)
                    e = Event(
                        id=event_id,
                        type=EventType.MEMORY_READ,
                        node=node,
                        location=location,
                        target=arg,
                        is_read=True
                    )
                    events.append(e)

        return events

    def _extract_plain_reads_for_known_vars(self, candidates: List[Node], known_vars: Set[str]) -> List[Event]:
        """从一般语句中为已知写变量提取读取事件（通用、保守）
        
        规则：
        - 在非赋值语句中，如果出现了某个已知写变量的独立标识符，则认为是一次读
        - 跳过比较、声明、类型、成员/指针访问、取地址/解引用的复杂模式
        - 避免与函数参数读取重复（简单去重：同节点同变量只生成一次）
        """
        events: List[Event] = []
        seen = set()  # (node_id, var)
        for node in candidates:
            signature = node.get_signature()
            if not signature:
                continue
            sig = signature.strip()
            # 跳过赋值语句（这些已由写事件覆盖）
            if '=' in sig and not any(op in sig for op in ['==', '!=', '<=', '>=']):
                continue
            # 跳过声明粗略启发（包含类型关键词的简单判定）
            if any(kw in sig for kw in ['int ', 'long ', 'char ', 'float ', 'double ', 'struct ', 'typedef ', 'enum ']):
                # 这只是启发式，避免将声明视为读
                pass
            # 为每个已知变量做独立标识符匹配（两侧是边界）
            for var in known_vars:
                # 仅匹配字母数字下划线边界，避免子串误配
                pattern = r'\b' + re.escape(var) + r'\b'
                if re.search(pattern, sig):
                    # 排除成员/指针访问、取地址、解引用等复杂上下文
                    if any(sym in sig for sym in ['->'+var, '.'+var, '&'+var, '*'+var]):
                        continue
                    key = (node.id, var)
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
                        target=var,
                        is_read=True
                    )
                    events.append(e)
        return events
    
    def _extract_lvalue(self, signature: str) -> Optional[str]:
        """从赋值/复合赋值/自增自减中提取左值变量名（通用、保守）"""
        sig = signature.strip()
        # 复合赋值: var += ..., var -= ..., 以及简单赋值 var = ...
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


# 保留旧的EventExtractor以兼容
EventExtractor = EnhancedEventExtractor

