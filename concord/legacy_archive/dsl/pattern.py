"""
模式匹配构建器

提供并发模式的声明式匹配
"""

from typing import List, Dict, TYPE_CHECKING, Optional
from itertools import product

if TYPE_CHECKING:
    from concord.ccpg import CCPG, Event, EventType


class PatternBuilder:
    """并发模式匹配构建器
    
    提供声明式的模式匹配API，用于查找复杂的并发模式。
    
    Example:
        >>> pattern = q.pattern()
        >>> prod = pattern.event().of_type(EventType.SEM_POST).label("prod")
        >>> cons = pattern.event().of_type(EventType.SEM_WAIT).label("cons")
        >>> pattern.happens_before("prod", "cons")
        >>> pattern.same_semaphore("prod", "cons")
        >>> matches = pattern.find_all()
    """
    
    def __init__(self, ccpg: 'CCPG'):
        self.ccpg = ccpg
        self.nodes: Dict[str, 'PatternNode'] = {}
        self.constraints: List['Constraint'] = []
    
    def event(self) -> 'PatternNode':
        """创建模式节点
        
        Returns:
            PatternNode对象
        """
        node = PatternNode(self)
        return node
    
    def happens_before(self, label1: str, label2: str) -> 'PatternBuilder':
        """添加HB约束
        
        Args:
            label1: 第一个事件的标签
            label2: 第二个事件的标签
            
        Returns:
            自身，支持链式调用
        """
        self.constraints.append(HBConstraint(label1, label2))
        return self
    
    def concurrent(self, label1: str, label2: str) -> 'PatternBuilder':
        """添加并发约束
        
        Args:
            label1: 第一个事件的标签
            label2: 第二个事件的标签
            
        Returns:
            自身，支持链式调用
        """
        self.constraints.append(ConcurrentConstraint(label1, label2))
        return self
    
    def same_thread(self, label1: str, label2: str) -> 'PatternBuilder':
        """添加同线程约束
        
        Args:
            label1: 第一个事件的标签
            label2: 第二个事件的标签
            
        Returns:
            自身，支持链式调用
        """
        self.constraints.append(SameThreadConstraint(label1, label2))
        return self
    
    def same_semaphore(self, label1: str, label2: str) -> 'PatternBuilder':
        """添加同信号量约束
        
        Args:
            label1: 第一个事件的标签
            label2: 第二个事件的标签
            
        Returns:
            自身，支持链式调用
        """
        self.constraints.append(SameTargetConstraint(label1, label2))
        return self
    
    def same_lock(self, label1: str, label2: str) -> 'PatternBuilder':
        """添加同锁约束（same_semaphore的别名）
        
        Args:
            label1: 第一个事件的标签
            label2: 第二个事件的标签
            
        Returns:
            自身，支持链式调用
        """
        return self.same_semaphore(label1, label2)

    def in_same_critical_section(self, label1: str, label2: str) -> 'PatternBuilder':
        """
        添加约束：要求两个事件发生在同一个临界区（被同一个锁保护）
        """
        self.constraints.append(InSameCriticalSectionConstraint(label1, label2))
        return self

    def find_all(self, limit: Optional[int] = None) -> List[Dict[str, 'Event']]:
        """查找所有匹配
        
        Args:
            limit: 最多返回的匹配数量（None表示无限制）
            
        Returns:
            匹配列表，每个匹配是一个字典，键为标签，值为Event
            
        Example:
            >>> matches = pattern.find_all()
            >>> for match in matches:
            ...     print(f"Producer: {match['prod'].location}")
            ...     print(f"Consumer: {match['cons'].location}")
        """
        if not self.nodes:
            return []
        
        # 1. 为每个节点生成候选事件
        candidates = self._generate_candidates()
        
        # 2. 枚举所有可能的绑定
        matches = []
        for binding in self._enumerate_bindings(candidates):
            # 3. 检查所有约束
            if self._check_constraints(binding):
                matches.append(binding)
                if limit and len(matches) >= limit:
                    break
        
        return matches
    
    def find_first(self) -> Optional[Dict[str, 'Event']]:
        """查找第一个匹配
        
        Returns:
            第一个匹配，如果没有则返回None
        """
        matches = self.find_all(limit=1)
        return matches[0] if matches else None
    
    def count(self) -> int:
        """统计匹配数量
        
        Returns:
            匹配的数量
        """
        return len(self.find_all())
    
    def _generate_candidates(self) -> Dict[str, List['Event']]:
        """为每个模式节点生成候选事件"""
        from .event_query import EventQuery
        
        candidates = {}
        for label, node in self.nodes.items():
            # 根据节点的过滤条件查询事件
            query = EventQuery(self.ccpg)
            
            if node.event_type is not None:
                query = query.of_type(node.event_type)
            if node.target is not None:
                query = query.with_target(node.target)
            if node.is_read is not None:
                if node.is_read:
                    query = query.reads()
                else:
                    query = query.writes()
            
            candidates[label] = query.all()
        
        return candidates
    
    def _enumerate_bindings(self, candidates: Dict[str, List['Event']]):
        """枚举所有可能的绑定"""
        labels = list(candidates.keys())
        if not labels:
            return
        
        # 使用itertools.product生成笛卡尔积
        for combo in product(*[candidates[label] for label in labels]):
            binding = dict(zip(labels, combo))
            yield binding
    
    def _check_constraints(self, binding: Dict[str, 'Event']) -> bool:
        """检查所有约束是否满足"""
        for constraint in self.constraints:
            if not constraint.check(binding, self.ccpg):
                return False
        return True


