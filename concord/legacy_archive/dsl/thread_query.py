"""
线程查询构建器
"""

from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from concord.ccpg import CCPG, Thread


class ThreadQuery:
    """线程查询构建器
    
    提供线程的查询接口。
    
    Example:
        >>> q.threads().all()
        >>> q.threads().main().first()
    """
    
    def __init__(self, ccpg: 'CCPG', threads: Optional[List['Thread']] = None):
        self.ccpg = ccpg
        self._threads = threads if threads is not None else ccpg.get_all_threads()
    
    def main(self) -> 'ThreadQuery':
        """过滤主线程
        
        Returns:
            新的ThreadQuery对象
        """
        filtered = [t for t in self._threads if t.is_main_thread()]
        return ThreadQuery(self.ccpg, filtered)
    
    def with_id(self, thread_id: str) -> 'ThreadQuery':
        """过滤线程ID
        
        Args:
            thread_id: 线程ID
            
        Returns:
            新的ThreadQuery对象
        """
        filtered = [t for t in self._threads if t.id == thread_id]
        return ThreadQuery(self.ccpg, filtered)
    
    def children_of(self, parent: 'Thread') -> 'ThreadQuery':
        """查询子线程
        
        Args:
            parent: 父线程
            
        Returns:
            新的ThreadQuery对象
        """
        filtered = [t for t in self._threads if t.parent == parent]
        return ThreadQuery(self.ccpg, filtered)
    
    def all(self) -> List['Thread']:
        """返回所有结果
        
        Returns:
            线程列表
        """
        return self._threads
    
    def first(self) -> Optional['Thread']:
        """返回第一个结果
        
        Returns:
            Thread对象，如果没有结果则返回None
        """
        return self._threads[0] if self._threads else None
    
    def count(self) -> int:
        """返回结果数量
        
        Returns:
            线程数量
        """
        return len(self._threads)

