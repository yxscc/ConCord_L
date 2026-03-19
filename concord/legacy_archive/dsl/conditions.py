"""
查询条件

提供组合条件的构建（类似SQLAlchemy的Q对象）
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from concord.ccpg import Event


class Condition:
    """条件基类"""
    
    def evaluate(self, event: 'Event') -> bool:
        """评估条件"""
        raise NotImplementedError
    
    def __and__(self, other: 'Condition') -> 'AndCondition':
        """与操作"""
        return AndCondition(self, other)
    
    def __or__(self, other: 'Condition') -> 'OrCondition':
        """或操作"""
        return OrCondition(self, other)
    
    def __invert__(self) -> 'NotCondition':
        """非操作"""
        return NotCondition(self)


class AndCondition(Condition):
    """与条件"""
    
    def __init__(self, *conditions: Condition):
        self.conditions = conditions
    
    def evaluate(self, event: 'Event') -> bool:
        return all(c.evaluate(event) for c in self.conditions)


class OrCondition(Condition):
    """或条件"""
    
    def __init__(self, *conditions: Condition):
        self.conditions = conditions
    
    def evaluate(self, event: 'Event') -> bool:
        return any(c.evaluate(event) for c in self.conditions)


class NotCondition(Condition):
    """非条件"""
    
    def __init__(self, condition: Condition):
        self.condition = condition
    
    def evaluate(self, event: 'Event') -> bool:
        return not self.condition.evaluate(event)


# ========== 便捷的条件构建器 ==========

class Q:
    """条件构建器（类似Django的Q）
    
    提供便捷的条件构建方法。
    
    Example:
        >>> q.events().where(
        ...     Q.is_write() | Q.is_read(),
        ...     Q.not_holding_lock(),
        ...     Q.in_concurrent_thread()
        ... ).all()
    """
    
    @staticmethod
    def is_read() -> Condition:
        """是读操作"""
        return LambdaCondition(lambda e: e.is_read)
    
    @staticmethod
    def is_write() -> Condition:
        """是写操作"""
        return LambdaCondition(lambda e: e.is_write)
    
    @staticmethod
    def holding_lock() -> Condition:
        """持有锁"""
        return LambdaCondition(lambda e: bool(e.lockset))
    
    @staticmethod
    def not_holding_lock() -> Condition:
        """不持有锁"""
        return LambdaCondition(lambda e: not e.lockset)
    
    @staticmethod
    def has_target() -> Condition:
        """有操作目标"""
        return LambdaCondition(lambda e: e.target is not None)
    
    @staticmethod
    def in_thread(thread_id: str) -> Condition:
        """在指定线程中"""
        return LambdaCondition(lambda e: e.thread and e.thread.id == thread_id)


class LambdaCondition(Condition):
    """Lambda条件包装器"""
    
    def __init__(self, func):
        self.func = func
    
    def evaluate(self, event: 'Event') -> bool:
        return self.func(event)