class PatternNode:
    """模式节点
    
    表示模式中的一个事件节点，可以设置过滤条件。
    """
    
    def __init__(self, builder: PatternBuilder):
        self.builder = builder
        self.event_type: Optional['EventType'] = None
        self.target: Optional[str] = None
        self.is_read: Optional[bool] = None
        self._label: Optional[str] = None
    
    def of_type(self, event_type: 'EventType') -> 'PatternNode':
        """设置事件类型
        
        Args:
            event_type: 事件类型
            
        Returns:
            自身，支持链式调用
        """
        self.event_type = event_type
        return self
    
    def with_target(self, target: str) -> 'PatternNode':
        """设置操作目标
        
        Args:
            target: 目标名称（变量名、锁名等）
            
        Returns:
            自身，支持链式调用
        """
        self.target = target
        return self
    
    def reads(self) -> 'PatternNode':
        """限定为读操作
        
        Returns:
            自身，支持链式调用
        """
        self.is_read = True
        return self
    
    def writes(self) -> 'PatternNode':
        """限定为写操作
        
        Returns:
            自身，支持链式调用
        """
        self.is_read = False
        return self
    
    def label(self, name: str) -> PatternBuilder:
        """设置标签并返回构建器
        
        Args:
            name: 标签名称
            
        Returns:
            PatternBuilder对象，用于继续构建模式
        """
        self._label = name
        self.builder.nodes[name] = self
        return self.builder


# ========== 约束类 ==========

class Constraint:
    """约束基类"""
    
    def check(self, binding: Dict[str, 'Event'], ccpg: 'CCPG') -> bool:
        """检查约束是否满足"""
        raise NotImplementedError


class HBConstraint(Constraint):
    """Happens-Before约束"""
    
    def __init__(self, label1: str, label2: str):
        self.label1 = label1
        self.label2 = label2
    
    def check(self, binding: Dict[str, 'Event'], ccpg: 'CCPG') -> bool:
        e1 = binding.get(self.label1)
        e2 = binding.get(self.label2)
        if e1 is None or e2 is None:
            return False
        return ccpg.happens_before(e1, e2)


class ConcurrentConstraint(Constraint):
    """并发约束"""
    
    def __init__(self, label1: str, label2: str):
        self.label1 = label1
        self.label2 = label2
    
    def check(self, binding: Dict[str, 'Event'], ccpg: 'CCPG') -> bool:
        e1 = binding.get(self.label1)
        e2 = binding.get(self.label2)
        if e1 is None or e2 is None:
            return False
        return ccpg.may_happen_concurrently(e1, e2)


class SameThreadConstraint(Constraint):
    """同线程约束"""
    
    def __init__(self, label1: str, label2: str):
        self.label1 = label1
        self.label2 = label2
    
    def check(self, binding: Dict[str, 'Event'], ccpg: 'CCPG') -> bool:
        e1 = binding.get(self.label1)
        e2 = binding.get(self.label2)
        if e1 is None or e2 is None:
            return False
        return e1.thread == e2.thread


class SameTargetConstraint(Constraint):
    """同目标约束（同一变量/锁/信号量等）"""
    
    def __init__(self, label1: str, label2: str):
        self.label1 = label1
        self.label2 = label2
    
    def check(self, binding: Dict[str, 'Event'], ccpg: 'CCPG') -> bool:
        e1 = binding.get(self.label1)
        e2 = binding.get(self.label2)
        if e1 is None or e2 is None:
            return False
        return e1.target == e2.target and e1.target is not None


class InSameCriticalSectionConstraint(Constraint):
    """
    约束：两个事件在同一个临界区内（即它们的lockset有交集）
    """
    def __init__(self, label1: str, label2: str):
        self.label1 = label1
        self.label2 = label2

    def check(self, binding: Dict[str, 'Event'], ccpg: 'CCPG') -> bool:
        e1 = binding.get(self.label1)
        e2 = binding.get(self.label2)
        if e1 is None or e2 is None:
            return False
        
        # lockset 是在 LocksetAnalyzer 中计算的
        # 如果两个事件的锁集有交集，则认为它们在同一个临界区
        return len(e1.lockset.intersection(e2.lockset)) > 0

