"""
DSL查询入口

提供CCPG的高级查询接口
"""

from typing import Optional
from concord.ccpg import CCPG, Event, Thread
from .event_query import EventQuery
from .thread_query import ThreadQuery
from .sync_query import LockWrapper, SemaphoreWrapper, BarrierWrapper, CondVarWrapper
from .pattern import PatternBuilder
from .tas_query import TasQueryBuilder
from .object_model import ObjectDef, Violation


class Query:
    """DSL查询入口
    
    提供语义化的查询接口，简化并发分析。
    
    示例:
        >>> q = Query(ccpg)
        >>> 
        >>> # 事件查询
        >>> locks = q.events().of_type(EventType.MUTEX_LOCK).all()
        >>> 
        >>> # 面向对象状态机DSL
        >>> obj = q.object("work_struct")
        >>> obj.transition(Call("queue_work"), "Pending")
    """
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
    
    # ========== 面向对象状态机 DSL ==========
    
    def object(self, name: str) -> ObjectDef:
        """定义或获取一个内核对象类型
        
        Args:
            name: 对象类型名称 (e.g. "work_struct", "timer_list")
            
        Returns:
            ObjectDef 对象定义构建器
        """
        return ObjectDef(name)

    def violation(self, name: str, obj_def: ObjectDef) -> Violation:
        """定义一个基于状态的违例规则
        
        Args:
            name: 规则名称
            obj_def: 关联的对象定义
            
        Returns:
            Violation 规则构建器
        """
        return Violation(name, obj_def)

    # ========== 事件查询 ==========
    
    def events(self) -> EventQuery:
        """创建事件查询
        
        Returns:
            EventQuery: 事件查询构建器，支持链式调用
            
        Example:
            >>> q.events().of_type(EventType.MUTEX_LOCK).in_thread("worker").all()
        """
        return EventQuery(self.ccpg)
    
    def event(self, event_id: str) -> Optional[Event]:
        """获取单个事件
        
        Args:
            event_id: 事件ID
            
        Returns:
            Event对象，如果不存在则返回None
        """
        return self.ccpg.get_event(event_id)
    
    # ========== 线程查询 ==========
    
    def threads(self) -> ThreadQuery:
        """创建线程查询
        
        Returns:
            ThreadQuery: 线程查询构建器
        """
        return ThreadQuery(self.ccpg)
    
    def thread(self, thread_id: str) -> Optional[Thread]:
        """获取单个线程
        
        Args:
            thread_id: 线程ID
            
        Returns:
            Thread对象，如果不存在则返回None
        """
        return self.ccpg.get_thread(thread_id)
    
    # ========== 同步原语查询 ==========
    
    def lock(self, lock_name: str) -> Optional[LockWrapper]:
        """获取特定锁的包装器
        
        Args:
            lock_name: 锁名称
            
        Returns:
            LockWrapper对象，提供锁的语义查询接口
            
        Example:
            >>> lock = q.lock("data_mutex")
            >>> sections = lock.critical_sections()
            >>> stats = lock.stats()
        """
        lock = self.ccpg.get_lock(lock_name)
        if lock is None:
            return None
        return LockWrapper(lock, self.ccpg)
    
    def locks(self):
        """获取所有锁的包装器
        
        Returns:
            Dict[str, LockWrapper]: 锁名到包装器的映射
        """
        return {name: LockWrapper(lock, self.ccpg) 
                for name, lock in self.ccpg.locks.items()}
    
    def semaphore(self, sem_name: str) -> Optional[SemaphoreWrapper]:
        """获取特定信号量的包装器
        
        Args:
            sem_name: 信号量名称
            
        Returns:
            SemaphoreWrapper对象，提供信号量的语义查询接口
            
        Example:
            >>> sem = q.semaphore("resource_sem")
            >>> pairs = sem.wait_post_pairs()
            >>> pattern = sem.producer_consumer_pattern()
        """
        sem = self.ccpg.get_semaphore(sem_name)
        if sem is None:
            return None
        return SemaphoreWrapper(sem, self.ccpg)
    
    def semaphores(self):
        """获取所有信号量的包装器
        
        Returns:
            Dict[str, SemaphoreWrapper]: 信号量名到包装器的映射
        """
        return {name: SemaphoreWrapper(sem, self.ccpg) 
                for name, sem in self.ccpg.semaphores.items()}
    
    def barrier(self, barrier_name: str) -> Optional[BarrierWrapper]:
        """获取特定屏障的包装器
        
        Args:
            barrier_name: 屏障名称
            
        Returns:
            BarrierWrapper对象
        """
        barrier = self.ccpg.get_barrier(barrier_name)
        if barrier is None:
            return None
        return BarrierWrapper(barrier, self.ccpg)
    
    def barriers(self):
        """获取所有屏障的包装器"""
        return {name: BarrierWrapper(barrier, self.ccpg) 
                for name, barrier in self.ccpg.barriers.items()}
    
    def condition_variable(self, cond_name: str) -> Optional[CondVarWrapper]:
        """获取特定条件变量的包装器
        
        Args:
            cond_name: 条件变量名称
            
        Returns:
            CondVarWrapper对象
        """
        cond = self.ccpg.get_condition_variable(cond_name)
        if cond is None:
            return None
        return CondVarWrapper(cond, self.ccpg)
    
    def condition_variables(self):
        """获取所有条件变量的包装器"""
        return {name: CondVarWrapper(cond, self.ccpg) 
                for name, cond in self.ccpg.condition_variables.items()}
    
    # ========== 模式匹配 ==========
    
    def pattern(self) -> PatternBuilder:
        """创建模式匹配构建器
        
        Returns:
            PatternBuilder: 模式构建器
            
        Example:
            >>> pattern = q.pattern()
            >>> prod = pattern.event().of_type(EventType.SEM_POST).label("prod")
            >>> cons = pattern.event().of_type(EventType.SEM_WAIT).label("cons")
            >>> pattern.happens_before("prod", "cons")
            >>> matches = pattern.find_all()
        """
        return PatternBuilder(self.ccpg)
    
    # ========== 便捷方法 ==========
    
    def summary(self) -> dict:
        """获取CCPG的摘要信息
        
        Returns:
            包含统计信息的字典
        """
        return {
            'events': len(self.ccpg.events),
            'threads': len(self.ccpg.threads),
            'locks': len(self.ccpg.locks),
            'semaphores': len(self.ccpg.semaphores),
            'barriers': len(self.ccpg.barriers),
            'condition_variables': len(self.ccpg.condition_variables),
            'hb_edges': self.ccpg.stats.get('hb_edges', 0),
        }

